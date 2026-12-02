"""Rebuild the University of Hull BrainVision/BIDS problems from OpenNeuro."""

import csv
from importlib.resources import files
import json
from pathlib import Path

import numpy as np

from neuroverse.datasets import SHARED_COHORTS
from neuroverse.loading._brainvision import (
    ARITHMETIC_LABELS,
    NBACK_LABELS,
    arithmetic_trials,
    decode_brainvision,
    nback_trials,
)
from neuroverse.loading._problem import ProblemSplit, SourceProblem
from neuroverse.loading._source import stage_source

# Number of points, native-to-archive scale, and event selection by BIDS task.
_TASKS = {
    "arithmetic": (1500, 1.0, arithmetic_trials, ARITHMETIC_LABELS),
    "nback": (375, 1e-6, nback_trials, NBACK_LABELS),
}
_SFREQ = 250


def hull_lock(name: str) -> dict:
    resource = files(__package__).joinpath("hull-openneuro.json")
    return json.loads(resource.read_text(encoding="utf-8"))[name]


def _table(path: Path) -> list[dict]:
    with path.open(encoding="utf-8-sig", newline="") as handle:
        return list(csv.DictReader(handle, delimiter="\t"))


def _hull_recording(stem: Path, points: int, scale: float, select_trials):
    vhdr = stem.with_name(stem.name + "_eeg.vhdr")
    channels = _table(stem.with_name(stem.name + "_channels.tsv"))
    events = _table(stem.with_name(stem.name + "_events.tsv"))
    bids = json.loads(stem.with_name(stem.name + "_eeg.json").read_text(encoding="utf-8-sig"))
    data, info = decode_brainvision(vhdr)
    native_hz = info["native_sampling_frequency_hz"]
    if not np.isclose(native_hz, _SFREQ, rtol=1e-9) or not np.isclose(
        float(bids["SamplingFrequency"]), native_hz, rtol=1e-9
    ):
        raise ValueError(f"Unexpected sampling rate in {vhdr}")
    picks = [i for i, channel in enumerate(channels) if channel["type"].upper() == "EEG"]
    if len(picks) != 19 or info["native_channel_names"] != [row["name"] for row in channels]:
        raise ValueError(f"Unexpected channel layout in {vhdr}")
    names = tuple(channels[i]["name"] for i in picks)
    eeg = np.ascontiguousarray(data[picks], dtype="<f8")
    if scale != 1.0:
        if float(np.median(eeg.std(axis=1))) <= 1e5:
            raise ValueError(f"Expected uncorrected BrainVision amplitude scale in {vhdr}")
        eeg *= scale
    epochs = select_trials(events, _SFREQ, points, eeg.shape[1])
    values = np.stack([eeg[:, row["start_sample"] : row["end_sample"]] for row in epochs])
    if not np.isfinite(values).all():
        raise ValueError(f"Nonfinite EEG epoch in {vhdr}")
    return values, [row["label"] for row in epochs], names


def load_hull_problem(name: str, cache: Path, *, download: bool) -> SourceProblem:
    lock = hull_lock(name)
    cache = stage_source(cache, lock, download=download)
    task = lock["task"]
    points, scale, select_trials, label_map = _TASKS[task]
    people = sorted(
        row["participant_id"]
        for row in _table(cache / "participants.tsv")
        if row["analysis_included"].lower() == "true"
    )
    if len(people) != 18 or len(set(people)) != len(people):
        raise ValueError(f"Unexpected participant roster for {name}")

    channel_names = None
    splits = []
    train_count = int(0.75 * len(people))
    for participants in (people[:train_count], people[train_count:]):
        chunks = []
        labels = []
        subjects = []
        for participant in participants:
            stem = cache / participant / "eeg" / f"{participant}_task-{task}"
            cases, trial_labels, names = _hull_recording(stem, points, scale, select_trials)
            if channel_names is None:
                channel_names = names
            elif names != channel_names:
                raise ValueError(f"Inconsistent channel order for {participant}")
            chunks.append(cases)
            labels.extend(trial_labels)
            subjects.extend([participant.removeprefix("sub-")] * len(cases))
        splits.append(ProblemSplit(np.concatenate(chunks), np.asarray(labels), tuple(subjects)))

    return SourceProblem(
        name=name,
        train=splits[0],
        test=splits[1],
        sfreq=_SFREQ,
        input_units="uV",
        ch_names=channel_names,
        n_timepoints=points,
        cohort=SHARED_COHORTS.get(name),
        source_doi=lock["source_doi"],
        class_labels=tuple(code for code, _ in label_map.values()),
        archive_comment=(
            f"Barras & Booth / University of Hull / OpenNeuro {lock['dataset']} "
            f"v{lock['version']}; float64 microvolt numeric scale; see sidecars."
        ),
    )
