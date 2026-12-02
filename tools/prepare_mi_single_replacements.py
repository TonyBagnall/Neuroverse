"""Prepare `ImaginedLimbActions` (`ds004022` v1.0.0) and `ImaginedArmGraspElbow` (`Zenodo 18967205`).

Replaces the two single-subject NeuroTUM 2025 motor-imagery problems
(`ImaginedRightHandFeetRest` and `ImaginedLeftRightHandRest`) in `by_type("MI")`
with two multi-subject, `CC0` public-domain upper-limb motor-imagery benchmarks:

1. `ImaginedLimbActions` (`Lee2022`, OpenNeuro `ds004022` v1.0.0):
   7 orthopaedic-impairment participants (`sub-01..sub-05` TRAIN = 600 cases,
   `sub-06..sub-07` TEST = 240 cases), 18 standard 10-20 EEG channels at 500 Hz,
   5.0 s (`2,500`-sample) imagery epochs starting at native `S  8` imagery-onset
   markers across 4 right-arm classes (`reaching`, `grasping`, `lifting`, `twisting`).

2. `ImaginedArmGraspElbow` (`Tavakolan2017`, Zenodo `18967205` / Dryad `10.5061/dryad.6qs86`):
   12 healthy participants (`P01..P09` TRAIN = 2,160 cases, `P10..P12` TEST = 720 cases),
   32 EEG channels (`E1..E32`, `GSN-HydroCel-32`, `Cz` online reference) at 1,000 Hz,
   3.0 s (`3,000`-sample) visual-cue imagery epochs calibrated in float64 microvolts
   from native BCI2000 v1.1 `.DAT` headers across the 3 published classes
   (`rest`, `right_hand`, `right_elbow_flexion`; `StimulusCode 4` `Reach-Hold the Glass`
   excluded following Tavakolan et al., PLOS ONE 2017).
"""
from __future__ import annotations

import argparse
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
import csv
import gc
import hashlib
import io
import json
from pathlib import Path
import re
import shutil
import ssl
import tempfile
import urllib.request
import zipfile

import certifi
import mne
import numpy as np
import scipy.io

from tools import prepare_open_moabb as core
from tools import read_bci2000_native as bci
from tools.prepare_cognitive_group_a import verify_final
from tools.prepare_cognitive_replacements import write_participant_id_sidecars
from tools.prepare_diagnostic_to_30 import SAMPLE_REF_CONT, disk_free_gb, sanitise_text
from tools.prepare_moabb import dump, sha
from tools.update_dataset_sidecars import finish

ROOT = Path(__file__).resolve().parents[1]

# ---------------------------------------------------------------------------
# 1. Lee2022 -> ImaginedLimbActions (OpenNeuro ds004022 v1.0.0)
# ---------------------------------------------------------------------------
LEE_DATASET_NAME = "ImaginedLimbActions"
LEE_SOURCE_KEY = "ds004022_v1_0_0"
LEE_DOI = "10.18112/openneuro.ds004022.v1.0.0"
LEE_S3_BASE = "https://s3.amazonaws.com/openneuro.org/ds004022"
LEE_GH_TREE_URL = "https://api.github.com/repos/OpenNeuroDatasets/ds004022/git/trees/1.0.0?recursive=1"
LEE_GH_RAW_BASE = "https://raw.githubusercontent.com/OpenNeuroDatasets/ds004022/1.0.0"
LEE_LICENCE = "CC0-1.0"
LEE_LICENCE_URL = "https://creativecommons.org/publicdomain/zero/1.0/"
LEE_PAPER = (
    "Lee, Jung, Wang, Jung, Kim & Kim (2022), Multimodal EEG and fNIRS Biosignal "
    "Acquisition during Motor Imagery Tasks in Patients with Orthopedic Impairment, "
    "OpenNeuro ds004022 v1.0.0, DOI 10.18112/openneuro.ds004022.v1.0.0"
)
LEE_SOURCE = "Lee et al. (2022) / Korea University / OpenNeuro ds004022 v1.0.0"

LEE_CHANNELS_18 = [
    "C3", "C4", "Cz", "CP1", "CP2", "CP5", "CP6",
    "FC1", "FC2", "FC5", "FC6", "Fp2",
    "O1", "O2", "Oz", "P3", "P4", "Pz",
]
LEE_HZ = 500
LEE_POINTS = 2500  # 5.0 s @ 500 Hz
LEE_N_RUNS = 3
LEE_TRIALS_PER_RUN = 40
LEE_CUE_MAP = {
    "S  3": ("1", "reaching"),
    "S  4": ("2", "grasping"),
    "S  5": ("3", "lifting"),
    "S  6": ("4", "twisting"),
}
LEE_IMAGERY_MARKER = "S  8"
LEE_LABELS = {code: desc for code, desc in LEE_CUE_MAP.values()}
LEE_TRAIN_SUBJECTS = {f"sub-{i:02d}" for i in range(1, 6)}
LEE_NOTE = (
    "4-class right-upper-limb functional motor imagery (reaching, grasping, lifting, "
    "twisting) across 7 orthopaedic-impairment patients recorded with an 18-channel "
    "BrainVision actiCHamp system (FCz reference, Fpz ground) at native 500 Hz "
    "(5 TRAIN sub-01..sub-05 = 600 cases, 2 TEST sub-06..sub-07 = 240 cases; "
    "deterministic subject-disjoint split). Extracts 5.0-second (2,500-sample) imagery "
    "epochs starting at each native EEGLAB S  8 imagery-onset marker (following 3 s "
    "fixation, 4 s S  3..S  6 task cue, and 3 s S  7 grey ready screen) in unmodified "
    "float64 microvolts directly from column-major float32 .fdt binaries without added "
    "filtering, resampling, baseline subtraction, or rereferencing. Co-registered fNIRS "
    "recordings in /fnirs/ are excluded."
)

# ---------------------------------------------------------------------------
# 2. Tavakolan2017 -> ImaginedArmGraspElbow (Zenodo 18967205 / Dryad 6qs86)
# ---------------------------------------------------------------------------
TAV_DATASET_NAME = "ImaginedArmGraspElbow"
TAV_SOURCE_KEY = "tavakolan2017_zenodo_18967205"
TAV_ZENODO_ID = "18967205"
TAV_DRYAD_DOI = "10.5061/dryad.6qs86"
TAV_PAPER_DOI = "10.1371/journal.pone.0174161"
TAV_ZENODO_API = f"https://zenodo.org/api/records/{TAV_ZENODO_ID}"
TAV_LICENCE = "CC0-1.0"
TAV_LICENCE_URL = "https://creativecommons.org/publicdomain/zero/1.0/"
TAV_PAPER = (
    "Tavakolan, Frehlick, Yong & Menon (2017), Classifying three imaginary states "
    "of the same upper extremity using time-domain features, PLOS ONE 12(3):e0174161, "
    "DOI 10.1371/journal.pone.0174161; Dryad DOI 10.5061/dryad.6qs86; Zenodo 18967205"
)
TAV_SOURCE = (
    "Tavakolan et al. (2017) / Simon Fraser University / "
    "Dryad 10.5061/dryad.6qs86 (Zenodo 18967205)"
)

TAV_N_EEG = 32
TAV_CHANNELS_32 = [f"E{i}" for i in range(1, TAV_N_EEG + 1)]
TAV_HZ = 1000
TAV_POINTS = 2960  # Common 2.96 s crop @ 1000 Hz strictly inside all 2,880 cues (2 cues=2960, 2878 cues=3000)
TAV_SESSIONS_PER_SUBJECT = 4
TAV_TRIALS_PER_SESSION_3CLASS = 60  # 20 per class x 3 classes
TAV_STIM_MAP = {
    1: ("1", "rest"),
    2: ("2", "right_hand"),
    3: ("3", "right_elbow_flexion"),
}
TAV_EXCLUDED_STIM_CODES = {4: "reach_hold_glass"}
TAV_LABELS = {code: desc for code, desc in TAV_STIM_MAP.values()}
TAV_TRAIN_SUBJECTS = {f"P{i:02d}" for i in range(1, 10)}
TAV_NOTE = (
    "3-class same-limb upper-extremity motor imagery (rest, right_hand grasp, "
    "right_elbow_flexion) across 12 healthy participants (4 separate-day sessions each) "
    "recorded at 1,000 Hz with a 32-channel EGI Geodesic Sensor Net (GSN-HydroCel-32 "
    "E1..E32, Cz online reference, 0.1-100 Hz hardware bandpass; 9 TRAIN P01..P09 = "
    "2,160 cases, 3 TEST P10..P12 = 720 cases; deterministic 75/25 subject-disjoint "
    "split). Selects the first 32 EEG channels from the 280-channel native BCI2000 v1.1 "
    ".DAT recordings, calibrated in float64 microvolts via native SourceChOffset and "
    "SourceChGain (0.0238419 uV/count). Consistent 2.96-second (2,960-sample) crop "
    "strictly inside all 2,880 native StimulusCode 1..3 cue intervals (2,878 cues last "
    "3,000 samples and 2 cues in P03_Se01 and P09_Se02 last 2,960 samples = 74 BCI2000 "
    "40-sample blocks; one 40-sample left-censored initial state fragment at [0:40] in "
    "P08_Se01 is excluded). StimulusCode 4 (Reach-Hold the Glass, 20 trials/session) "
    "is excluded following Tavakolan et al. (2017)."
)

_ANNEX_RE = re.compile(r"MD5E-s(\d+)--([0-9a-f]{32})")


def _ssl_ctx() -> ssl.SSLContext:
    return ssl.create_default_context(cafile=certifi.where())


def _http_bytes(url: str, timeout: int = 60) -> bytes:
    req = urllib.request.Request(url, headers={"User-Agent": "Neuroverse-prep/1.0"})
    with urllib.request.urlopen(req, context=_ssl_ctx(), timeout=timeout) as resp:
        return resp.read()


def _md5_and_sha256(path: Path) -> tuple[str, str]:
    md5 = hashlib.md5()
    sha256 = hashlib.sha256()
    with path.open("rb") as fh:
        for chunk in iter(lambda: fh.read(4 * 1024 * 1024), b""):
            md5.update(chunk)
            sha256.update(chunk)
    return md5.hexdigest(), sha256.hexdigest()


def _stream_verified_file(
    url: str,
    dest: Path,
    expected_bytes: int | None = None,
    expected_md5: str | None = None,
) -> dict:
    if dest.is_file():
        sz = dest.stat().st_size
        if expected_bytes is None or sz == expected_bytes:
            md5_hex, sha_hex = _md5_and_sha256(dest)
            if expected_md5 is None or md5_hex == expected_md5:
                return dict(
                    bytes=sz,
                    md5=md5_hex,
                    checksum=f"sha256:{sha_hex}",
                    sha256=sha_hex,
                )
    dest.parent.mkdir(parents=True, exist_ok=True)
    tmp = dest.with_suffix(dest.suffix + ".part")
    req = urllib.request.Request(url, headers={"User-Agent": "Neuroverse-prep/1.0"})
    md5 = hashlib.md5()
    sha256 = hashlib.sha256()
    with urllib.request.urlopen(req, context=_ssl_ctx(), timeout=300) as resp, tmp.open("wb") as out:
        for chunk in iter(lambda: resp.read(4 * 1024 * 1024), b""):
            out.write(chunk)
            md5.update(chunk)
            sha256.update(chunk)
    actual_sz = tmp.stat().st_size
    md5_hex, sha_hex = md5.hexdigest(), sha256.hexdigest()
    if expected_bytes is not None and actual_sz != expected_bytes:
        tmp.unlink(missing_ok=True)
        raise ValueError(f"Byte-size mismatch for {dest.name}: {actual_sz} != {expected_bytes}")
    if expected_md5 is not None and md5_hex != expected_md5:
        tmp.unlink(missing_ok=True)
        raise ValueError(f"MD5 mismatch for {dest.name}: {md5_hex} != {expected_md5}")
    tmp.replace(dest)
    return dict(
        bytes=actual_sz,
        md5=md5_hex,
        checksum=f"sha256:{sha_hex}",
        sha256=sha_hex,
    )


# ---------------------------------------------------------------------------
# Pure extraction helpers (unit-tested directly)
# ---------------------------------------------------------------------------
def extract_ds004022_imagery_trials(
    events: list[dict],
    n_samples: int,
    points: int = LEE_POINTS,
) -> list[dict]:
    """Pair each `S  3..S  6` visual cue with its subsequent `S  8` imagery onset.

    Converts 1-based EEGLAB `latency` values to 0-based sample indices, checks
    that no `boundary` discontinuity lies inside `(start, start + points)`, and
    verifies complete `points`-sample windows within `[0, n_samples]`.
    """
    ordered = sorted(events, key=lambda ev: float(ev["latency"]))
    boundaries = [
        int(np.rint(float(ev["latency"]))) - 1
        for ev in ordered
        if str(ev["type"]).strip() == "boundary"
    ]

    pending_cue: tuple[str, str, str, int, float] | None = None
    extracted: list[dict] = []
    for ev in ordered:
        desc = str(ev["type"]).strip()
        lat_1based = float(ev["latency"])
        sample_0based = int(np.rint(lat_1based)) - 1
        if desc in LEE_CUE_MAP:
            code, label_name = LEE_CUE_MAP[desc]
            pending_cue = (desc, code, label_name, sample_0based, lat_1based)
        elif desc == LEE_IMAGERY_MARKER and pending_cue is not None:
            cue_desc, code, label_name, cue_sample_0based, cue_lat_1based = pending_cue
            pending_cue = None
            end_sample = sample_0based + points
            if sample_0based < 0 or end_sample > n_samples:
                raise ValueError(
                    f"Incomplete ds004022 imagery window [{sample_0based}:{end_sample}] "
                    f"for recording length {n_samples}"
                )
            for b_idx in boundaries:
                if sample_0based < b_idx < end_sample:
                    raise ValueError(
                        f"ds004022 imagery window [{sample_0based}:{end_sample}] "
                        f"crosses boundary at sample {b_idx}"
                    )
            extracted.append(
                dict(
                    cue_marker=cue_desc,
                    cue_sample_0based=cue_sample_0based,
                    cue_latency_1based=cue_lat_1based,
                    imagery_marker=LEE_IMAGERY_MARKER,
                    start_sample=sample_0based,
                    end_sample=end_sample,
                    imagery_latency_1based=lat_1based,
                    label=code,
                    source_label=label_name,
                )
            )
    if pending_cue is not None:
        raise ValueError(f"Unpaired trailing cue marker {pending_cue[0]} without {LEE_IMAGERY_MARKER}")
    if not extracted:
        raise ValueError("No valid imagery trials found in ds004022 event list")
    return extracted


def extract_tavakolan_bci2000_trials(
    recording: dict,
    points: int = TAV_POINTS,
    n_eeg: int = TAV_N_EEG,
) -> tuple[np.ndarray, list[dict], dict]:
    """Extract calibrated `(N, 32, 3000)` float64 microvolt trials for StimulusCode 1..3."""
    if float(recording["frequency"]) != float(TAV_HZ):
        raise ValueError(f"Expected {TAV_HZ} Hz in Tavakolan2017, got {recording['frequency']}")
    if int(recording["n_channels"]) < n_eeg:
        raise ValueError(f"Expected at least {n_eeg} source channels, got {recording['n_channels']}")

    stim = bci.state(recording, "StimulusCode")
    n_total_samples = len(stim)
    all_intervals = bci.intervals(stim)

    trials: list[np.ndarray] = []
    rows_meta: list[dict] = []
    excluded_counts: Counter[int] = Counter()
    excluded_fragments: list[dict] = []

    for iv_idx, (start, stop, code) in enumerate(all_intervals):
        if code in TAV_EXCLUDED_STIM_CODES:
            excluded_counts[code] += 1
            continue
        if code not in TAV_STIM_MAP:
            raise ValueError(f"Unexpected BCI2000 StimulusCode {code} at sample {start}")
        if stop - start < points:
            if start == 0 and stop == 40:
                excluded_fragments.append(
                    dict(
                        interval_ordinal=iv_idx,
                        start=start,
                        stop=stop,
                        code=code,
                        reason="40-sample left-censored nonzero state at file boundary; not a complete stimulus",
                    )
                )
                continue
            raise ValueError(
                f"Incomplete Tavakolan2017 StimulusCode={code} interval [{start}:{stop}] "
                f"(need {points} samples within {n_total_samples})"
            )
        if start + points > n_total_samples:
            raise ValueError(
                f"Truncated Tavakolan2017 StimulusCode={code} interval [{start}:{stop}] "
                f"exceeds {n_total_samples} samples"
            )
        cal = bci.calibrated(recording, start, start + points)[:n_eeg]
        if cal.shape != (n_eeg, points) or not np.isfinite(cal).all():
            raise ValueError(f"Invalid calibrated EEG array shape/values at sample {start}")
        encoded, source_label = TAV_STIM_MAP[code]
        trials.append(cal)
        rows_meta.append(
            dict(
                interval_ordinal=iv_idx,
                stimulus_code=code,
                start_sample=start,
                end_sample=start + points,
                native_stimulus_stop_sample=stop,
                native_stimulus_duration_samples=stop - start,
                label=encoded,
                source_label=source_label,
            )
        )

    if not trials:
        raise ValueError("No 3-class StimulusCode 1..3 trials found in BCI2000 recording")

    summary = dict(
        total_nonzero_stimulus_intervals=len(all_intervals),
        retained_3class_trials=len(trials),
        excluded_stimulus_code_counts={str(k): int(v) for k, v in sorted(excluded_counts.items())},
        excluded_boundary_fragments=excluded_fragments,
        eeg_gains_uV=recording["gains"][:n_eeg].tolist(),
        eeg_offsets=recording["offsets"][:n_eeg].tolist(),
    )
    return np.stack(trials, axis=0), rows_meta, summary


# ---------------------------------------------------------------------------
# Staging & record generators
# ---------------------------------------------------------------------------
def stage_ds004022(cache: Path) -> dict:
    """Download/verify all non-fNIRS files of `ds004022` v1.0.0 and write source lock."""
    cache.mkdir(parents=True, exist_ok=True)
    lock_doc = ROOT / "docs" / "ds004022-source-lock.json"
    receipt_path = cache / "download-receipt.json"
    if receipt_path.is_file():
        receipt = json.loads(receipt_path.read_text(encoding="utf-8"))
        if all(
            (cache / f["name"]).is_file()
            and (cache / f["name"]).stat().st_size == f["bytes"]
            and sha(cache / f["name"]) == f["sha256"]
            for f in receipt["files"]
        ):
            dump(lock_doc, receipt)
            return receipt

    tree = json.loads(_http_bytes(LEE_GH_TREE_URL).decode("utf-8"))["tree"]
    rel_paths = sorted(
        item["path"]
        for item in tree
        if item["type"] == "blob"
        and "/fnirs/" not in item["path"]
        and not item["path"].startswith(".")
    )

    def stage_one(rel_path: str) -> dict:
        dest = cache / rel_path
        gh_raw = _http_bytes(f"{LEE_GH_RAW_BASE}/{rel_path}")
        m = _ANNEX_RE.search(gh_raw.decode("latin1")) if len(gh_raw) < 512 else None
        s3_url = f"{LEE_S3_BASE}/{rel_path}"
        if m is not None:
            exp_bytes, exp_md5 = int(m.group(1)), m.group(2)
            hashes = _stream_verified_file(s3_url, dest, expected_bytes=exp_bytes, expected_md5=exp_md5)
        else:
            dest.parent.mkdir(parents=True, exist_ok=True)
            dest.write_bytes(gh_raw)
            md5_hex, sha_hex = _md5_and_sha256(dest)
            hashes = dict(bytes=len(gh_raw), md5=md5_hex, checksum=f"sha256:{sha_hex}", sha256=sha_hex)
        return dict(name=rel_path, url=s3_url, **hashes)

    with ThreadPoolExecutor(max_workers=6) as pool:
        file_entries = list(pool.map(stage_one, rel_paths))
    file_entries.sort(key=lambda f: f["name"])

    desc_json = json.loads((cache / "dataset_description.json").read_text(encoding="utf-8"))
    if desc_json.get("License") != "CC0":
        raise ValueError(f"Unexpected ds004022 License field: {desc_json.get('License')!r}")

    receipt = dict(
        dataset=LEE_DATASET_NAME,
        source_record_id="openneuro:ds004022:1.0.0",
        source_revision=f"OpenNeuro ds004022 v1.0.0 (DOI {LEE_DOI})",
        licence=LEE_LICENCE,
        licence_evidence="dataset_description.json License='CC0'",
        source_urls=[f"https://doi.org/{LEE_DOI}", "https://openneuro.org/datasets/ds004022/versions/1.0.0"],
        files=file_entries,
    )
    for alias in ("download-receipt.json", "source-record.json", "original-source-lock.json"):
        dump(cache / alias, receipt)
    dump(lock_doc, receipt)
    return receipt


def ds004022_records(cache: Path, spec: dict):
    demographics: dict[str, dict] = {}
    with (cache / "participants.tsv").open(encoding="utf-8-sig", newline="") as fh:
        for row in csv.DictReader(fh, delimiter="\t"):
            demographics[row["participant_id"].strip()] = dict(row)
    if len(demographics) != 7:
        raise ValueError(f"Expected 7 participants in ds004022 participants.tsv, got {len(demographics)}")

    electrodes_ref: list[dict] | None = None
    for sub_idx in range(1, 8):
        pid = f"sub-{sub_idx:02d}"
        for run_idx in range(1, LEE_N_RUNS + 1):
            run_id = f"run-{run_idx}"
            rel_stem = f"{pid}/eeg/{pid}_task-motorimagery_{run_id}"
            set_path = cache / f"{rel_stem}_eeg.set"
            fdt_path = cache / f"{rel_stem}_eeg.fdt"
            elec_path = cache / f"{rel_stem}_electrodes.tsv"
            json_path = cache / f"{rel_stem}_eeg.json"

            mat = scipy.io.loadmat(set_path, simplify_cells=True)
            eeg = mat.get("EEG", mat)
            ch_names = [str(c["labels"]).strip() for c in eeg["chanlocs"]]
            if ch_names != LEE_CHANNELS_18:
                raise ValueError(f"Unexpected channel order in {set_path.name}: {ch_names}")
            nbchan, pnts, srate = int(eeg["nbchan"]), int(eeg["pnts"]), float(eeg["srate"])
            if (nbchan, srate, int(eeg["trials"])) != (len(LEE_CHANNELS_18), float(LEE_HZ), 1):
                raise ValueError(f"Unexpected EEGLAB dimensions in {set_path.name}")

            raw_f32 = np.fromfile(fdt_path, dtype="<f4")
            if raw_f32.size != nbchan * pnts:
                raise ValueError(f"FDT float count mismatch in {fdt_path.name}: {raw_f32.size} != {nbchan * pnts}")
            data_uV = np.ascontiguousarray(raw_f32.reshape((nbchan, pnts), order="F"), dtype="<f8")
            if not np.isfinite(data_uV).all():
                raise ValueError(f"Non-finite values in {fdt_path.name}")

            with elec_path.open(encoding="utf-8-sig", newline="") as ef:
                elec_rows = list(csv.DictReader(ef, delimiter="\t"))
            if [r["name"].strip() for r in elec_rows] != LEE_CHANNELS_18:
                raise ValueError(f"electrodes.tsv channel mismatch in {elec_path.name}")
            if electrodes_ref is None:
                electrodes_ref = elec_rows
                spec["_electrodes"] = elec_rows

            eeg_props = json.loads(json_path.read_text(encoding="utf-8"))
            raw_events = eeg["event"] if isinstance(eeg["event"], list) else list(eeg["event"])
            trials_meta = extract_ds004022_imagery_trials(raw_events, n_samples=pnts, points=LEE_POINTS)
            if len(trials_meta) != LEE_TRIALS_PER_RUN:
                raise ValueError(f"Expected {LEE_TRIALS_PER_RUN} trials in {set_path.name}, got {len(trials_meta)}")
            cls_counts = Counter(t["label"] for t in trials_meta)
            if cls_counts != {"1": 10, "2": 10, "3": 10, "4": 10}:
                raise ValueError(f"Unexpected per-run class distribution in {set_path.name}: {cls_counts}")

            rel_set = f"{rel_stem}_eeg.set"
            rows = []
            wins = []
            for t_idx, tm in enumerate(trials_meta):
                s0 = tm["start_sample"]
                win = np.ascontiguousarray(data_uV[:, s0 : s0 + LEE_POINTS], dtype="<f8")
                wins.append(win)
                r = core.base_row(
                    pid,
                    "ses-01",
                    run_id,
                    rel_set,
                    t_idx,
                    s0,
                    LEE_POINTS,
                    LEE_HZ,
                    tm["source_label"],
                    tm["label"],
                )
                r.update(
                    sample_reference=SAMPLE_REF_CONT,
                    source_event_sample_1based=tm["imagery_latency_1based"],
                    cue_marker=tm["cue_marker"],
                    cue_sample_0based=tm["cue_sample_0based"],
                    cue_latency_1based=tm["cue_latency_1based"],
                    imagery_onset_marker=tm["imagery_marker"],
                    source_fdt_file=f"{rel_stem}_eeg.fdt",
                    hand_dominance=demographics[pid].get("Hand Dominance", ""),
                )
                rows.append(r)

            info = dict(
                recording_id=rel_set,
                participant_id=pid,
                session_id="ses-01",
                run_id=run_id,
                source_file=rel_set,
                source_fdt_file=f"{rel_stem}_eeg.fdt",
                source_file_sha256=sha(set_path),
                source_fdt_sha256=sha(fdt_path),
                native_fdt_reference=str(eeg.get("data", "")),
                native_sampling_frequency_hz=float(LEE_HZ),
                native_samples=pnts,
                native_channels=nbchan,
                bids_eeg_metadata=eeg_props,
                participant_demographics=demographics[pid],
                retained_trials=len(wins),
            )
            yield np.stack(wins, axis=0), rows, list(LEE_CHANNELS_18), info


def stage_tavakolan2017(cache: Path) -> dict:
    """Download/verify `P01.zip..P12.zip` from Zenodo `18967205` and write source lock."""
    cache.mkdir(parents=True, exist_ok=True)
    lock_doc = ROOT / "docs" / "tavakolan2017-source-lock.json"
    receipt_path = cache / "download-receipt.json"
    if receipt_path.is_file():
        receipt = json.loads(receipt_path.read_text(encoding="utf-8"))
        if len(receipt.get("files", [])) == 12 and all(
            (cache / f["name"]).is_file()
            and (cache / f["name"]).stat().st_size == f["bytes"]
            and sha(cache / f["name"]) == f["sha256"]
            for f in receipt["files"]
        ):
            dump(lock_doc, receipt)
            return receipt

    z_record = json.loads(_http_bytes(TAV_ZENODO_API).decode("utf-8"))
    lic_id = z_record.get("metadata", {}).get("license", {}).get("id", "")
    if lic_id != "cc-zero":
        raise ValueError(f"Unexpected Zenodo 18967205 licence id: {lic_id!r}")
    z_files = sorted(z_record["files"], key=lambda f: f["key"])
    if [f["key"] for f in z_files] != [f"P{i:02d}.zip" for i in range(1, 13)]:
        raise ValueError(f"Unexpected Zenodo 18967205 file list: {[f['key'] for f in z_files]}")

    def stage_zip(fmeta: dict) -> dict:
        key = fmeta["key"]
        exp_bytes = int(fmeta["size"])
        exp_md5 = fmeta["checksum"].removeprefix("md5:")
        url = fmeta["links"]["self"]
        hashes = _stream_verified_file(url, cache / key, expected_bytes=exp_bytes, expected_md5=exp_md5)
        return dict(name=key, url=url, **hashes)

    with ThreadPoolExecutor(max_workers=4) as pool:
        file_entries = list(pool.map(stage_zip, z_files))
    file_entries.sort(key=lambda f: f["name"])

    receipt = dict(
        dataset=TAV_DATASET_NAME,
        source_record_id=TAV_ZENODO_ID,
        source_revision=f"Zenodo record {TAV_ZENODO_ID} (verbatim Dryad DOI {TAV_DRYAD_DOI})",
        licence=TAV_LICENCE,
        licence_evidence="Zenodo API records/18967205 metadata.license.id='cc-zero' & Dryad 10.5061/dryad.6qs86 CC0 1.0",
        source_urls=[f"https://zenodo.org/records/{TAV_ZENODO_ID}", f"https://doi.org/{TAV_DRYAD_DOI}"],
        files=file_entries,
    )
    for alias in ("download-receipt.json", "source-record.json", "original-source-lock.json"):
        dump(cache / alias, receipt)
    dump(lock_doc, receipt)
    return receipt


def tavakolan2017_records(cache: Path, spec: dict):
    gsn_pos = mne.channels.make_standard_montage("GSN-HydroCel-32").get_positions()["ch_pos"]
    spec["_gsn32_pos"] = {ch: [float(v) for v in gsn_pos[ch]] for ch in TAV_CHANNELS_32}

    for sub_idx in range(1, 13):
        pid = f"P{sub_idx:02d}"
        outer_zip_path = cache / f"{pid}.zip"
        outer_sha = sha(outer_zip_path)
        with zipfile.ZipFile(outer_zip_path) as outer_zf:
            inner_zips = sorted(
                n for n in outer_zf.namelist()
                if n.lower().endswith(".zip") and not n.startswith("__MACOSX")
            )
            if len(inner_zips) != TAV_SESSIONS_PER_SUBJECT:
                raise ValueError(f"Expected {TAV_SESSIONS_PER_SUBJECT} session ZIPs in {pid}.zip, got {inner_zips}")

            for ses_idx, inner_name in enumerate(inner_zips, start=1):
                ses_id = f"ses-{ses_idx:02d}"
                inner_bytes = outer_zf.read(inner_name)
                with zipfile.ZipFile(io.BytesIO(inner_bytes)) as inner_zf:
                    dat_members = [
                        n for n in inner_zf.namelist()
                        if n.upper().endswith(".DAT") and not n.startswith("__MACOSX")
                    ]
                    if len(dat_members) != 1:
                        raise ValueError(f"Expected 1 .DAT member in {inner_name}, got {dat_members}")
                    dat_member = dat_members[0]
                    dat_bytes = inner_zf.read(dat_member)
                    dat_sha = hashlib.sha256(dat_bytes).hexdigest()

                with tempfile.TemporaryDirectory(dir=cache, prefix=f".tmp-{pid}-{ses_id}-") as tmp_dir:
                    tmp_dat = Path(tmp_dir) / Path(dat_member).name
                    tmp_dat.write_bytes(dat_bytes)
                    del dat_bytes
                    rec = bci.read(tmp_dat)
                    try:
                        x_trials, trials_meta, summary = extract_tavakolan_bci2000_trials(
                            rec, points=TAV_POINTS, n_eeg=TAV_N_EEG
                        )
                        n_samples = int(len(rec["data"]))
                        n_source_ch = int(rec["n_channels"])
                    finally:
                        rec["data"]._mmap.close()
                        del rec
                        gc.collect()

                if len(trials_meta) != TAV_TRIALS_PER_SESSION_3CLASS:
                    raise ValueError(
                        f"Expected {TAV_TRIALS_PER_SESSION_3CLASS} 3-class trials in {inner_name}, "
                        f"got {len(trials_meta)}"
                    )
                cls_counts = Counter(t["label"] for t in trials_meta)
                if cls_counts != {"1": 20, "2": 20, "3": 20}:
                    raise ValueError(f"Unexpected per-session class counts in {inner_name}: {cls_counts}")

                rel_id = f"{pid}.zip/{inner_name}/{Path(dat_member).name}"
                rows = []
                for t_idx, tm in enumerate(trials_meta):
                    r = core.base_row(
                        pid,
                        ses_id,
                        "run-01",
                        rel_id,
                        t_idx,
                        tm["start_sample"],
                        TAV_POINTS,
                        TAV_HZ,
                        tm["source_label"],
                        tm["label"],
                    )
                    r.update(
                        sample_reference=SAMPLE_REF_CONT,
                        native_stimulus_code=tm["stimulus_code"],
                        native_interval_ordinal=tm["interval_ordinal"],
                        native_stimulus_stop_sample=tm["native_stimulus_stop_sample"],
                        native_stimulus_duration_samples=tm["native_stimulus_duration_samples"],
                    )
                    rows.append(r)

                info = dict(
                    recording_id=rel_id,
                    participant_id=pid,
                    session_id=ses_id,
                    run_id="run-01",
                    source_file=f"{pid}.zip",
                    nested_session_archive=inner_name,
                    nested_dat_member=dat_member,
                    source_file_sha256=outer_sha,
                    nested_dat_sha256=dat_sha,
                    native_sampling_frequency_hz=float(TAV_HZ),
                    native_samples=n_samples,
                    native_source_channels=n_source_ch,
                    selected_eeg_channels=TAV_N_EEG,
                    **summary,
                )
                yield x_trials, rows, list(TAV_CHANNELS_32), info


# ---------------------------------------------------------------------------
# End-to-end preparation runners
# ---------------------------------------------------------------------------
def _refresh_manifest_hashes(folder: Path, dataset_name: str) -> None:
    manifest_path = folder / f"{dataset_name}_manifest.json"
    manifest_obj = json.loads(manifest_path.read_text(encoding="utf-8"))
    for alias in ("download-receipt.json", "source-record.json", "original-source-lock.json"):
        ap = folder / "source_metadata" / alias
        if ap.is_file():
            manifest_obj["artifacts"][ap.relative_to(folder).as_posix()] = dict(
                bytes=ap.stat().st_size, sha256=sha(ap)
            )
    dump(manifest_path, manifest_obj)


def prepare_lee2022(
    cache_root: Path = Path("C:/Data/EEGSources"),
    output_root: Path = Path("C:/Data/EEG"),
    purge_cache: bool = True,
) -> dict:
    cache_root = Path(cache_root)
    output_root = Path(output_root)
    output_root.mkdir(parents=True, exist_ok=True)
    sub_cache = f"{LEE_DATASET_NAME}/{LEE_SOURCE_KEY}"
    cache = cache_root / sub_cache

    c_before = disk_free_gb(output_root)
    print(f"[{LEE_DATASET_NAME}] Staging ds004022 v1.0.0 (free={c_before:.2f} GB)...", flush=True)
    stage_ds004022(cache)

    cache_ev = [
        fn for fn in ("dataset_description.json", "participants.tsv", "participants.json", "README", "original-source-lock.json")
        if (cache / fn).is_file()
    ]
    split_desc = (
        "Deterministic whole-participant split in sorted BIDS ID order: "
        "first 5 participants sub-01..sub-05 TRAIN (600 cases), remaining 2 participants "
        "sub-06..sub-07 TEST (240 cases); zero shared participants."
    )
    spec = dict(
        name=LEE_DATASET_NAME,
        source=LEE_SOURCE,
        cache=sub_cache,
        hz=LEE_HZ,
        points=LEE_POINTS,
        classes=len(LEE_LABELS),
        train_subjects=len(LEE_TRAIN_SUBJECTS),
        licence=LEE_LICENCE,
        licence_url=LEE_LICENCE_URL,
        moabb_revision=None,
        doi=LEE_DOI,
        paper=sanitise_text(LEE_PAPER),
        labels=LEE_LABELS,
        splitter=lambda people, chunks: set(people) & LEE_TRAIN_SUBJECTS,
        evidence_files=["ds004022-source-lock.json"],
        cache_evidence_files=cache_ev,
        conversion_files=["prepare_mi_single_replacements.py"],
        intermediate_directory="classification-intermediate-full",
        note=sanitise_text(LEE_NOTE),
        metadata_updates=dict(
            domain="BCI",
            original_source_url="https://openneuro.org/datasets/ds004022/versions/1.0.0",
            paper_reference=sanitise_text(LEE_PAPER),
            eeg_reference="FCz",
            eeg_ground="Fpz",
            split_definition=split_desc,
            excluded_participants=[],
        ),
    )
    core.SPECS[LEE_SOURCE_KEY] = spec
    core.READERS[LEE_SOURCE_KEY] = ds004022_records

    result = core.prepare(LEE_SOURCE_KEY, cache_root, output_root)
    folder = Path(result["path"])
    m = json.loads((folder / f"{LEE_DATASET_NAME}_metadata.json").read_text(encoding="utf-8"))

    elec_rows = spec.get("_electrodes", [])
    for sensor in m["sensors"]:
        idx = sensor["pre_flat_removal_array_index"]
        sensor["native_channel_index"] = idx
        if idx < len(elec_rows):
            er = elec_rows[idx]
            sensor["bids_x"] = float(er["x"])
            sensor["bids_y"] = float(er["y"])
            sensor["bids_z"] = float(er["z"])
        sensor["identity_evidence"] = (
            "Native EEGLAB chanlocs labels and BIDS *_electrodes.tsv standard 10-20 positions, "
            "verified identical across all 21 recordings"
        )

    result = finish(
        result,
        m,
        spec["evidence_files"],
        spec["conversion_files"],
        dict(label_mapping=LEE_LABELS, split_definition=split_desc, excluded_participants=[]),
    )
    _refresh_manifest_hashes(folder, LEE_DATASET_NAME)
    write_participant_id_sidecars(folder, LEE_DATASET_NAME)
    verify_final(result)

    if purge_cache and cache.parent.is_dir():
        shutil.rmtree(cache.parent)
        result["cache_purged"] = True

    result["storage"] = dict(
        physical_root=str(output_root),
        free_gb_before=round(c_before, 3),
        free_gb_after=round(disk_free_gb(output_root), 3),
    )
    dump(ROOT / "docs" / "ds004022-conversion-result.json", result)
    return result


def prepare_tavakolan2017(
    cache_root: Path = Path("C:/Data/EEGSources"),
    output_root: Path = Path("C:/Data/EEG"),
    purge_cache: bool = True,
) -> dict:
    cache_root = Path(cache_root)
    output_root = Path(output_root)
    output_root.mkdir(parents=True, exist_ok=True)
    sub_cache = f"{TAV_DATASET_NAME}/zenodo_{TAV_ZENODO_ID}"
    cache = cache_root / sub_cache

    c_before = disk_free_gb(output_root)
    print(f"[{TAV_DATASET_NAME}] Staging Zenodo {TAV_ZENODO_ID} (free={c_before:.2f} GB)...", flush=True)
    stage_tavakolan2017(cache)

    cache_ev = [fn for fn in ("original-source-lock.json",) if (cache / fn).is_file()]
    split_desc = (
        "Deterministic 75/25 whole-participant split in sorted subject ID order: "
        "first 9 participants P01..P09 TRAIN (2,160 cases), remaining 3 participants "
        "P10..P12 TEST (720 cases); zero shared participants."
    )
    spec = dict(
        name=TAV_DATASET_NAME,
        source=TAV_SOURCE,
        cache=sub_cache,
        hz=TAV_HZ,
        points=TAV_POINTS,
        classes=len(TAV_LABELS),
        train_subjects=len(TAV_TRAIN_SUBJECTS),
        licence=TAV_LICENCE,
        licence_url=TAV_LICENCE_URL,
        moabb_revision=None,
        doi=TAV_DRYAD_DOI,
        paper=sanitise_text(TAV_PAPER),
        labels=TAV_LABELS,
        splitter=lambda people, chunks: set(people) & TAV_TRAIN_SUBJECTS,
        evidence_files=["tavakolan2017-source-lock.json"],
        cache_evidence_files=cache_ev,
        conversion_files=["prepare_mi_single_replacements.py", "read_bci2000_native.py"],
        intermediate_directory="classification-intermediate-full",
        note=sanitise_text(TAV_NOTE),
        metadata_updates=dict(
            domain="BCI",
            original_source_url=f"https://zenodo.org/records/{TAV_ZENODO_ID}",
            dryad_source_url=f"https://doi.org/{TAV_DRYAD_DOI}",
            paper_reference=sanitise_text(TAV_PAPER),
            eeg_reference="Cz",
            montage_template="GSN-HydroCel-32",
            split_definition=split_desc,
            excluded_participants=[],
            excluded_stimulus_classes={"4": "reach_hold_glass (excluded in Tavakolan et al., PLOS ONE 2017)"},
        ),
    )
    core.SPECS[TAV_SOURCE_KEY] = spec
    core.READERS[TAV_SOURCE_KEY] = tavakolan2017_records

    result = core.prepare(TAV_SOURCE_KEY, cache_root, output_root)
    folder = Path(result["path"])
    m = json.loads((folder / f"{TAV_DATASET_NAME}_metadata.json").read_text(encoding="utf-8"))

    gsn_pos = spec.get("_gsn32_pos", {})
    for sensor in m["sensors"]:
        idx = sensor["pre_flat_removal_array_index"]
        sensor["native_channel_index"] = idx
        pos = gsn_pos.get(sensor["name"])
        if pos is not None:
            sensor["template_pos3d_m"] = pos
        sensor["identity_evidence"] = (
            "First 32 EEG channels E1..E32 of EGI Geodesic Net Amps 400 / GSN-HydroCel-32 "
            "(Cz online reference), calibrated via native BCI2000 SourceChGain=0.0238419 uV"
        )

    result = finish(
        result,
        m,
        spec["evidence_files"],
        spec["conversion_files"],
        dict(label_mapping=TAV_LABELS, split_definition=split_desc, excluded_participants=[]),
    )
    _refresh_manifest_hashes(folder, TAV_DATASET_NAME)
    write_participant_id_sidecars(folder, TAV_DATASET_NAME)
    verify_final(result)

    if purge_cache and cache.parent.is_dir():
        shutil.rmtree(cache.parent)
        result["cache_purged"] = True

    result["storage"] = dict(
        physical_root=str(output_root),
        free_gb_before=round(c_before, 3),
        free_gb_after=round(disk_free_gb(output_root), 3),
    )
    dump(ROOT / "docs" / "tavakolan2017-conversion-result.json", result)
    return result


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--datasets",
        nargs="+",
        choices=("lee2022", "tavakolan2017"),
        default=["lee2022", "tavakolan2017"],
    )
    parser.add_argument("--cache-root", type=Path, default=Path("C:/Data/EEGSources"))
    parser.add_argument("--output", type=Path, default=Path("C:/Data/EEG"))
    parser.add_argument("--keep-cache", action="store_true")
    args = parser.parse_args()

    runners = {
        "lee2022": (LEE_DATASET_NAME, prepare_lee2022),
        "tavakolan2017": (TAV_DATASET_NAME, prepare_tavakolan2017),
    }
    for key in args.datasets:
        ds_name, fn = runners[key]
        final_dir = args.output / ds_name
        if final_dir.exists():
            print(f"Skipping already-exported {ds_name} at {final_dir}; verifying...", flush=True)
            verify_final({"dataset": ds_name, "path": str(final_dir)})
        else:
            fn(cache_root=args.cache_root, output_root=args.output, purge_cache=not args.keep_cache)


if __name__ == "__main__":
    main()
