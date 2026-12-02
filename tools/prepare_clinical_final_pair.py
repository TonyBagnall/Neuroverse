"""Prepare the final two Core Clinical benchmarks (`DepressionRest` and `AdultADHDAttention`).

Completes the 30-dataset Core `Clinical` slice (`88 -> 90` Core across `30 MI / 30 Clinical / 30 Cognitive`)
with two independent-cohort, open-licence clinical diagnosis benchmarks whose epoch boundaries come
directly from upstream hardware/task triggers rather than arbitrary continuous slicing:

1. `DepressionRest` (`Cavanagh2019Rest`, OpenNeuro `ds003478` v1.1.0, `CC0-1.0`):
   121 college-age participants (`75` consistently low BDI `<= 7` controls vs `46` consistently high
   BDI `>= 13` depression group, including `32` DSM SCID-interviewed participants; `sub-038` /
   `Original_ID=544` excluded per upstream `INVALID PARTICIPANT` annotation), 64 Neuroscan SynAmps2
   scalp EEG channels (`FP1..CB2`, online reference between `Cz` and `CPz`, `AFz` ground; `HEOG`
   `HEOG` and `VEOG` excluded; right mastoid `M2` globally removed due to flat trials -> 63
   channels) at native 500 Hz in `run-01` (certified high-quality baseline run;
   `90` TRAIN = 2,700 cases, `31` TEST = 930 cases; deterministic 75/25 class-stratified
   whole-participant split). Extracts 30 non-overlapping 2.0-second (`1,000`-sample) resting epochs
   per participant (first 15 Eyes-Closed `11/13/15` + first 15 Eyes-Open `12/14/16` native DMDX
   2,000 ms hardware triggers, ordered chronologically) in unmodified `float64` microvolts.

2. `AdultADHDAttention` (`Horakova2025ATTLAPSE`, Zenodo `21472774`, `CC-BY-4.0`):
   56 adult participants (`28` medication-naive clinically diagnosed ADHD patients `sub-P01..sub-P61`
   vs `28` healthy controls `sub-T07..sub-T63`; `42` TRAIN `21/21`, `14` TEST `7/7`; deterministic
   75/25 class-stratified whole-participant split), 64 BioSemi ActiveTwo extended 10-20 scalp EEG
   channels (`Fp1..O2`; earlobe, EOG, EMG, and Status channels excluded) at 512 Hz during the
   Sustained Attention to Response Task (`SART` Go/No-Go). Extracts all complete, strictly
   non-overlapping 1.5-second (`768`-sample) response-inhibition target epochs starting at native
   `stimulus_no_go` (`value=2`, digit `3`) onsets from `BIDS/sourcedata/` calibrated in `float64`
   microvolts via native BrainVision channel resolutions (`0.1 uV`).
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
import os
from pathlib import Path
import re
import shutil
import ssl
import stat
import struct
import subprocess
import time
import urllib.request
import zipfile
import zlib

import certifi
import numpy as np
import scipy.io

from tools import prepare_open_moabb as core
from tools.prepare_cognitive_group_a import decode_brainvision, verify_final
from tools.prepare_cognitive_replacements import write_participant_id_sidecars
from tools.prepare_diagnostic_to_30 import SAMPLE_REF_CONT, disk_free_gb, sanitise_text
from tools.prepare_moabb import dump, sha
from tools.update_dataset_sidecars import finish

ROOT = Path(__file__).resolve().parents[1]
_ANNEX_RE = re.compile(r"MD5E-s(\d+)--([0-9a-f]{32})")


def _ssl_ctx() -> ssl.SSLContext:
    return ssl.create_default_context(cafile=certifi.where())


def _http_bytes(url: str, headers: dict[str, str] | None = None, timeout: int = 60) -> bytes:
    hdrs = {"User-Agent": "Neuroverse-prep/1.0"}
    if headers:
        hdrs.update(headers)
    req = urllib.request.Request(url, headers=hdrs)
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
    last_err: Exception | None = None
    for attempt in range(4):
        try:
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
        except Exception as exc:
            last_err = exc
            tmp.unlink(missing_ok=True)
            time.sleep(2 * (attempt + 1))
    assert last_err is not None
    raise last_err


def _refresh_manifest_hashes(folder: Path, dataset_name: str) -> None:
    manifest_path = folder / f"{dataset_name}_manifest.json"
    manifest_obj = json.loads(manifest_path.read_text(encoding="utf-8"))
    for alias in ("download-receipt.json", "source-record.json", "original-source-lock.json"):
        ap = folder / "source_metadata" / alias
        if ap.is_file():
            manifest_obj["artifacts"][ap.relative_to(folder).as_posix()] = dict(
                bytes=ap.stat().st_size, sha256=sha(ap)
            )
    for id_fn in (f"{dataset_name}_id_TRAIN.txt", f"{dataset_name}_id_TEST.txt"):
        idp = folder / id_fn
        if idp.is_file():
            manifest_obj["artifacts"][id_fn] = dict(bytes=idp.stat().st_size, sha256=sha(idp))
    dump(manifest_path, manifest_obj)


def stratified_subject_split(
    subject_to_label: dict[str, str],
    train_ratio: float = 0.75,
) -> set[str]:
    """Deterministic class-stratified whole-participant split in sorted ID order."""
    by_cls: dict[str, list[str]] = {}
    for pid, lbl in sorted(subject_to_label.items()):
        by_cls.setdefault(str(lbl), []).append(pid)
    if len(by_cls) < 2:
        raise ValueError(f"Need at least 2 classes for stratified split, got {list(by_cls)}")
    train_ids: set[str] = set()
    for lbl, members in sorted(by_cls.items()):
        n_total = len(members)
        n_train = int(np.floor(train_ratio * n_total))
        if n_train < 1 or n_total - n_train < 1:
            raise ValueError(f"Insufficient participants ({n_total}) in class {lbl!r} for split")
        train_ids.update(members[:n_train])
    return train_ids


# ---------------------------------------------------------------------------
# 1. Cavanagh2019Rest -> DepressionRest (OpenNeuro ds003478 v1.1.0)
# ---------------------------------------------------------------------------
DEP_DATASET_NAME = "DepressionRest"
DEP_SOURCE_KEY = "ds003478_v1_1_0"
DEP_DOI = "10.18112/openneuro.ds003478.v1.1.0"
DEP_GIT_URL = "https://github.com/OpenNeuroDatasets/ds003478.git"
DEP_GIT_TAG = "1.1.0"
DEP_GIT_COMMIT = "b783d4bbe18399fbf18b2cbc9637a446010f9f49"
DEP_S3_BASE = "https://s3.amazonaws.com/openneuro.org/ds003478"
DEP_LICENCE = "CC0-1.0"
DEP_LICENCE_URL = "https://creativecommons.org/publicdomain/zero/1.0/"
DEP_PAPER = (
    "Cavanagh, Bismark, Frank & Allen (2019), Multiple dissociations between comorbid "
    "depression and anxiety on reward and punishment processing: Evidence from "
    "computationally informed EEG, Computational Psychiatry 3:1-17, "
    "DOI 10.1162/cpsy_a_00024 (PMID 31149639); OpenNeuro ds003478 v1.1.0, "
    "DOI 10.18112/openneuro.ds003478.v1.1.0"
)
DEP_SOURCE = "Cavanagh et al. (2019) / University of Arizona / OpenNeuro ds003478 v1.1.0"
DEP_HZ = 500
DEP_POINTS = 1000  # 2.0 s @ 500 Hz native DMDX 2000 ms trigger epochs
DEP_PER_EYE_CONDITION = 15  # 15 Eyes-Closed + 15 Eyes-Open = 30 epochs/participant
DEP_EC_CODES = {"11", "13", "15"}
DEP_EO_CODES = {"12", "14", "16"}
DEP_EXCLUDED_PARTICIPANTS = {
    "sub-038": (
        "Original_ID=544 marked INVALID PARTICIPANT (BDI=NaN) in participants.tsv "
        "and excluded by Cavanagh due to unstable BDI between mass assessment and lab session"
    )
}
DEP_CHANNELS_64 = [
    "FP1", "FPZ", "FP2", "AF3", "AF4",
    "F7", "F5", "F3", "F1", "FZ", "F2", "F4", "F6", "F8",
    "FT7", "FC5", "FC3", "FC1", "FCZ", "FC2", "FC4", "FC6", "FT8",
    "T7", "C5", "C3", "C1", "CZ", "C2", "C4", "C6", "T8",
    "M1", "TP7", "CP5", "CP3", "CP1", "CPZ", "CP2", "CP4", "CP6", "TP8", "M2",
    "P7", "P5", "P3", "P1", "PZ", "P2", "P4", "P6", "P8",
    "PO7", "PO5", "PO3", "POZ", "PO4", "PO6", "PO8",
    "CB1", "O1", "OZ", "O2", "CB2",
]
DEP_LABELS = {
    "1": "low_bdi_control",
    "2": "high_bdi_depression",
}
DEP_NOTE = (
    "Binary clinical depression classification (low_bdi_control BDI <= 7 vs "
    "high_bdi_depression BDI >= 13; 75 low-BDI controls and 46 high-BDI participants, "
    "including 32 DSM SCID-interviewed participants; sub-038 / Original_ID=544 excluded "
    "per upstream INVALID PARTICIPANT annotation) across 121 college-age participants "
    "recorded at 500 Hz with a 64-channel Neuroscan SynAmps2 system (FP1..CB2, online "
    "reference between Cz and CPz, AFz ground; HEOG and VEOG excluded, and M2 globally "
    "removed due to flat cases -> 63 retained channels) during baseline resting-state "
    "run-01 (90 TRAIN = 2,700 cases, 31 TEST = 930 cases; deterministic 75/25 "
    "class-stratified whole-participant split). Extracts 30 strictly non-overlapping "
    "2.0-second (1,000-sample) resting epochs per participant starting at the authors' "
    "native DMDX 2,000 ms hardware triggers (first 15 Eyes-Closed codes 11/13/15 and "
    "first 15 Eyes-Open codes 12/14/16, ordered chronologically) in unmodified float64 "
    "microvolts without added filtering, resampling, baseline subtraction, or rereferencing."
)


def extract_ds003478_rest_epochs(
    events: list[dict],
    n_samples: int,
    points: int = DEP_POINTS,
    per_eye_condition: int = DEP_PER_EYE_CONDITION,
) -> list[dict]:
    """Select balanced Eyes-Closed (`11/13/15`) and Eyes-Open (`12/14/16`) 2.0 s trigger epochs.

    Converts 1-based EEGLAB `latency` values to 0-based sample indices, rejects any
    epoch crossing an EEGLAB `boundary` discontinuity or overlapping an earlier epoch,
    and returns `2 * per_eye_condition` epochs sorted chronologically.
    """
    ordered = sorted(events, key=lambda ev: float(ev["latency"]))
    boundaries = [
        int(np.rint(float(ev["latency"]))) - 1
        for ev in ordered
        if "boundary" in str(ev.get("type", "")).strip().lower()
    ]

    selected_by_eye: dict[str, list[dict]] = {"eyes_closed": [], "eyes_open": []}
    accepted_intervals: list[tuple[int, int]] = []

    for ev in ordered:
        code = str(ev.get("type", "")).strip()
        if code in DEP_EC_CODES:
            eye_cond = "eyes_closed"
        elif code in DEP_EO_CODES:
            eye_cond = "eyes_open"
        else:
            continue
        if len(selected_by_eye[eye_cond]) >= per_eye_condition:
            continue

        lat_1based = float(ev["latency"])
        s0 = int(np.rint(lat_1based)) - 1
        s1 = s0 + points
        if s0 < 0 or s1 > n_samples:
            continue
        if any(s0 < b_idx < s1 for b_idx in boundaries):
            continue
        if any(not (s1 <= a0 or s0 >= a1) for a0, a1 in accepted_intervals):
            continue

        accepted_intervals.append((s0, s1))
        selected_by_eye[eye_cond].append(
            dict(
                trigger_code=code,
                eyes_state=eye_cond,
                start_sample=s0,
                end_sample=s1,
                eeglab_latency_1based=lat_1based,
            )
        )
        if (
            len(selected_by_eye["eyes_closed"]) == per_eye_condition
            and len(selected_by_eye["eyes_open"]) == per_eye_condition
        ):
            break

    if len(selected_by_eye["eyes_closed"]) < per_eye_condition or len(selected_by_eye["eyes_open"]) < per_eye_condition:
        raise ValueError(
            f"Insufficient clean 2000 ms rest triggers: "
            f"EC={len(selected_by_eye['eyes_closed'])}, EO={len(selected_by_eye['eyes_open'])} "
            f"(required {per_eye_condition} each)"
        )

    combined = sorted(
        selected_by_eye["eyes_closed"] + selected_by_eye["eyes_open"],
        key=lambda item: item["start_sample"],
    )
    for idx in range(len(combined) - 1):
        if combined[idx]["end_sample"] > combined[idx + 1]["start_sample"]:
            raise ValueError("Selected ds003478 epochs overlap unexpectedly")
    return combined


def stage_ds003478(cache: Path) -> dict:
    """Clone/verify `ds003478` v1.1.0 metadata and download all 121 `run-01` `.set`/`.fdt` files."""
    cache.mkdir(parents=True, exist_ok=True)
    lock_doc = ROOT / "docs" / "ds003478-source-lock.json"
    receipt_path = cache / "download-receipt.json"
    if receipt_path.is_file():
        receipt = json.loads(receipt_path.read_text(encoding="utf-8"))
        if len(receipt.get("files", [])) >= 245 and all(
            (cache / f["name"]).is_file()
            and (cache / f["name"]).stat().st_size == f["bytes"]
            and sha(cache / f["name"]) == f["sha256"]
            for f in receipt["files"]
        ):
            dump(lock_doc, receipt)
            return receipt

    git_dir = cache.parent / "ds003478_git"
    if not (git_dir / "participants.tsv").is_file():
        if git_dir.exists():
            shutil.rmtree(git_dir)
        subprocess.run(
            ["git", "clone", "--depth", "1", "--branch", DEP_GIT_TAG, DEP_GIT_URL, str(git_dir)],
            check=True,
        )
    head_commit = subprocess.check_output(
        ["git", "-C", str(git_dir), "rev-parse", "HEAD"], text=True
    ).strip()
    if head_commit != DEP_GIT_COMMIT:
        raise ValueError(f"Unexpected ds003478 v1.1.0 commit: {head_commit} != {DEP_GIT_COMMIT}")

    rel_paths: list[str] = [
        "dataset_description.json",
        "participants.tsv",
        "participants.json",
        "README",
        "CHANGES",
        "code/Depression_Rest.m",
        "code/Convert2BIDS_PLCortDepression_REST.m",
    ]
    with (git_dir / "participants.tsv").open(encoding="utf-8-sig", newline="") as fh:
        for row in csv.DictReader(fh, delimiter="\t"):
            pid = row["participant_id"].strip()
            if pid in DEP_EXCLUDED_PARTICIPANTS:
                continue
            stem = f"{pid}/eeg/{pid}_task-Rest_run-01"
            for suffix in (
                "_channels.tsv",
                "_coordsystem.json",
                "_electrodes.tsv",
                "_events.json",
                "_events.tsv",
                "_eeg.json",
                "_eeg.set",
                "_eeg.fdt",
            ):
                rel_paths.append(f"{stem}{suffix}")

    def stage_one(rel_path: str) -> dict:
        src_git_file = git_dir / rel_path
        raw_ptr = src_git_file.read_bytes()
        m = _ANNEX_RE.search(raw_ptr.decode("latin1")) if len(raw_ptr) < 512 else None
        dest = cache / rel_path
        s3_url = f"{DEP_S3_BASE}/{rel_path}"
        if m is not None:
            exp_bytes, exp_md5 = int(m.group(1)), m.group(2)
            hashes = _stream_verified_file(s3_url, dest, expected_bytes=exp_bytes, expected_md5=exp_md5)
        else:
            dest.parent.mkdir(parents=True, exist_ok=True)
            dest.write_bytes(raw_ptr)
            md5_hex, sha_hex = _md5_and_sha256(dest)
            hashes = dict(bytes=len(raw_ptr), md5=md5_hex, checksum=f"sha256:{sha_hex}", sha256=sha_hex)
        return dict(name=rel_path, url=s3_url, **hashes)

    with ThreadPoolExecutor(max_workers=8) as pool:
        file_entries = list(pool.map(stage_one, rel_paths))
    file_entries.sort(key=lambda f: f["name"])

    desc_json = json.loads((cache / "dataset_description.json").read_text(encoding="utf-8"))
    if desc_json.get("License") != "CC0":
        raise ValueError(f"Unexpected ds003478 License field: {desc_json.get('License')!r}")

    receipt = dict(
        dataset=DEP_DATASET_NAME,
        source_record_id=f"openneuro:ds003478:{DEP_GIT_TAG}",
        source_git_commit=head_commit,
        source_revision=f"OpenNeuro ds003478 v{DEP_GIT_TAG} (commit {head_commit}, DOI {DEP_DOI})",
        licence=DEP_LICENCE,
        licence_evidence="dataset_description.json License='CC0'",
        source_urls=[
            f"https://doi.org/{DEP_DOI}",
            f"https://openneuro.org/datasets/ds003478/versions/{DEP_GIT_TAG}",
        ],
        files=file_entries,
    )
    for alias in ("download-receipt.json", "source-record.json", "original-source-lock.json"):
        dump(cache / alias, receipt)
    dump(lock_doc, receipt)
    return receipt


def ds003478_records(cache: Path, spec: dict):
    participants: list[tuple[str, str, str, dict]] = []
    with (cache / "participants.tsv").open(encoding="utf-8-sig", newline="") as fh:
        for row in csv.DictReader(fh, delimiter="\t"):
            pid = row["participant_id"].strip()
            if pid in DEP_EXCLUDED_PARTICIPANTS:
                continue
            bdi = float(row["BDI"].strip())
            if bdi <= 7.0:
                code, src_lbl = "1", "low_bdi_control"
            elif bdi >= 13.0:
                code, src_lbl = "2", "high_bdi_depression"
            else:
                raise ValueError(f"Unexpected intermediate BDI={bdi} for {pid}")
            participants.append((pid, code, src_lbl, dict(row)))

    participants.sort(key=lambda t: t[0])
    if len(participants) != 121:
        raise ValueError(f"Expected 121 valid participants in ds003478, got {len(participants)}")

    subj_to_lbl = {pid: code for pid, code, _, _ in participants}
    train_ids = stratified_subject_split(subj_to_lbl, train_ratio=0.75)
    spec["_state"]["train_subjects"] = train_ids
    spec["train_subjects"] = len(train_ids)

    electrodes_ref: list[dict] | None = None
    for pid, code, src_lbl, demo in participants:
        rel_stem = f"{pid}/eeg/{pid}_task-Rest_run-01"
        set_path = cache / f"{rel_stem}_eeg.set"
        fdt_path = cache / f"{rel_stem}_eeg.fdt"
        elec_path = cache / f"{rel_stem}_electrodes.tsv"
        json_path = cache / f"{rel_stem}_eeg.json"

        mat = scipy.io.loadmat(set_path, simplify_cells=True)
        eeg = mat.get("EEG", mat)
        all_ch_names = [str(c["labels"]).strip() for c in eeg["chanlocs"]]
        if len(all_ch_names) < 64 or all_ch_names[:64] != DEP_CHANNELS_64:
            raise ValueError(f"Unexpected first 64 EEG channels in {set_path.name}: {all_ch_names[:64]}")
        aux_channels = all_ch_names[64:]

        nbchan, pnts, srate = int(eeg["nbchan"]), int(eeg["pnts"]), float(eeg["srate"])
        if srate != float(DEP_HZ) or int(eeg["trials"]) != 1:
            raise ValueError(f"Unexpected EEGLAB srate/trials in {set_path.name}: {srate}, {eeg['trials']}")

        raw_f32 = np.fromfile(fdt_path, dtype="<f4")
        if raw_f32.size != nbchan * pnts:
            raise ValueError(f"FDT float count mismatch in {fdt_path.name}: {raw_f32.size} != {nbchan * pnts}")
        eeg64_uV = np.ascontiguousarray(raw_f32.reshape((nbchan, pnts), order="F")[:64], dtype="<f8")
        del raw_f32
        if not np.isfinite(eeg64_uV).all():
            raise ValueError(f"Non-finite values in {fdt_path.name}")

        if electrodes_ref is None and elec_path.is_file():
            with elec_path.open(encoding="utf-8-sig", newline="") as ef:
                elec_rows = list(csv.DictReader(ef, delimiter="\t"))
            if [r["name"].strip() for r in elec_rows[:64]] == DEP_CHANNELS_64:
                electrodes_ref = elec_rows[:64]
                spec["_electrodes"] = electrodes_ref

        eeg_props = json.loads(json_path.read_text(encoding="utf-8"))
        raw_events = eeg["event"] if isinstance(eeg["event"], list) else list(eeg["event"])
        epochs_meta = extract_ds003478_rest_epochs(raw_events, n_samples=pnts)

        rel_set = f"{rel_stem}_eeg.set"
        rows = []
        wins = []
        for ep_idx, em in enumerate(epochs_meta):
            s0 = em["start_sample"]
            win = np.ascontiguousarray(eeg64_uV[:, s0 : s0 + DEP_POINTS], dtype="<f8")
            if np.any(np.all(win == 0, axis=0)):
                raise ValueError(f"All-channel zero dropout inside selected epoch in {set_path.name} at {s0}")
            wins.append(win)
            r = core.base_row(
                pid,
                "ses-01",
                "run-01",
                rel_set,
                ep_idx,
                s0,
                DEP_POINTS,
                DEP_HZ,
                src_lbl,
                code,
            )
            r.update(
                sample_reference=SAMPLE_REF_CONT,
                source_event_sample_1based=em["eeglab_latency_1based"],
                dmdx_trigger_code=em["trigger_code"],
                eyes_state=em["eyes_state"],
                source_fdt_file=f"{rel_stem}_eeg.fdt",
                bdi_score=demo.get("BDI", ""),
                scid_status=demo.get("SCID", ""),
                original_recording_id=demo.get("Original_ID", ""),
            )
            rows.append(r)

        info = dict(
            recording_id=rel_set,
            participant_id=pid,
            session_id="ses-01",
            run_id="run-01",
            source_file=rel_set,
            source_fdt_file=f"{rel_stem}_eeg.fdt",
            source_file_sha256=sha(set_path),
            source_fdt_sha256=sha(fdt_path),
            native_sampling_frequency_hz=float(DEP_HZ),
            native_samples=pnts,
            native_channels=nbchan,
            selected_eeg_channels=64,
            excluded_auxiliary_channels=aux_channels,
            source_eeg_indices=list(range(64)),
            bids_eeg_metadata=eeg_props,
            participant_demographics=demo,
            retained_trials=len(wins),
        )
        del eeg64_uV
        yield np.stack(wins, axis=0), rows, list(DEP_CHANNELS_64), info


# ---------------------------------------------------------------------------
# 2. Horakova2025ATTLAPSE -> AdultADHDAttention (Zenodo 21472774)
# ---------------------------------------------------------------------------
ADHD_DATASET_NAME = "AdultADHDAttention"
ADHD_SOURCE_KEY = "attlapse_zenodo_21472774"
ADHD_ZENODO_ID = "21472774"
ADHD_CONCEPT_DOI = "10.5281/zenodo.17314289"
ADHD_RECORD_DOI = "10.5281/zenodo.21472774"
ADHD_ZENODO_API = f"https://zenodo.org/api/records/{ADHD_ZENODO_ID}"
ADHD_ZIP_URL = f"https://zenodo.org/api/records/{ADHD_ZENODO_ID}/files/BIDS.zip/content"
ADHD_ZIP_BYTES = 38055298155
ADHD_ZIP_MD5 = "cbc74fa69fb373a6899424a3193e4e26"
ADHD_TAIL_BYTES = 25165824  # Final 24 MiB containing BIDS/phenotype/* + Central Directory
ADHD_SOURCEDATA_END_BYTE = 18806792500  # Strictly covers all 563 BIDS/sourcedata/* entries
ADHD_LICENCE = "CC-BY-4.0"
ADHD_LICENCE_URL = "https://creativecommons.org/licenses/by/4.0/"
ADHD_PAPER = (
    "Horakova, Weibel, Tissot, Pham, Costache & Bonnefond (2026), Effects of "
    "mind-wandering on cognitive and neural processes: Identifying specific impairments "
    "in adults with attention-deficit/hyperactivity disorder, Cortex, "
    "DOI 10.1016/j.cortex.2026.07.005 (preprint bioRxiv DOI 10.1101/2025.09.19.677328); "
    "ATTLAPSE Zenodo 21472774, DOI 10.5281/zenodo.21472774"
)
ADHD_SOURCE = (
    "Horakova et al. (2026) / University Hospitals of Strasbourg & INSERM U1114 / "
    "ATTLAPSE Zenodo 21472774"
)
ADHD_HZ = 512
ADHD_POINTS = 768  # 1.5 s @ 512 Hz post-stimulus No-Go response-inhibition target window
ADHD_CHANNELS_64 = [
    "Fp1", "AF7", "AF3", "F1", "F3", "F5", "F7", "FT7",
    "FC5", "FC3", "FC1", "C1", "C3", "C5", "T7", "TP7",
    "CP5", "CP3", "CP1", "P1", "P3", "P5", "P7", "P9",
    "PO7", "PO3", "O1", "Iz", "Oz", "POz", "Pz", "CPz",
    "Fpz", "Fp2", "AF8", "AF4", "AFz", "Fz", "F2", "F4",
    "F6", "F8", "FT8", "FC6", "FC4", "FC2", "FCz", "Cz",
    "C2", "C4", "C6", "T8", "TP8", "CP6", "CP4", "CP2",
    "P2", "P4", "P6", "P8", "P10", "PO8", "PO4", "O2",
]
ADHD_LABELS = {
    "1": "healthy_control",
    "2": "adhd_medication_naive",
}
ADHD_NOTE = (
    "Binary clinical adult ADHD classification (healthy_control sub-T* vs "
    "adhd_medication_naive sub-P*) across 56 adult participants (28 medication-naive "
    "clinically diagnosed ADHD patients and 28 healthy controls, ages 18-59; 42 TRAIN "
    "21/21, 14 TEST 7/7; deterministic 75/25 class-stratified whole-participant split) "
    "recorded with a 64-channel BioSemi ActiveTwo extended 10-20 scalp EEG system "
    "(CMS/DRL reference, sampled offline at 512 Hz; earlobe, EOG, EMG, and Status "
    "auxiliary channels excluded) during the Sustained Attention to Response Task (SART "
    "Go/No-Go). Extracts all complete, strictly non-overlapping 1.5-second (768-sample) "
    "response-inhibition target epochs starting at native stimulus_no_go (value=2, "
    "digit 3) onsets from raw BIDS/sourcedata/ recordings, calibrated in float64 "
    "microvolts via native BrainVision 0.1 uV channel resolutions without added "
    "filtering, baseline subtraction, or rereferencing."
)


class _TailZipReader(io.RawIOBase):
    """Seekable wrapper over the cached tail slice of a remote ZIP archive."""

    def __init__(self, total_size: int, tail_bytes: bytes) -> None:
        self._size = total_size
        self._tail = tail_bytes
        self._tail_start = total_size - len(tail_bytes)
        self._pos = 0

    def seekable(self) -> bool:
        return True

    def readable(self) -> bool:
        return True

    def seek(self, offset: int, whence: int = io.SEEK_SET) -> int:
        if whence == io.SEEK_SET:
            self._pos = offset
        elif whence == io.SEEK_CUR:
            self._pos += offset
        elif whence == io.SEEK_END:
            self._pos = self._size + offset
        return self._pos

    def tell(self) -> int:
        return self._pos

    def readinto(self, b) -> int:
        if self._pos < self._tail_start:
            raise RuntimeError(f"Attempted read at offset {self._pos} before tail {self._tail_start}")
        off = self._pos - self._tail_start
        chunk = self._tail[off : off + len(b)]
        b[: len(chunk)] = chunk
        self._pos += len(chunk)
        return len(chunk)


class _ContiguousRangeCursor:
    """Sequential byte reader over a single HTTP Range response."""

    def __init__(self, resp, start_offset: int) -> None:
        self._resp = resp
        self.pos = start_offset

    def read_exact(self, n: int) -> bytes:
        chunks: list[bytes] = []
        rem = n
        while rem > 0:
            buf = self._resp.read(min(rem, 4 * 1024 * 1024))
            if not buf:
                raise EOFError(f"Unexpected EOF at offset {self.pos} with {rem} bytes remaining")
            chunks.append(buf)
            self.pos += len(buf)
            rem -= len(buf)
        return b"".join(chunks) if len(chunks) > 1 else (chunks[0] if chunks else b"")

    def skip_to(self, target_offset: int) -> None:
        if target_offset < self.pos:
            raise ValueError(f"Cannot seek backwards from {self.pos} to {target_offset}")
        rem = target_offset - self.pos
        while rem > 0:
            buf = self._resp.read(min(rem, 4 * 1024 * 1024))
            if not buf:
                raise EOFError(f"Unexpected EOF while advancing to {target_offset}")
            self.pos += len(buf)
            rem -= len(buf)


def extract_attlapse_nogo_trials(
    event_rows: list[dict],
    n_samples: int,
    points: int = ADHD_POINTS,
) -> tuple[list[dict], list[dict]]:
    """Extract complete, strictly non-overlapping `stimulus_no_go` (`value=2`) 1.5 s epochs."""
    stim_events = []
    for row in event_rows:
        ttype = str(row["trial_type"]).strip()
        if ttype in {"stimulus_go", "stimulus_no_go"}:
            stim_events.append(
                dict(
                    trial_type=ttype,
                    value=str(row["value"]).strip(),
                    sample=int(row["sample"]),
                    onset_s=float(row["onset"]),
                )
            )
    stim_events.sort(key=lambda ev: ev["sample"])

    extracted: list[dict] = []
    dropped: list[dict] = []
    prev_end = 0
    for idx, ev in enumerate(stim_events):
        if ev["trial_type"] != "stimulus_no_go":
            continue
        s0 = ev["sample"]
        s1 = s0 + points
        next_stim_sample = stim_events[idx + 1]["sample"] if idx + 1 < len(stim_events) else None
        if s0 < 0 or s1 > n_samples:
            dropped.append(dict(sample=s0, onset_s=ev["onset_s"], reason="exceeds_recording_bounds"))
            continue
        if s0 < prev_end:
            dropped.append(dict(sample=s0, onset_s=ev["onset_s"], reason="overlaps_previous_nogo_window"))
            continue
        if next_stim_sample is not None and s1 > next_stim_sample:
            dropped.append(
                dict(
                    sample=s0,
                    onset_s=ev["onset_s"],
                    next_stimulus_sample=next_stim_sample,
                    reason="overlaps_subsequent_stimulus_onset",
                )
            )
            continue
        prev_end = s1
        extracted.append(
            dict(
                stimulus_ordinal=idx + 1,
                nogo_ordinal=len(extracted) + 1,
                start_sample=s0,
                end_sample=s1,
                onset_s=ev["onset_s"],
                trigger_value=ev["value"],
                next_stimulus_sample=next_stim_sample,
            )
        )
    if not extracted:
        raise ValueError("No valid stimulus_no_go trials found in ATTLAPSE events.tsv")
    return extracted, dropped


def stage_attlapse(cache: Path) -> dict:
    """Stream and CRC32/SHA256-verify `BIDS/sourcedata/` + `BIDS/phenotype/` from Zenodo `21472774`."""
    cache.mkdir(parents=True, exist_ok=True)
    lock_doc = ROOT / "docs" / "attlapse2026-source-lock.json"
    receipt_path = cache / "download-receipt.json"
    if receipt_path.is_file():
        receipt = json.loads(receipt_path.read_text(encoding="utf-8"))
        if len(receipt.get("files", [])) == 567 and all(
            (cache / f["name"]).is_file()
            and (cache / f["name"]).stat().st_size == f["bytes"]
            and sha(cache / f["name"]) == f["sha256"]
            for f in receipt["files"]
        ):
            dump(lock_doc, receipt)
            return receipt

    z_record = json.loads(_http_bytes(ADHD_ZENODO_API).decode("utf-8"))
    lic_id = z_record.get("metadata", {}).get("license", {}).get("id", "").lower()
    if not lic_id.startswith("cc-by"):
        raise ValueError(f"Unexpected Zenodo 21472774 licence id: {lic_id!r}")
    fmeta = z_record["files"][0]
    if int(fmeta["size"]) != ADHD_ZIP_BYTES or fmeta["checksum"] != f"md5:{ADHD_ZIP_MD5}":
        raise ValueError(f"Unexpected Zenodo 21472774 BIDS.zip metadata: {fmeta}")

    tail_cache = cache / "_bids_zip_tail.bin"
    if not tail_cache.is_file() or tail_cache.stat().st_size != ADHD_TAIL_BYTES:
        tail_data = _http_bytes(
            ADHD_ZIP_URL,
            headers={"Range": f"bytes={ADHD_ZIP_BYTES - ADHD_TAIL_BYTES}-{ADHD_ZIP_BYTES - 1}"},
            timeout=120,
        )
        if len(tail_data) != ADHD_TAIL_BYTES:
            raise ValueError(f"Short tail Range read: {len(tail_data)} != {ADHD_TAIL_BYTES}")
        tail_cache.write_bytes(tail_data)
    else:
        tail_data = tail_cache.read_bytes()

    zf_tail = zipfile.ZipFile(_TailZipReader(ADHD_ZIP_BYTES, tail_data))
    pheno_infos = [
        i for i in zf_tail.infolist()
        if i.filename.startswith("BIDS/phenotype/") and not i.is_dir()
    ]
    src_infos = sorted(
        (
            i for i in zf_tail.infolist()
            if i.filename.startswith("BIDS/sourcedata/") and not i.is_dir()
        ),
        key=lambda i: i.header_offset,
    )
    if len(pheno_infos) != 4 or len(src_infos) != 563:
        raise ValueError(f"Unexpected ATTLAPSE member counts: pheno={len(pheno_infos)}, src={len(src_infos)}")

    # 1. Extract BIDS/phenotype/* directly from the already-downloaded tail slice (0 HTTP requests)
    file_records: dict[str, dict] = {}
    for info in pheno_infos:
        rel_name = info.filename.removeprefix("BIDS/")
        dest = cache / rel_name
        raw_bytes = zf_tail.read(info.filename)
        if len(raw_bytes) != info.file_size or (zlib.crc32(raw_bytes) & 0xFFFFFFFF) != info.CRC:
            raise ValueError(f"CRC32/size mismatch extracting {info.filename}")
        dest.parent.mkdir(parents=True, exist_ok=True)
        dest.write_bytes(raw_bytes)
        md5_hex, sha_hex = _md5_and_sha256(dest)
        file_records[rel_name] = dict(
            name=rel_name,
            zip_member=info.filename,
            zip_crc32=f"{info.CRC:08x}",
            bytes=info.file_size,
            md5=md5_hex,
            checksum=f"sha256:{sha_hex}",
            sha256=sha_hex,
        )

    # 2. Stream BIDS/sourcedata/* sequentially in a single resumable HTTP Range stream
    idx = 0
    attempts = 0
    while idx < len(src_infos):
        info0 = src_infos[idx]
        rel0 = info0.filename.removeprefix("BIDS/")
        dest0 = cache / rel0
        if dest0.is_file() and dest0.stat().st_size == info0.file_size:
            md5_hex, sha_hex = _md5_and_sha256(dest0)
            file_records[rel0] = dict(
                name=rel0,
                zip_member=info0.filename,
                zip_crc32=f"{info0.CRC:08x}",
                bytes=info0.file_size,
                md5=md5_hex,
                checksum=f"sha256:{sha_hex}",
                sha256=sha_hex,
            )
            idx += 1
            continue

        start_byte = info0.header_offset
        print(
            f"[{ADHD_DATASET_NAME}] Streaming BIDS/sourcedata from member {idx + 1}/{len(src_infos)} "
            f"(byte {start_byte:,} .. {ADHD_SOURCEDATA_END_BYTE:,})...",
            flush=True,
        )
        req = urllib.request.Request(
            ADHD_ZIP_URL,
            headers={
                "User-Agent": "Neuroverse-prep/1.0",
                "Range": f"bytes={start_byte}-{ADHD_SOURCEDATA_END_BYTE}",
            },
        )
        try:
            with urllib.request.urlopen(req, context=_ssl_ctx(), timeout=300) as resp:
                cursor = _ContiguousRangeCursor(resp, start_byte)
                while idx < len(src_infos):
                    info = src_infos[idx]
                    rel_name = info.filename.removeprefix("BIDS/")
                    dest = cache / rel_name
                    cursor.skip_to(info.header_offset)
                    lhdr = cursor.read_exact(30)
                    sig, _ver, _flg, comp_method, *_rest, fn_len, ex_len = struct.unpack(
                        "<4sHHHHHIIIHH", lhdr
                    )
                    if sig != b"PK\x03\x04":
                        raise ValueError(f"Invalid ZIP local header signature at {info.header_offset}: {sig!r}")
                    cursor.read_exact(fn_len + ex_len)

                    dest.parent.mkdir(parents=True, exist_ok=True)
                    tmp = dest.with_suffix(dest.suffix + ".part")
                    decomp = zlib.decompressobj(-zlib.MAX_WBITS) if comp_method == 8 else None
                    if comp_method not in (0, 8):
                        raise ValueError(f"Unsupported ZIP compression method {comp_method} for {info.filename}")

                    crc = 0
                    md5 = hashlib.md5()
                    sha256 = hashlib.sha256()
                    written = 0
                    rem_comp = info.compress_size
                    with tmp.open("wb") as out:
                        while rem_comp > 0:
                            c_chunk = cursor.read_exact(min(rem_comp, 4 * 1024 * 1024))
                            rem_comp -= len(c_chunk)
                            raw_chunk = decomp.decompress(c_chunk) if decomp is not None else c_chunk
                            if raw_chunk:
                                out.write(raw_chunk)
                                crc = zlib.crc32(raw_chunk, crc)
                                md5.update(raw_chunk)
                                sha256.update(raw_chunk)
                                written += len(raw_chunk)
                        if decomp is not None:
                            tail_raw = decomp.flush()
                            if tail_raw:
                                out.write(tail_raw)
                                crc = zlib.crc32(tail_raw, crc)
                                md5.update(tail_raw)
                                sha256.update(tail_raw)
                                written += len(tail_raw)

                    crc &= 0xFFFFFFFF
                    if written != info.file_size or crc != info.CRC:
                        tmp.unlink(missing_ok=True)
                        raise ValueError(
                            f"ZIP member verification failed on {info.filename}: "
                            f"bytes {written}!={info.file_size}, crc {crc:08x}!={info.CRC:08x}"
                        )
                    tmp.replace(dest)
                    md5_hex, sha_hex = md5.hexdigest(), sha256.hexdigest()
                    file_records[rel_name] = dict(
                        name=rel_name,
                        zip_member=info.filename,
                        zip_crc32=f"{info.CRC:08x}",
                        bytes=written,
                        md5=md5_hex,
                        checksum=f"sha256:{sha_hex}",
                        sha256=sha_hex,
                    )
                    idx += 1
                    attempts = 0
                    if idx % 50 == 0 or idx == len(src_infos):
                        print(f"[{ADHD_DATASET_NAME}] Extracted & verified {idx}/{len(src_infos)} sourcedata files", flush=True)
        except (EOFError, OSError, urllib.error.URLError) as exc:
            attempts += 1
            if attempts > 8:
                raise
            wait_s = min(30, 5 * attempts)
            print(f"[{ADHD_DATASET_NAME}] Stream interrupted at member {idx + 1} ({exc}); resuming in {wait_s}s...", flush=True)
            time.sleep(wait_s)

    tail_cache.unlink(missing_ok=True)
    ordered_files = sorted(file_records.values(), key=lambda f: f["name"])
    receipt = dict(
        dataset=ADHD_DATASET_NAME,
        source_record_id=f"zenodo:{ADHD_ZENODO_ID}",
        source_revision=(
            f"Zenodo record {ADHD_ZENODO_ID} BIDS.zip (bytes={ADHD_ZIP_BYTES}, md5={ADHD_ZIP_MD5}; "
            f"concept DOI {ADHD_CONCEPT_DOI})"
        ),
        parent_archive=dict(
            filename="BIDS.zip",
            url=ADHD_ZIP_URL,
            bytes=ADHD_ZIP_BYTES,
            md5=ADHD_ZIP_MD5,
            note="Extracted all 563 raw BIDS/sourcedata/* and 4 BIDS/phenotype/* members; BIDS/derivatives/* excluded",
        ),
        licence=ADHD_LICENCE,
        licence_evidence=(
            f"Zenodo API records/{ADHD_ZENODO_ID} metadata.license.id={lic_id!r} "
            "and sourcedata/dataset_description.json License='CC BY'"
        ),
        source_urls=[
            f"https://zenodo.org/records/{ADHD_ZENODO_ID}",
            f"https://doi.org/{ADHD_RECORD_DOI}",
            f"https://doi.org/{ADHD_CONCEPT_DOI}",
        ],
        files=ordered_files,
    )
    for alias in ("download-receipt.json", "source-record.json", "original-source-lock.json"):
        dump(cache / alias, receipt)
    dump(lock_doc, receipt)
    return receipt


def attlapse_records(cache: Path, spec: dict):
    demographics: dict[str, dict] = {}
    with (cache / "phenotype" / "demographic.tsv").open(encoding="utf-8-sig", newline="") as fh:
        for row in csv.DictReader(fh, delimiter="\t"):
            raw_id = row["participant_id"].strip()
            pid = raw_id if raw_id.startswith("sub-") else f"sub-{raw_id}"
            demographics[pid] = dict(row)

    asrs_scores: dict[str, dict] = {}
    with (cache / "phenotype" / "ASRS.tsv").open(encoding="utf-8-sig", newline="") as fh:
        for row in csv.DictReader(fh, delimiter="\t"):
            raw_id = row["participant_id"].strip()
            pid = raw_id if raw_id.startswith("sub-") else f"sub-{raw_id}"
            asrs_scores[pid] = dict(row)

    if len(demographics) != 56:
        raise ValueError(f"Expected 56 participants in ATTLAPSE demographic.tsv, got {len(demographics)}")

    subj_to_lbl: dict[str, str] = {}
    for pid in sorted(demographics):
        if pid.startswith("sub-T"):
            subj_to_lbl[pid] = "1"
        elif pid.startswith("sub-P"):
            subj_to_lbl[pid] = "2"
        else:
            raise ValueError(f"Unexpected ATTLAPSE participant prefix: {pid}")
    if Counter(subj_to_lbl.values()) != {"1": 28, "2": 28}:
        raise ValueError(f"Unexpected ATTLAPSE group counts: {Counter(subj_to_lbl.values())}")

    train_ids = stratified_subject_split(subj_to_lbl, train_ratio=0.75)
    spec["_state"]["train_subjects"] = train_ids
    spec["train_subjects"] = len(train_ids)

    all_dropped: dict[str, list[dict]] = {}
    for pid in sorted(demographics):
        code = subj_to_lbl[pid]
        src_lbl = ADHD_LABELS[code]
        rel_stem = f"sourcedata/{pid}/eeg/{pid}_task-sart"
        vhdr_path = cache / f"{rel_stem}_eeg.vhdr"
        eeg_path = cache / f"{rel_stem}_eeg.eeg"
        ch_path = cache / f"{rel_stem}_channels.tsv"
        ev_path = cache / f"{rel_stem}_events.tsv"
        json_path = cache / f"{rel_stem}_eeg.json"

        with ch_path.open(encoding="utf-8-sig", newline="") as cf:
            ch_rows = list(csv.DictReader(cf, delimiter="\t"))
        eeg_indices = [i for i, r in enumerate(ch_rows) if r["type"].strip() == "EEG"]
        eeg_names = [ch_rows[i]["name"].strip() for i in eeg_indices]
        if eeg_indices != list(range(64)) or eeg_names != ADHD_CHANNELS_64:
            raise ValueError(f"Unexpected EEG channel order in {ch_path.name}: {eeg_names}")
        aux_names = [r["name"].strip() for i, r in enumerate(ch_rows) if i not in set(eeg_indices)]

        data_all_uV, bv_meta = decode_brainvision(vhdr_path)
        if not np.isclose(bv_meta["native_sampling_frequency_hz"], float(ADHD_HZ), rtol=1e-5):
            raise ValueError(f"Unexpected sampling rate in {vhdr_path.name}: {bv_meta['native_sampling_frequency_hz']}")
        if bv_meta["native_channel_names"][:64] != ADHD_CHANNELS_64:
            raise ValueError(f"BrainVision header channel mismatch in {vhdr_path.name}")
        eeg64_uV = np.ascontiguousarray(data_all_uV[:64], dtype="<f8")
        n_samples = int(eeg64_uV.shape[1])
        del data_all_uV
        if not np.isfinite(eeg64_uV).all():
            raise ValueError(f"Non-finite values in {eeg_path.name}")

        with ev_path.open(encoding="utf-8-sig", newline="") as ef:
            ev_rows = list(csv.DictReader(ef, delimiter="\t"))
        trials_meta, dropped = extract_attlapse_nogo_trials(ev_rows, n_samples=n_samples)
        if dropped:
            all_dropped[pid] = dropped

        eeg_props = json.loads(json_path.read_text(encoding="utf-8"))
        rel_vhdr = f"{rel_stem}_eeg.vhdr"
        rows = []
        wins = []
        asrs = asrs_scores.get(pid, {})
        demo = demographics[pid]
        for t_idx, tm in enumerate(trials_meta):
            s0 = tm["start_sample"]
            win = np.ascontiguousarray(eeg64_uV[:, s0 : s0 + ADHD_POINTS], dtype="<f8")
            if np.any(np.all(win == 0, axis=0)):
                all_dropped.setdefault(pid, []).append(
                    dict(sample=s0, onset_s=tm["onset_s"], reason="all_channel_zero_dropout")
                )
                continue
            wins.append(win)
            r = core.base_row(
                pid,
                "ses-01",
                "run-01",
                rel_vhdr,
                len(rows),
                s0,
                ADHD_POINTS,
                ADHD_HZ,
                src_lbl,
                code,
            )
            r.update(
                sample_reference=SAMPLE_REF_CONT,
                stimulus_ordinal=tm["stimulus_ordinal"],
                nogo_ordinal=tm["nogo_ordinal"],
                event_onset_seconds=tm["onset_s"],
                trigger_value=tm["trigger_value"],
                source_eeg_file=f"{rel_stem}_eeg.eeg",
                total_asrs_score=asrs.get("total_ASRS_score", ""),
            )
            rows.append(r)

        if not wins:
            raise ValueError(f"Zero retained No-Go trials for {pid}")

        info = dict(
            recording_id=rel_vhdr,
            participant_id=pid,
            session_id="ses-01",
            run_id="run-01",
            source_file=rel_vhdr,
            source_eeg_file=f"{rel_stem}_eeg.eeg",
            source_file_sha256=sha(vhdr_path),
            source_eeg_sha256=sha(eeg_path),
            selected_eeg_channels=64,
            excluded_auxiliary_channels=aux_names,
            source_eeg_indices=list(range(64)),
            bids_eeg_metadata=eeg_props,
            participant_demographics=demo,
            asrs_summary={
                k: asrs.get(k, "")
                for k in ("total_ASRS_score", "inattention_score", "impulsivity_hyperactivity_score")
            },
            retained_trials=len(wins),
            dropped_nogo_trials=all_dropped.get(pid, []),
            **bv_meta,
        )
        del eeg64_uV
        gc.collect()
        yield np.stack(wins, axis=0), rows, list(ADHD_CHANNELS_64), info

    spec["_dropped_trials"] = all_dropped


# ---------------------------------------------------------------------------
# End-to-end runners
# ---------------------------------------------------------------------------
def _force_rmtree(path: Path) -> None:
    shutil.rmtree(path, onexc=lambda fn, p, _exc: (os.chmod(p, stat.S_IWRITE), fn(p)))


def _assert_amplitude_sanity(folder: Path, dataset_name: str) -> dict:
    from aeon.datasets import load_from_ts_file

    x_tr, _ = load_from_ts_file(str(folder / f"{dataset_name}_TRAIN.ts"))
    stds = np.std(x_tr, axis=2)
    med_std = float(np.median(stds))
    p95_std = float(np.percentile(stds, 95))
    if not (0.5 <= med_std <= 500.0):
        raise ValueError(f"Out-of-range median channel std ({med_std:.4f} uV) in {dataset_name}_TRAIN.ts")
    return dict(train_median_channel_std_uV=round(med_std, 4), train_p95_channel_std_uV=round(p95_std, 4))


def prepare_depression_rest(
    cache_root: Path = Path("C:/Data/EEGSources"),
    output_root: Path = Path("C:/Data/EEG"),
    purge_cache: bool = True,
) -> dict:
    cache_root = Path(cache_root)
    output_root = Path(output_root)
    output_root.mkdir(parents=True, exist_ok=True)
    sub_cache = f"{DEP_DATASET_NAME}/{DEP_SOURCE_KEY}"
    cache = cache_root / sub_cache

    c_before = disk_free_gb(output_root)
    print(f"[{DEP_DATASET_NAME}] Staging ds003478 v1.1.0 run-01 (free={c_before:.2f} GB)...", flush=True)
    stage_ds003478(cache)

    cache_ev = [
        fn for fn in (
            "dataset_description.json",
            "participants.tsv",
            "participants.json",
            "README",
            "CHANGES",
            "original-source-lock.json",
        )
        if (cache / fn).is_file()
    ]
    split_desc = (
        "Deterministic 75/25 class-stratified whole-participant split in sorted BIDS ID order "
        "(first 56 of 75 low-BDI controls + first 34 of 46 high-BDI depression = 90 TRAIN "
        "participants / 2,700 cases; remaining 19 low-BDI + 12 high-BDI = 31 TEST "
        "participants / 930 cases; zero shared participants)."
    )
    state: dict = {}
    spec = dict(
        name=DEP_DATASET_NAME,
        source=DEP_SOURCE,
        cache=sub_cache,
        hz=DEP_HZ,
        points=DEP_POINTS,
        classes=len(DEP_LABELS),
        train_subjects=90,
        licence=DEP_LICENCE,
        licence_url=DEP_LICENCE_URL,
        moabb_revision=None,
        doi=DEP_DOI,
        paper=sanitise_text(DEP_PAPER),
        labels=DEP_LABELS,
        splitter=lambda people, chunks, st=state: st["train_subjects"],
        evidence_files=["ds003478-source-lock.json"],
        cache_evidence_files=cache_ev,
        conversion_files=["prepare_clinical_final_pair.py"],
        intermediate_directory="classification-intermediate-full",
        note=sanitise_text(DEP_NOTE),
        _state=state,
        metadata_updates=dict(
            domain="Med",
            original_source_url="https://openneuro.org/datasets/ds003478/versions/1.1.0",
            paper_reference=sanitise_text(DEP_PAPER),
            eeg_reference="Between Cz & CPz",
            eeg_ground="AFz",
            split_definition=split_desc,
            excluded_participants=[
                dict(participant_id=k, reason=v) for k, v in sorted(DEP_EXCLUDED_PARTICIPANTS.items())
            ],
        ),
    )
    core.SPECS[DEP_SOURCE_KEY] = spec
    core.READERS[DEP_SOURCE_KEY] = ds003478_records

    result = core.prepare(DEP_SOURCE_KEY, cache_root, output_root)
    folder = Path(result["path"])
    m = json.loads((folder / f"{DEP_DATASET_NAME}_metadata.json").read_text(encoding="utf-8"))

    elec_rows = spec.get("_electrodes", [])
    for sensor in m["sensors"]:
        idx = sensor["pre_flat_removal_array_index"]
        sensor["native_channel_index"] = idx
        if idx < len(elec_rows):
            er = elec_rows[idx]
            if er.get("x") not in (None, "", "n/a"):
                sensor["bids_x"] = float(er["x"])
                sensor["bids_y"] = float(er["y"])
                sensor["bids_z"] = float(er["z"])
        sensor["identity_evidence"] = (
            "First 64 scalp EEG channels FP1..CB2 of Neuroscan SynAmps2 chanlocs and "
            "BIDS *_channels.tsv (HEOG and VEOG excluded), verified identical across all 121 recordings"
        )

    result = finish(
        result,
        m,
        spec["evidence_files"],
        spec["conversion_files"],
        dict(
            label_mapping=DEP_LABELS,
            split_definition=split_desc,
            excluded_participants=[
                dict(participant_id=k, reason=v) for k, v in sorted(DEP_EXCLUDED_PARTICIPANTS.items())
            ],
        ),
    )
    _refresh_manifest_hashes(folder, DEP_DATASET_NAME)
    write_participant_id_sidecars(folder, DEP_DATASET_NAME)
    verify_final(result)
    amp_stats = _assert_amplitude_sanity(folder, DEP_DATASET_NAME)
    result["amplitude_sanity"] = amp_stats

    if purge_cache and cache.parent.is_dir():
        _force_rmtree(cache.parent)
        result["cache_purged"] = True

    result["storage"] = dict(
        physical_root=str(output_root),
        free_gb_before=round(c_before, 3),
        free_gb_after=round(disk_free_gb(output_root), 3),
    )
    dump(ROOT / "docs" / "ds003478-conversion-result.json", result)
    return result


def prepare_adult_adhd_attention(
    cache_root: Path = Path("C:/Data/EEGSources"),
    output_root: Path = Path("C:/Data/EEG"),
    purge_cache: bool = True,
) -> dict:
    cache_root = Path(cache_root)
    output_root = Path(output_root)
    output_root.mkdir(parents=True, exist_ok=True)
    sub_cache = f"{ADHD_DATASET_NAME}/zenodo_{ADHD_ZENODO_ID}"
    cache = cache_root / sub_cache

    c_before = disk_free_gb(output_root)
    print(f"[{ADHD_DATASET_NAME}] Staging ATTLAPSE Zenodo {ADHD_ZENODO_ID} (free={c_before:.2f} GB)...", flush=True)
    stage_attlapse(cache)

    cache_ev = [
        fn for fn in (
            "sourcedata/dataset_description.json",
            "sourcedata/README",
            "phenotype/demographic.tsv",
            "phenotype/demographic.json",
            "phenotype/ASRS.tsv",
            "phenotype/ASRS.json",
            "original-source-lock.json",
        )
        if (cache / fn).is_file()
    ]
    split_desc = (
        "Deterministic 75/25 class-stratified whole-participant split in sorted BIDS ID order "
        "(first 21 of 28 healthy controls sub-T07..sub-T54 + first 21 of 28 medication-naive "
        "ADHD patients sub-P01..sub-P46 = 42 TRAIN participants; remaining 7 controls "
        "sub-T55..sub-T63 + 7 ADHD patients sub-P48..sub-P61 = 14 TEST participants; "
        "zero shared participants)."
    )
    state: dict = {}
    spec = dict(
        name=ADHD_DATASET_NAME,
        source=ADHD_SOURCE,
        cache=sub_cache,
        hz=ADHD_HZ,
        points=ADHD_POINTS,
        classes=len(ADHD_LABELS),
        train_subjects=42,
        licence=ADHD_LICENCE,
        licence_url=ADHD_LICENCE_URL,
        moabb_revision=None,
        doi=ADHD_RECORD_DOI,
        paper=sanitise_text(ADHD_PAPER),
        labels=ADHD_LABELS,
        splitter=lambda people, chunks, st=state: st["train_subjects"],
        evidence_files=["attlapse2026-source-lock.json"],
        cache_evidence_files=cache_ev,
        conversion_files=["prepare_clinical_final_pair.py", "prepare_cognitive_group_a.py"],
        intermediate_directory="classification-intermediate-full",
        note=sanitise_text(ADHD_NOTE),
        _state=state,
        metadata_updates=dict(
            domain="Med",
            original_source_url=f"https://zenodo.org/records/{ADHD_ZENODO_ID}",
            concept_doi=ADHD_CONCEPT_DOI,
            paper_reference=sanitise_text(ADHD_PAPER),
            eeg_reference="CMS/DRL (BioSemi ActiveTwo nape)",
            split_definition=split_desc,
            excluded_participants=[],
        ),
    )
    core.SPECS[ADHD_SOURCE_KEY] = spec
    core.READERS[ADHD_SOURCE_KEY] = attlapse_records

    result = core.prepare(ADHD_SOURCE_KEY, cache_root, output_root)
    folder = Path(result["path"])
    m = json.loads((folder / f"{ADHD_DATASET_NAME}_metadata.json").read_text(encoding="utf-8"))

    for sensor in m["sensors"]:
        idx = sensor["pre_flat_removal_array_index"]
        sensor["native_channel_index"] = idx
        sensor["identity_evidence"] = (
            "First 64 BioSemi ActiveTwo extended 10-20 scalp EEG channels Fp1..O2 from "
            "BIDS *_channels.tsv and BrainVision .vhdr (0.1 uV resolution; auxiliary "
            "earlobe, EOG, EMG, and Status channels excluded), verified identical across all 56 recordings"
        )

    dropped_trials = spec.get("_dropped_trials", {})
    result = finish(
        result,
        m,
        spec["evidence_files"],
        spec["conversion_files"],
        dict(
            label_mapping=ADHD_LABELS,
            split_definition=split_desc,
            excluded_participants=[],
            dropped_trials=dropped_trials,
        ),
    )
    write_participant_id_sidecars(folder, ADHD_DATASET_NAME)
    _refresh_manifest_hashes(folder, ADHD_DATASET_NAME)
    verify_final(result)
    amp_stats = _assert_amplitude_sanity(folder, ADHD_DATASET_NAME)
    result["amplitude_sanity"] = amp_stats

    if purge_cache and cache.parent.is_dir():
        _force_rmtree(cache.parent)
        result["cache_purged"] = True

    result["storage"] = dict(
        physical_root=str(output_root),
        free_gb_before=round(c_before, 3),
        free_gb_after=round(disk_free_gb(output_root), 3),
    )
    dump(ROOT / "docs" / "attlapse2026-conversion-result.json", result)
    return result


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--datasets",
        nargs="+",
        choices=("depression", "adhd"),
        default=["depression", "adhd"],
    )
    parser.add_argument("--cache-root", type=Path, default=Path("C:/Data/EEGSources"))
    parser.add_argument("--output", type=Path, default=Path("C:/Data/EEG"))
    parser.add_argument("--keep-cache", action="store_true")
    args = parser.parse_args()

    runners = {
        "depression": (DEP_DATASET_NAME, prepare_depression_rest),
        "adhd": (ADHD_DATASET_NAME, prepare_adult_adhd_attention),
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
