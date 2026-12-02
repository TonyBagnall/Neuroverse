"""Pinned Zenodo files and the Rodrigues2017 Alpha Waves conversion."""

from collections import Counter
from importlib.resources import files
import json
from pathlib import Path
from shutil import copyfileobj
from tempfile import NamedTemporaryFile
from urllib.request import urlopen

import numpy as np

from neuroverse.datasets import SHARED_COHORTS
from neuroverse.loading._problem import ProblemSplit, SourceProblem, _sha256


def _matches(path: Path, entry: dict) -> bool:
    return (
        path.is_file()
        and path.stat().st_size == entry["bytes"]
        and _sha256(path) == entry["sha256"]
    )


def _verified_file(cache: Path, entry: dict, *, download: bool) -> Path:
    path = cache / entry["name"]
    if _matches(path, entry):
        return path
    if not download:
        if path.exists():
            raise ValueError(f"Source checksum or size mismatch: {path}")
        raise FileNotFoundError(path)
    cache.mkdir(parents=True, exist_ok=True)
    pending = None
    try:
        with NamedTemporaryFile(dir=cache, suffix=".part", delete=False) as temp:
            pending = Path(temp.name)
            with urlopen(entry["url"], timeout=60) as response:
                copyfileobj(response, temp, length=1024 * 1024)
        if not _matches(pending, entry):
            raise ValueError(f"Downloaded source checksum or size mismatch: {path.name}")
        pending.replace(path)
    finally:
        if pending is not None:
            pending.unlink(missing_ok=True)
    return path


def _convert_rodrigues(cache: Path, source_doi: str) -> SourceProblem:
    from scipy.io import loadmat

    # Archived recipe: tools/prepare_open_moabb.py, rod_records and training_people.
    names = loadmat(cache / "header.mat", squeeze_me=True)["Header"].tolist()
    if len(names) != 19 or names[0] != "Time" or names[-2:] != ["EyesClosed", "EyesOpened"]:
        raise ValueError("Unexpected native Alpha Waves header")
    people = [f"{index:02d}" for index in range(1, 21) if index != 7]
    points = 5120
    cases = np.empty((190, 16, points), dtype=np.float64)
    labels = np.empty(190, dtype="U1")
    for i, subject in enumerate(people):
        signal = loadmat(cache / f"subject_{subject}.mat")["SIGNAL"]
        if signal.ndim != 2 or signal.shape[1] != 19:
            raise ValueError(f"Unexpected Alpha Waves signal shape for {subject}")
        markers = signal[:, 17] + 2 * signal[:, 18]
        starts = np.flatnonzero((markers > 0) & np.r_[True, markers[1:] != markers[:-1]])
        if len(starts) != 10 or Counter(markers[starts]) != {1: 5, 2: 5}:
            raise ValueError(f"Alpha Waves marker protocol mismatch for {subject}")
        if (np.diff(starts) < points).any() or starts[-1] + points > len(signal):
            raise ValueError(f"Overlapping or incomplete Alpha Waves epoch for {subject}")
        for j, start in enumerate(starts):
            cases[i * 10 + j] = signal[start : start + points, 1:17].T
            labels[i * 10 + j] = str(int(markers[start]))
    if not np.isfinite(cases).all():
        raise ValueError("Nonfinite Alpha Waves source data")
    subjects = tuple(subject for subject in people for _ in range(10))
    name = "RestingEyeState"
    return SourceProblem(
        name=name,
        train=ProblemSplit(cases[:140], labels[:140], subjects[:140]),
        test=ProblemSplit(cases[140:], labels[140:], subjects[140:]),
        sfreq=512,
        input_units="uV",
        ch_names=tuple(names[1:17]),
        n_timepoints=points,
        cohort=SHARED_COHORTS.get(name),
        source_doi=source_doi,
        class_labels=("1", "2"),
        archive_comment="Rodrigues2017 / Alpha Waves; float64 microvolt numeric scale; see sidecars.",
    )


def resting_eye_state_lock() -> dict:
    return json.loads(
        files(__package__).joinpath("resting-eye-state.json").read_text(encoding="utf-8")
    )


def load_resting_eye_state(cache: Path, *, download: bool) -> SourceProblem:
    lock = resting_eye_state_lock()
    cache = cache / lock["dataset"]
    for entry in lock["files"]:
        _verified_file(cache, entry, download=download)
    return _convert_rodrigues(cache, lock["source_doi"])
