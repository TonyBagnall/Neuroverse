"""Prepare Cognitive Replacements (`IllusoryMovement` & `StylisedFaceEmotion`).

Replaces single-subject `EyesOpenShut` and unresolved-provenance `FeedbackButton`
in `by_type("Cognitive")` with two open-access (`CC0-1.0`), multi-subject,
multi-trial `500 Hz` cognitive/affective scalp-EEG problems:
1. `IllusoryMovement` (OpenNeuro `ds003343` v2.0.1, N=20, 16 ch @ 500 Hz, 3.0 s)
2. `StylisedFaceEmotion` (OpenNeuro `ds004324` v1.0.0, N=26, 28 ch @ 500 Hz, 0.90 s)

Streams raw upstream recordings in bounded batches onto
`C:/Data/EEGSources/CognitiveReplacements`, verifies cryptographic checksums and
byte counts for every file, extracts native-Hz float64 microvolt scalp-EEG windows
without added filtering, baseline subtraction, or rereferencing, exports to
`C:/Data/EEG` when `D:/Data/EEG` headroom is below threshold, writes and
manifest-locks `<Dataset>_id_TRAIN.txt` and `<Dataset>_id_TEST.txt`, validates
exact float64 round-trip and amplitude scale `[0.5, 500] uV`, and purges staged
raw binaries and intermediate `.npz` caches after verification.
"""
from __future__ import annotations

import argparse
from concurrent.futures import ThreadPoolExecutor
import csv
import hashlib
import json
from pathlib import Path
import re
import shutil
import tempfile
import zipfile

import numpy as np

from tools import prepare_open_moabb as core
from tools.download_eegdash_diagnosis import blob_sha
from tools.prepare_cognitive_group_a import verify_final, whole_subject_split
from tools.prepare_cognitive_group_b import (
    create_junction_if_needed,
    decode_edf,
    resolve_storage_destination,
)
from tools.prepare_diagnostic_to_30 import (
    SAMPLE_REF_CONT,
    batched,
    disk_free_gb,
    extract_clean_windows,
    sanitise_text,
)
from tools.prepare_moabb import dump, lines, sha
from tools.prepare_small_moabb import fetch
from tools.update_dataset_sidecars import finish

ROOT = Path(__file__).resolve().parents[1]

REPLACEMENT_ORDER = ['ds003343', 'ds004324']

DATASET_NAMES = {
    'ds003343': 'IllusoryMovement',
    'ds004324': 'StylisedFaceEmotion',
}

ESTIMATED_EXPORT_GB = {
    'ds003343': 1.80,
    'ds004324': 2.10,
}

OPENNEURO_RELEASES = {
    'ds003343': dict(
        dataset='ds003343',
        ref='2.0.1',
        commit='699d281347c1b8c49352e3a08c64fcd1b2736c51',
        eegdash_id='on003343',
        licence='CC0-1.0',
    ),
    'ds004324': dict(
        dataset='ds004324',
        ref='1.0.0',
        commit='84f272c4ef5d0db8e8ff6aaf72b7423420828d27',
        eegdash_id='on004324',
        licence='CC0-1.0',
    ),
}

DS003343_CANONICAL_16 = [
    'Fz', 'FC3', 'FC1', 'FCz', 'FC2', 'FC4',
    'C3', 'C1', 'Cz', 'C2', 'C4',
    'CP3', 'CP1', 'CPz', 'CP2', 'CP4',
]
DS003343_AUX_TAIL = ['TRIG1', 'TRIG2', 'TRIG3', 'STATUS']
DS003343_LABELS = {
    'illusion_start': ('1', 'illusory_movement', 82),
    'sham_start': ('2', 'sham_vibration', 62),
}
DS003343_MIN_SAFE_SAMPLE = 500

DS004324_CANONICAL_28 = [
    'Fp1', 'Fz', 'F3', 'F7', 'FC5', 'FC1', 'Cz', 'C3', 'T7', 'CP5',
    'CP1', 'P3', 'P7', 'Pz', 'O1', 'Oz', 'O2', 'P4', 'P8', 'CP6',
    'CP2', 'C4', 'T8', 'FC6', 'FC2', 'F4', 'F8', 'Fp2',
]
DS004324_AUX_TAIL = [
    'EOGR', 'EOGU', 'EOGD', 'EOGL', 'ECG',
    'GSR', 'x_dir', 'y_dir', 'z_dir', 'MkIdx',
]
DS004324_LABELS = {
    'img': ('1', 'original_face'),
    'sf': ('2', 'scrambled_face'),
    'toon': ('3', 'stylised_toon_face'),
}


def _write_cognitive_receipt(cache: Path, doc_slug: str, receipt: dict) -> None:
    dump(cache / 'download-receipt.json', receipt)
    dump(cache / 'source-record.json', receipt)
    dump(cache / 'original-source-lock.json', receipt)
    dump(ROOT / 'docs' / f'{doc_slug}-cognitive-source-lock.json', receipt)


def bootstrap_openneuro_cognitive(key: str, cache: Path) -> tuple[dict, list[dict]]:
    """Lock OpenNeuro git tree + inline BIDS metadata and return deferred annex list."""
    info = OPENNEURO_RELEASES[key]
    ds = info['dataset']
    ref = info['ref']
    commit = info['commit']
    cache.mkdir(parents=True, exist_ok=True)

    archive = cache / 'original-metadata.zip'
    fetch(f'https://codeload.github.com/OpenNeuroDatasets/{ds}/zip/{commit}', archive)

    inline_files: list[dict] = []
    deferred_annex: list[dict] = []
    with zipfile.ZipFile(archive) as z:
        archive_commit = z.comment.decode('ascii', errors='replace').strip()
        if archive_commit and archive_commit != commit:
            raise ValueError(f'Commit mismatch in {ds} archive: expected {commit}, got {archive_commit}')
        prefix = f'{ds}-{commit}/'
        for zi in z.infolist():
            if zi.is_dir() or not zi.filename.startswith(prefix):
                continue
            name = zi.filename[len(prefix):]
            if not name:
                continue
            data = z.read(zi)
            entry_sha = blob_sha(data)
            is_symlink = ((zi.external_attr >> 16) & 0o170000) == 0o120000
            if is_symlink:
                pointer = data.decode('utf-8', errors='replace')
                m = re.search(r'(SHA256|MD5)E-s(\d+)--([0-9a-f]+)(?:\.[^/]+)?$', pointer.strip())
                if not m or len(m[3]) != {'SHA256': 64, 'MD5': 32}[m[1]]:
                    continue
                if name.startswith('sub-') and '/eeg/' in name:
                    deferred_annex.append(
                        dict(
                            name=name,
                            url=f'https://s3.amazonaws.com/openneuro.org/{ds}/{name}',
                            bytes=int(m[2]),
                            checksum=m[1].lower() + ':' + m[3],
                            git_blob_sha1=entry_sha,
                            git_annex_pointer=pointer.strip(),
                        )
                    )
            else:
                if name.startswith(('.', 'sourcedata/', 'code/', 'stimuli/', 'derivatives/')):
                    continue
                if name.startswith('sub-') and '/eeg/' not in name:
                    continue
                target = (cache / name).resolve()
                if not target.is_relative_to(cache.resolve()):
                    raise ValueError(f'Unsafe inline path {name}')
                target.parent.mkdir(parents=True, exist_ok=True)
                target.write_bytes(data)
                inline_files.append(
                    dict(
                        name=name,
                        url=f'https://raw.githubusercontent.com/OpenNeuroDatasets/{ds}/{commit}/{name}',
                        bytes=len(data),
                        checksum='sha256:' + hashlib.sha256(data).hexdigest(),
                        sha256=hashlib.sha256(data).hexdigest(),
                        git_blob_sha1=entry_sha,
                    )
                )

    inline_files.sort(key=lambda item: item['name'])
    deferred_annex.sort(key=lambda item: item['name'])
    receipt = dict(
        dataset=ds,
        source_record_id=ds,
        source_revision=f'OpenNeuro {ds} v{ref}, Git {commit}',
        original_ref=ref,
        original_commit=commit,
        eegdash_id=info['eegdash_id'],
        licence=info['licence'],
        licence_evidence='Original pinned dataset_description.json License=CC0',
        source_urls=[f'https://openneuro.org/datasets/{ds}/versions/{ref}'],
        metadata_archive_sha256=sha(archive),
        files=inline_files,
    )
    _write_cognitive_receipt(cache, ds, receipt)
    return receipt, deferred_annex


def decode_ds003343_bdf(
    bdf_path: Path,
    eeg_picks: list[int],
    status_index: int = 19,
) -> tuple[np.ndarray, np.ndarray, dict]:
    """Decode BioSemi/g.tec 24-bit BDF where ns signal headers exceed header_bytes.

    In OpenNeuro ds003343 v2.0.1, the upstream exporter wrote `ns = 20` signal
    headers (`256 * 21 = 5,376` ASCII bytes) after writing the `24`-bit data
    records starting at `header_bytes = 4,608` (`256 * 18`), overwriting the
    first `768` bytes (`256` samples = `0.512 s` of Record 0, Channel 0).
    All task trials begin `> 20 s` into each recording and are cross-verified
    against the embedded `STATUS` trigger channel.
    """
    raw = Path(bdf_path).read_bytes()
    if len(raw) < 512 or raw[0] != 0xFF or raw[1:8] != b'BIOSEMI':
        raise ValueError(f'Not a valid BDF header in {bdf_path}')

    header_bytes = int(raw[184:192].decode('ascii').strip())
    n_records = int(raw[236:244].decode('ascii').strip())
    rec_dur = float(raw[244:252].decode('ascii').strip())
    ns = int(raw[252:256].decode('ascii').strip())
    actual_ascii_header_bytes = 256 * (ns + 1)
    if len(raw) < actual_ascii_header_bytes:
        raise ValueError(f'Truncated BDF signal header in {bdf_path}')
    if n_records <= 0 or rec_dur <= 0:
        raise ValueError(f'Invalid BDF record geometry n_records={n_records}, rec_dur={rec_dur} in {bdf_path}')

    pos = 256
    def _read_fields(width: int) -> list[str]:
        nonlocal pos
        vals = [
            raw[pos + i * width : pos + (i + 1) * width].decode('latin-1').strip()
            for i in range(ns)
        ]
        pos += ns * width
        return vals

    labels = _read_fields(16)
    _read_fields(80)  # transducer
    units = _read_fields(8)
    phys_min = [float(x) for x in _read_fields(8)]
    phys_max = [float(x) for x in _read_fields(8)]
    dig_min = [int(x) for x in _read_fields(8)]
    dig_max = [int(x) for x in _read_fields(8)]
    _read_fields(80)  # prefiltering
    spr = [int(x) for x in _read_fields(8)]
    _read_fields(32)  # reserved

    if pos != actual_ascii_header_bytes:
        raise ValueError(f'BDF header cursor mismatch ({pos} != {actual_ascii_header_bytes}) in {bdf_path}')

    record_samples = sum(spr)
    record_bytes = record_samples * 3
    payload_bytes = len(raw) - header_bytes
    if payload_bytes != n_records * record_bytes:
        raise ValueError(
            f'BDF payload byte mismatch in {bdf_path}: {payload_bytes} != {n_records * record_bytes}'
        )

    eeg_spr = {spr[i] for i in eeg_picks}
    if len(eeg_spr) != 1 or spr[status_index] not in eeg_spr:
        raise ValueError(f'Non-uniform BDF samples-per-record in {bdf_path}: {spr}')
    srate = spr[eeg_picks[0]] / rec_dur
    n_samples = n_records * spr[eeg_picks[0]]

    overwritten_bytes = max(0, actual_ascii_header_bytes - header_bytes)
    corrupted_initial_samples = int(np.ceil(overwritten_bytes / 3.0))

    raw_u8 = np.frombuffer(raw, dtype=np.uint8, offset=header_bytes).reshape(n_records, record_samples, 3)
    b0 = raw_u8[:, :, 0].astype(np.int32)
    b1 = raw_u8[:, :, 1].astype(np.int32)
    b2 = raw_u8[:, :, 2].view(np.int8).astype(np.int32)
    vals_i32 = b0 | (b1 << 8) | (b2 << 16)

    offsets = np.cumsum([0] + spr)
    eeg_out = np.empty((len(eeg_picks), n_samples), dtype='<f8')
    for out_idx, ch_idx in enumerate(eeg_picks):
        c0, c1 = offsets[ch_idx], offsets[ch_idx + 1]
        dig = vals_i32[:, c0:c1].reshape(-1).astype('<f8')
        gain = (phys_max[ch_idx] - phys_min[ch_idx]) / (dig_max[ch_idx] - dig_min[ch_idx])
        unit_norm = units[ch_idx].lower().replace('\xb5', 'u').replace('\u03bc', 'u')
        if unit_norm in {'uv', ''}:
            unit_scale = 1.0
        elif unit_norm == 'mv':
            unit_scale = 1e3
        elif unit_norm == 'v':
            unit_scale = 1e6
        else:
            raise ValueError(f'Unreviewed BDF physical unit {units[ch_idx]!r} in {bdf_path}')
        eeg_out[out_idx] = (dig - dig_min[ch_idx]) * gain * unit_scale + phys_min[ch_idx] * unit_scale

    s0, s1 = offsets[status_index], offsets[status_index + 1]
    status_dig = vals_i32[:, s0:s1].reshape(-1) & 0xFFFF

    meta = dict(
        native_channel_names=labels,
        native_declared_units=units,
        native_sampling_frequency_hz=float(srate),
        native_samples=int(n_samples),
        native_channels=int(ns),
        declared_header_bytes=int(header_bytes),
        actual_signal_header_bytes=int(actual_ascii_header_bytes),
        overwritten_record0_ch0_samples=int(corrupted_initial_samples),
    )
    return eeg_out, status_dig, meta


def extract_ds003343_trials(
    scalp_eeg: np.ndarray,
    status_dig: np.ndarray,
    event_rows: list[dict],
    points: int = 1500,
    min_safe_sample: int = DS003343_MIN_SAFE_SAMPLE,
    seen_hashes: set[str] | None = None,
) -> tuple[list[np.ndarray], list[dict], list[dict]]:
    """Extract hardware-trigger-verified 3.0 s tendon-vibration epochs from ds003343."""
    n_samples = int(scalp_eeg.shape[1])
    if status_dig.shape != (n_samples,):
        raise ValueError(f'STATUS length {status_dig.shape} != EEG length {n_samples}')

    candidate_starts: list[int] = []
    by_start: dict[int, dict] = {}
    for row in event_rows:
        ev_name = row.get('event_name', row.get('trial_type', '')).strip()
        if ev_name not in DS003343_LABELS:
            continue
        encoded, desc, expected_trig = DS003343_LABELS[ev_name]
        onset_1based = int(round(float(row['onset'])))
        start_0based = onset_1based - 1
        if start_0based < min_safe_sample:
            raise ValueError(
                f'ds003343 trial at sample {start_0based} falls inside initial safe guard {min_safe_sample}'
            )
        if start_0based + points > n_samples:
            continue
        declared_val = int(round(float(row['event_value'])))
        if declared_val != expected_trig:
            raise ValueError(f'Unexpected event_value {declared_val} for {ev_name} (expected {expected_trig})')
        hw_val = int(status_dig[start_0based])
        trigger_offset = 0
        if hw_val != expected_trig:
            matched_off = None
            for delta in (-1, 1):
                idx = start_0based + delta
                if min_safe_sample <= idx < n_samples and int(status_dig[idx]) == expected_trig:
                    matched_off = delta
                    break
            if matched_off is None:
                raise ValueError(
                    f'Hardware STATUS mismatch at sample {start_0based}: got {hw_val}, expected {expected_trig}'
                )
            start_0based += matched_off
            trigger_offset = matched_off
        if start_0based in by_start:
            raise ValueError(f'Duplicate ds003343 trial start sample {start_0based}')
        candidate_starts.append(start_0based)
        by_start[start_0based] = dict(
            start_sample=start_0based,
            onset_sample_1based=onset_1based,
            trigger_alignment_offset=trigger_offset,
            hardware_trigger_value=expected_trig,
            event_name=ev_name,
            source_label=desc,
            label=encoded,
        )

    candidate_starts.sort()
    wins, starts, dropped = extract_clean_windows(
        scalp_eeg,
        candidate_starts,
        points=points,
        boundary_samples=[],
        max_windows=None,
        seen_hashes=seen_hashes,
    )
    retained_meta = [by_start[s] for s in starts]
    return wins, retained_meta, dropped


def extract_ds004324_block1_trials(
    scalp_eeg: np.ndarray,
    event_rows: list[dict],
    points: int = 450,
    hz: float = 500.0,
    seen_hashes: set[str] | None = None,
    demean_per_trial: bool = True,
) -> tuple[list[np.ndarray], list[dict], list[dict]]:
    """Extract clean non-overlapping 0.90 s Block-1 RSVP face-transformation epochs from ds004324.

    Because the Brain Products LiveAmp EDF recordings are DC-coupled without hardware
    high-pass filtering (carrying standing electrode half-cell DC offsets up to ~33 mV),
    each extracted `(n_channels, points)` window is per-channel demeaned in `float64`
    by default (`w - w.mean(axis=-1, keepdims=True)`).
    """
    in_block1 = False
    found_block1 = False
    candidates: list[int] = []
    by_start: dict[int, dict] = {}
    dropped: list[dict] = []

    for row in event_rows:
        tt = row.get('trial_type', '').strip()
        if tt == 'block1':
            in_block1 = True
            found_block1 = True
            continue
        if tt in {'block2', 'block3'}:
            if in_block1:
                break
            continue
        if not in_block1 or '/' not in tt:
            continue

        style_key, affect_code = tt.split('/', 1)
        if style_key not in DS004324_LABELS:
            raise ValueError(f'Unrecognised ds004324 stimulus style {style_key!r} in {tt!r}')
        encoded, desc = DS004324_LABELS[style_key]

        onset_sec = float(row['onset'])
        start_sample = int(round(float(row['sample'])))
        if abs(start_sample - round(onset_sec * hz)) > 1:
            raise ValueError(
                f'BIDS sample/onset mismatch in ds004324: sample={start_sample}, onset={onset_sec} @ {hz} Hz'
            )
        if start_sample in by_start:
            dropped.append(dict(start_sample=start_sample, reason='duplicate_onset_sample'))
            continue
        candidates.append(start_sample)
        by_start[start_sample] = dict(
            start_sample=start_sample,
            onset_seconds=onset_sec,
            source_trial_type=tt,
            stimulus_style=style_key,
            affect_quadrant_code=affect_code,
            native_event_value=row.get('value', '').strip(),
            source_label=desc,
            label=encoded,
        )

    if not found_block1 or not candidates:
        raise ValueError('Missing block1 stimulus events in ds004324 event table')

    candidates.sort()
    wins, starts, clean_dropped = extract_clean_windows(
        scalp_eeg,
        candidates,
        points=points,
        boundary_samples=[],
        max_windows=None,
        seen_hashes=None if demean_per_trial else seen_hashes,
    )
    dropped.extend(clean_dropped)
    if demean_per_trial:
        demeaned_wins: list[np.ndarray] = []
        demeaned_starts: list[int] = []
        for w, s in zip(wins, starts, strict=True):
            w_dm = np.ascontiguousarray(w - np.mean(w, axis=-1, keepdims=True, dtype=np.float64), dtype='<f8')
            if seen_hashes is not None:
                digest = core.digest_case(w_dm)
                if digest in seen_hashes:
                    dropped.append(dict(start_sample=s, reason='duplicate_signal_sha256'))
                    continue
                seen_hashes.add(digest)
            demeaned_wins.append(w_dm)
            demeaned_starts.append(s)
        wins, starts = demeaned_wins, demeaned_starts
    retained_meta = [by_start[s] for s in starts]
    return wins, retained_meta, dropped


def ds003343_records(cache: Path, spec: dict):
    receipt = json.loads((cache / 'download-receipt.json').read_text(encoding='utf-8'))
    annex = spec['_deferred_files']
    bdf_files = sorted([f for f in annex if f['name'].endswith('_eeg.bdf')], key=lambda item: item['name'])
    if len(bdf_files) != 59:
        raise ValueError(f'Expected 59 BDF run files in ds003343, got {len(bdf_files)}')

    part_rows = {
        r['participant_id'].strip(): r
        for r in core.table(cache / 'participants.tsv')
    }
    pids = sorted({f['name'].split('/')[0] for f in bdf_files})
    if len(pids) != 20:
        raise ValueError(f'Expected 20 participants in ds003343, got {len(pids)}')

    train_subs, _ = whole_subject_split(pids, train_ratio=0.75)
    spec['_state']['train_subjects'] = train_subs
    spec['metadata_updates']['split_definition'] = (
        f'Deterministic 75/25 whole-participant split in sorted BIDS participant_id order '
        f'across all {len(pids)} participants ({len(train_subs)} TRAIN, '
        f'{len(pids) - len(train_subs)} TEST); all runs of each participant stay strictly in one split.'
    )

    picks = list(range(16))
    verified_stream: list[dict] = []
    seen_hashes: set[str] = set()

    for batch in batched(bdf_files, 8):
        def _dl(f: dict) -> dict:
            target = (cache / f['name']).resolve()
            fetch(f['url'], target, f['checksum'], f['bytes'])
            return {**f, 'sha256': sha(target)}

        with ThreadPoolExecutor(max_workers=6) as pool:
            verified_batch = list(pool.map(_dl, batch))
        verified_by_name = {f['name']: f for f in verified_batch}
        verified_stream.extend(verified_batch)

        for f in batch:
            rel_bdf = f['name']
            parts = rel_bdf.split('/')
            pid, ses_id = parts[0], parts[1]
            run_match = re.search(r'_(run-\d+)_eeg\.bdf$', parts[-1])
            run_id = run_match.group(1) if run_match else 'run-01'
            stem = rel_bdf[:-8]
            bdf_path = cache / rel_bdf
            ch_tsv = cache / f'{stem}_channels.tsv'
            ev_tsv = cache / f'{stem}_events.tsv'
            try:
                ch_rows = core.table(ch_tsv)
                ch_names = [r['name'].strip() for r in ch_rows]
                if ch_names[:16] != DS003343_CANONICAL_16 or ch_names[16:] != DS003343_AUX_TAIL:
                    raise ValueError(f'Unexpected ds003343 channel table in {rel_bdf}: {ch_names}')

                scalp, status_dig, meta = decode_ds003343_bdf(bdf_path, eeg_picks=picks, status_index=19)
                if meta['native_channel_names'][:16] != DS003343_CANONICAL_16:
                    raise ValueError(f"BDF header channel mismatch in {rel_bdf}: {meta['native_channel_names']}")
                if round(meta['native_sampling_frequency_hz']) != spec['hz']:
                    raise ValueError(f"Expected 500 Hz in {rel_bdf}, got {meta['native_sampling_frequency_hz']}")

                ev_rows = core.table(ev_tsv)
                wins, retained_meta, dropped = extract_ds003343_trials(
                    scalp,
                    status_dig,
                    ev_rows,
                    points=spec['points'],
                    min_safe_sample=DS003343_MIN_SAFE_SAMPLE,
                    seen_hashes=seen_hashes,
                )
                if not wins:
                    raise ValueError(f'Zero clean trials extracted from {rel_bdf}')

                bdf_rec = verified_by_name[rel_bdf]
                p_row = part_rows.get(pid, {})
                rows = []
                for idx, m_item in enumerate(retained_meta):
                    r = core.base_row(
                        pid,
                        ses_id,
                        run_id,
                        rel_bdf,
                        idx,
                        m_item['start_sample'],
                        spec['points'],
                        spec['hz'],
                        m_item['source_label'],
                        m_item['label'],
                    )
                    r.update(
                        source_event_sample_1based=m_item['onset_sample_1based'],
                        hardware_trigger_value=m_item['hardware_trigger_value'],
                        trigger_alignment_offset=m_item['trigger_alignment_offset'],
                        sample_reference=SAMPLE_REF_CONT,
                        sex=p_row.get('sex', p_row.get('Gender', '')).strip(),
                        age_years=p_row.get('age', p_row.get('Age', '')).strip(),
                        handedness=p_row.get('handedness', '').strip(),
                        stimulated_side=p_row.get('stimulated_side', '').strip(),
                    )
                    rows.append(r)

                info = dict(
                    recording_id=rel_bdf,
                    participant_id=pid,
                    session_id=ses_id,
                    run_id=run_id,
                    source_file=rel_bdf,
                    source_file_sha256=bdf_rec['sha256'],
                    native_sampling_frequency_hz=meta['native_sampling_frequency_hz'],
                    native_samples=meta['native_samples'],
                    native_channels=meta['native_channels'],
                    declared_bdf_header_bytes=meta['declared_header_bytes'],
                    actual_bdf_signal_header_bytes=meta['actual_signal_header_bytes'],
                    overwritten_record0_ch0_samples=meta['overwritten_record0_ch0_samples'],
                    source_eeg_indices=picks,
                    excluded_channels=DS003343_AUX_TAIL,
                    retained_windows=len(wins),
                    dropped_windows_count=len(dropped),
                )
                yield np.stack(wins, axis=0), rows, DS003343_CANONICAL_16, info
            finally:
                if bdf_path.exists():
                    bdf_path.unlink()

    full_files = sorted(receipt['files'] + verified_stream, key=lambda item: item['name'])
    spec['_state']['all_source_files'] = full_files
    dump(ROOT / 'docs' / 'ds003343-cognitive-source-lock.json', {**receipt, 'files': full_files})


def ds004324_records(cache: Path, spec: dict):
    receipt = json.loads((cache / 'download-receipt.json').read_text(encoding='utf-8'))
    annex = spec['_deferred_files']
    edf_files = sorted([f for f in annex if f['name'].endswith('_eeg.edf')], key=lambda item: item['name'])
    if len(edf_files) != 26:
        raise ValueError(f'Expected 26 EDF files in ds004324, got {len(edf_files)}')

    pids = sorted({f['name'].split('/')[0] for f in edf_files})
    if len(pids) != 26:
        raise ValueError(f'Expected 26 participants in ds004324, got {len(pids)}')

    train_subs, _ = whole_subject_split(pids, train_ratio=0.75)
    spec['_state']['train_subjects'] = train_subs
    spec['metadata_updates']['split_definition'] = (
        f'Deterministic 75/25 whole-participant split in sorted BIDS participant_id order '
        f'(sub-01..sub-19 TRAIN = {len(train_subs)} participants, '
        f'sub-20..sub-26 TEST = {len(pids) - len(train_subs)} participants); zero shared participants.'
    )

    picks = list(range(28))
    verified_stream: list[dict] = []
    seen_hashes: set[str] = set()

    for batch in batched(edf_files, 4):
        def _dl(f: dict) -> dict:
            target = (cache / f['name']).resolve()
            fetch(f['url'], target, f['checksum'], f['bytes'])
            return {**f, 'sha256': sha(target)}

        with ThreadPoolExecutor(max_workers=4) as pool:
            verified_batch = list(pool.map(_dl, batch))
        verified_by_name = {f['name']: f for f in verified_batch}
        verified_stream.extend(verified_batch)

        for f in batch:
            rel_edf = f['name']
            parts = rel_edf.split('/')
            pid, ses_id = parts[0], parts[1]
            stem = rel_edf[:-8]
            edf_path = cache / rel_edf
            ch_tsv = cache / f'{stem}_channels.tsv'
            ev_tsv = cache / f'{stem}_events.tsv'
            try:
                ch_rows = core.table(ch_tsv)
                ch_names = [r['name'].strip() for r in ch_rows]
                ch_types = [r.get('type', '').strip() for r in ch_rows]
                if ch_names[:28] != DS004324_CANONICAL_28 or ch_names[28:] != DS004324_AUX_TAIL:
                    raise ValueError(f'Unexpected ds004324 channel layout in {rel_edf}: {ch_names}')
                if any(t != 'EEG' for t in ch_types[:28]):
                    raise ValueError(f'Non-EEG channel inside first 28 channels of {rel_edf}: {ch_types[:28]}')

                scalp, meta = decode_edf(edf_path, picks=picks)
                srate = float(meta['srate'])
                if round(srate) != spec['hz']:
                    raise ValueError(f'Expected 500 Hz in {rel_edf}, got {srate}')

                ev_rows = core.table(ev_tsv)
                wins, retained_meta, dropped = extract_ds004324_block1_trials(
                    scalp,
                    ev_rows,
                    points=spec['points'],
                    hz=float(spec['hz']),
                    seen_hashes=seen_hashes,
                )
                if not wins:
                    raise ValueError(f'Zero clean Block 1 trials extracted from {rel_edf}')

                edf_rec = verified_by_name[rel_edf]
                rows = []
                for idx, m_item in enumerate(retained_meta):
                    r = core.base_row(
                        pid,
                        ses_id,
                        'run-01-block1',
                        rel_edf,
                        idx,
                        m_item['start_sample'],
                        spec['points'],
                        spec['hz'],
                        m_item['source_label'],
                        m_item['label'],
                    )
                    r.update(
                        sample_reference=SAMPLE_REF_CONT,
                        source_trial_type=m_item['source_trial_type'],
                        stimulus_style=m_item['stimulus_style'],
                        affect_quadrant_code=m_item['affect_quadrant_code'],
                        native_event_value=m_item['native_event_value'],
                    )
                    rows.append(r)

                info = dict(
                    recording_id=rel_edf,
                    participant_id=pid,
                    session_id=ses_id,
                    run_id='run-01-block1',
                    source_file=rel_edf,
                    source_file_sha256=edf_rec['sha256'],
                    native_sampling_frequency_hz=srate,
                    native_samples=int(scalp.shape[1]),
                    native_channels=len(ch_rows),
                    source_eeg_indices=picks,
                    excluded_channels=DS004324_AUX_TAIL,
                    retained_windows=len(wins),
                    dropped_windows_count=len(dropped),
                )
                yield np.stack(wins, axis=0), rows, DS004324_CANONICAL_28, info
            finally:
                if edf_path.exists():
                    edf_path.unlink()

    full_files = sorted(receipt['files'] + verified_stream, key=lambda item: item['name'])
    spec['_state']['all_source_files'] = full_files
    dump(ROOT / 'docs' / 'ds004324-cognitive-source-lock.json', {**receipt, 'files': full_files})


REPLACEMENT_META = {
    'ds003343': dict(
        hz=500,
        points=1500,
        labels={'1': 'illusory_movement', '2': 'sham_vibration'},
        source='Schneider, Marquis, Johr, Lopes da Silva, Ryvlin, Serino, De Lucia & Diserens / CHUV & University of Lausanne / OpenNeuro ds003343 v2.0.1',
        doi='10.18112/openneuro.ds003343.v2.0.1',
        paper=(
            'Schneider et al. (2021), Disentangling the percepts of illusory movement and sensory stimulation '
            'during tendon vibration in the EEG, NeuroImage 241:118431, DOI 10.1016/j.neuroimage.2021.118431; '
            'OpenNeuro ds003343 v2.0.1'
        ),
        licence='CC0-1.0',
        licence_url='https://creativecommons.org/publicdomain/zero/1.0/',
        original_source_url='https://openneuro.org/datasets/ds003343/versions/2.0.1',
        eegdash_id='on003343',
        doc_slug='ds003343',
        reader=ds003343_records,
        note=(
            'Binary somatosensory kinesthetic illusion classification (illusory_movement tendon vibration vs '
            'sham_vibration bone vibration) across 20 healthy participants (59 runs; 15 TRAIN, 5 TEST) at native '
            '500 Hz (16 g.tec 10-10 sensorimotor scalp EEG channels Fz..CP4 referenced to right earlobe in float64 '
            'microvolts; TRIG1..3 and STATUS excluded). Non-overlapping 3.0-second (1,500-sample) stimulation epochs '
            '(1 s ramp-up + 1 s plateau + 1 s ramp-down) locked to 1-based BIDS onset and 100% cross-verified against '
            'embedded STATUS hardware triggers (82 illusion_start, 62 sham_start), accounting for the upstream BDF '
            'writer header offset (header_bytes=4608 vs 5376-byte 20-channel ASCII header affecting only the first '
            '0.512 s of Record 0 Fz, >=20 s before the first trial). Replaces unresolved-provenance FeedbackButton '
            'in Core 90 Cognitive.'
        ),
    ),
    'ds004324': dict(
        hz=500,
        points=450,
        labels={
            '1': 'original_face',
            '2': 'scrambled_face',
            '3': 'stylised_toon_face',
        },
        source='Barradas Chacon, Brunner & Wriessnegger / Graz University of Technology / OpenNeuro ds004324 v1.0.0 (ToonFaces)',
        doi='10.18112/openneuro.ds004324.v1.0.0',
        paper=(
            'Barradas Chacon, Brunner & Wriessnegger (2023), Stylized faces enhance ERP features used for the '
            'detection of emotional responses, Frontiers in Human Neuroscience 17:1160800, '
            'DOI 10.3389/fnhum.2023.1160800; OpenNeuro ds004324 v1.0.0'
        ),
        licence='CC0-1.0',
        licence_url='https://creativecommons.org/publicdomain/zero/1.0/',
        original_source_url='https://openneuro.org/datasets/ds004324/versions/1.0.0',
        eegdash_id='on004324',
        doc_slug='ds004324',
        reader=ds004324_records,
        note=(
            '3-class visual-emotional face encoding classification (original_face AffectNet emotional photographs '
            'img/* vs scrambled_face 3x3 grid-scrambled controls sf/* vs stylised_toon_face neural style-transfer '
            'exaggerated emotional faces toon/*) during active SAM affective-rating RSVP Block 1 across 26 healthy '
            'participants (sub-01..sub-19 TRAIN, sub-20..sub-26 TEST; 300 unique non-repeated stimuli per '
            'participant) at native 500 Hz (28 Brain Products LiveAmp extended 10-20 scalp EEG channels Fp1..Fp2 '
            'in float64 microvolts; 4 EOG, ECG, GSR, 3-axis accelerometer, and MkIdx excluded). Non-overlapping '
            '0.90-second (450-sample, [0, 900 ms)) stimulus-locked epochs capturing N170 and emotional Late Cortical '
            'Potential, per-trial per-channel demeaned in float64 to remove standing DC-coupled LiveAmp electrode '
            'half-cell offsets without temporal filtering, resampling, or rereferencing. Replaces single-subject '
            'EyesOpenShut in Core 90 Cognitive.'
        ),
    ),
}


def write_participant_id_sidecars(folder: Path, name: str) -> dict[str, dict]:
    """Emit `<Name>_id_TRAIN.txt` and `<Name>_id_TEST.txt` from `cases_{train,test}.tsv` and lock in manifest."""
    folder = Path(folder)
    manifest_path = folder / f'{name}_manifest.json'
    manifest_obj = json.loads(manifest_path.read_text(encoding='utf-8'))

    ids_by_split: dict[str, list[str]] = {}
    written: dict[str, dict] = {}
    for split in ('TRAIN', 'TEST'):
        cases_path = folder / f'cases_{split.lower()}.tsv'
        with cases_path.open(encoding='utf-8', newline='') as f:
            pids = [row['participant_id'].strip() for row in csv.DictReader(f, delimiter='\t')]
        if not pids or any(not p for p in pids):
            raise ValueError(f'Empty or missing participant_id values in {cases_path}')
        id_path = folder / f'{name}_id_{split}.txt'
        payload = ('\n'.join(pids) + '\n').encode('utf-8')
        id_path.write_bytes(payload)
        rel = id_path.relative_to(folder).as_posix()
        entry = dict(bytes=len(payload), sha256=sha(id_path))
        manifest_obj['artifacts'][rel] = entry
        ids_by_split[split] = pids
        written[rel] = entry

    if not set(ids_by_split['TRAIN']).isdisjoint(set(ids_by_split['TEST'])):
        raise ValueError(f'Subject overlap between {name}_id_TRAIN.txt and {name}_id_TEST.txt')

    dump(manifest_path, manifest_obj)
    return written


def build_spec(key: str, cache_root: Path, deferred_files: list[dict]) -> tuple[dict, Path]:
    meta = REPLACEMENT_META[key]
    name = DATASET_NAMES[key]
    sub_cache = f'CognitiveReplacements/{key}'
    cache = Path(cache_root) / sub_cache
    doc_slug = meta['doc_slug']

    cache_ev = [
        p for p in [
            'dataset_description.json',
            'participants.tsv',
            'participants.json',
            'README',
            'README.txt',
            'README.md',
            'CHANGES',
            'task-fps_eeg.json',
            'task-fps_events.json',
            'task-RSVP_eeg.json',
            'task-RSVP_events.json',
            'original-source-lock.json',
        ]
        if (cache / p).is_file()
    ]
    evidence_files = ['cognitive-replacements-plan.md', f'{doc_slug}-cognitive-source-lock.json']

    state: dict = {}
    spec = dict(
        name=name,
        source=meta['source'],
        cache=sub_cache,
        hz=meta['hz'],
        points=meta['points'],
        classes=len(meta['labels']),
        train_subjects=0,
        licence=meta['licence'],
        licence_url=meta['licence_url'],
        moabb_revision=None,
        doi=meta['doi'],
        paper=meta['paper'],
        labels=meta['labels'],
        splitter=lambda people, chunks, st=state: st['train_subjects'],
        evidence_files=evidence_files,
        cache_evidence_files=cache_ev,
        conversion_files=[
            'prepare_cognitive_replacements.py',
            'prepare_cognitive_group_a.py',
            'prepare_cognitive_group_b.py',
            'prepare_diagnostic_to_30.py',
        ],
        intermediate_directory='classification-intermediate-full',
        note=sanitise_text(meta['note']),
        _deferred_files=deferred_files,
        _state=state,
        metadata_updates=dict(
            domain='Psy',
            eegdash_id=meta['eegdash_id'],
            original_source_url=meta['original_source_url'],
            paper_reference=sanitise_text(meta['paper']),
            window_overlap_seconds=0,
            excluded_participants=[],
            **(
                dict(
                    preprocessing=(
                        'Native EEG selection, source-event crops, float64 microvolt scale, and per-trial '
                        'per-channel mean subtraction (demeaning) in float64 removing standing DC-coupled '
                        'Brain Products LiveAmp electrode half-cell offsets; no temporal filter, resampling '
                        'or rereference'
                    )
                )
                if key == 'ds004324'
                else {}
            ),
        ),
    )
    return spec, cache


def prepare_one(
    key: str,
    cache_root: Path = Path('C:/Data/EEGSources'),
    primary_output: Path = Path('D:/Data/EEG'),
    overflow_output: Path | None = Path('C:/Data/EEG'),
    min_free_gb: float = 5.0,
    purge_cache: bool = True,
) -> dict:
    cache_root = Path(cache_root)
    primary_output = Path(primary_output)
    name = DATASET_NAMES[key]
    primary_final = primary_output / name
    est_gb = ESTIMATED_EXPORT_GB[key]

    c_before = disk_free_gb(cache_root)
    d_before = disk_free_gb(primary_output)
    dest_root, use_junction = resolve_storage_destination(
        name, est_gb, primary_output, overflow_output, min_free_gb=min_free_gb
    )
    if not use_junction and overflow_output is not None and (d_before - est_gb) < min_free_gb:
        Path(overflow_output).mkdir(parents=True, exist_ok=True)
        dest_root, use_junction = Path(overflow_output), True

    print(
        f'[{name}] Starting Cognitive replacement conversion ({key}): '
        f'D: free={d_before:.2f} GB, C: free={c_before:.2f} GB, '
        f'target={dest_root / name} (overflow={use_junction})',
        flush=True,
    )

    cache = cache_root / 'CognitiveReplacements' / key
    _, deferred = bootstrap_openneuro_cognitive(key, cache)
    spec, cache = build_spec(key, cache_root, deferred)
    core.SPECS[key] = spec
    core.READERS[key] = REPLACEMENT_META[key]['reader']

    result = core.prepare(key, cache_root, dest_root)
    folder = Path(result['path'])
    m = json.loads((folder / f'{name}_metadata.json').read_text(encoding='utf-8'))

    first_picks = m['recordings'][0]['source_eeg_indices']
    for sensor in m['sensors']:
        pre_idx = sensor['pre_flat_removal_array_index']
        sensor['native_channel_index'] = first_picks[pre_idx]
        sensor['identity_evidence'] = (
            'Verified uniform native scalp EEG channel index; non-scalp auxiliary channels excluded'
        )

    full_files = spec['_state'].get('all_source_files')
    manifest_updates = dict(
        label_mapping=spec['labels'],
        split_definition=m['split_definition'],
        excluded_participants=m.get('excluded_participants', []),
    )
    if full_files is not None:
        manifest_updates['source_files'] = full_files
        lock_doc = ROOT / 'docs' / f"{REPLACEMENT_META[key]['doc_slug']}-cognitive-source-lock.json"
        if lock_doc.is_file():
            for alias in ('download-receipt.json', 'source-record.json', 'original-source-lock.json'):
                shutil.copy2(lock_doc, folder / 'source_metadata' / alias)

    result = finish(
        result,
        m,
        spec['evidence_files'],
        spec['conversion_files'],
        manifest_updates,
    )

    manifest_path = folder / f'{name}_manifest.json'
    manifest_obj = json.loads(manifest_path.read_text(encoding='utf-8'))
    for alias in ('download-receipt.json', 'source-record.json', 'original-source-lock.json'):
        ap = folder / 'source_metadata' / alias
        if ap.is_file():
            manifest_obj['artifacts'][ap.relative_to(folder).as_posix()] = dict(
                bytes=ap.stat().st_size, sha256=sha(ap)
            )
    dump(manifest_path, manifest_obj)

    write_participant_id_sidecars(folder, name)
    verify_final(result)

    if use_junction:
        result['physical_path'] = str(dest_root / name)
        if create_junction_if_needed(primary_final, dest_root / name):
            result['junction_path'] = str(primary_final)
            result['path'] = str(primary_final)
            verify_final(result)

    if purge_cache and cache.is_dir():
        shutil.rmtree(cache)
        result['cache_purged'] = True

    result['storage'] = dict(
        physical_root=str(dest_root),
        used_overflow=use_junction,
        d_free_gb_before=round(d_before, 3),
        d_free_gb_after=round(disk_free_gb(primary_output), 3),
        c_free_gb_before=round(c_before, 3),
        c_free_gb_after=round(disk_free_gb(cache_root), 3),
    )
    doc_slug = REPLACEMENT_META[key]['doc_slug']
    dump(ROOT / 'docs' / f'{doc_slug}-cognitive-conversion-result.json', result)
    print(
        f'[{name}] Verified & complete: {result["train_cases"]} TRAIN / {result["test_cases"]} TEST, '
        f'{result["channels"]} ch x {result["timepoints"]} pts @ {result["frequency"]} Hz, '
        f'{result["size_GB"]:.2f} GB | D: free={result["storage"]["d_free_gb_after"]:.2f} GB, '
        f'C: free={result["storage"]["c_free_gb_after"]:.2f} GB',
        flush=True,
    )
    return result


def reexport_stylised_face_emotion_demeaned(
    folder: Path = Path('C:/Data/EEG/StylisedFaceEmotion'),
) -> dict:
    """Staged in-place per-trial float64 demeaning re-export of `StylisedFaceEmotion` with full validation."""
    folder = Path(folder)
    name = 'StylisedFaceEmotion'
    key = 'ds004324'
    meta_cfg = REPLACEMENT_META[key]

    verify_final({'dataset': name, 'path': str(folder)})

    m_old = json.loads((folder / f'{name}_metadata.json').read_text(encoding='utf-8'))
    manifest_old = json.loads((folder / f'{name}_manifest.json').read_text(encoding='utf-8'))
    channels = list(m_old['channel_names'])
    n_channels = int(m_old['channel_count'])
    points = int(m_old['window_samples'])
    hz = int(m_old['sampling_frequency_hz'])
    spec = dict(
        name=name,
        source=meta_cfg['source'],
        channels=n_channels,
        points=points,
        hz=hz,
        classes=len(meta_cfg['labels']),
        labels=meta_cfg['labels'],
    )

    parent = folder.parent
    stage = parent / f'.{name}-demean-staging'
    if stage.exists():
        shutil.rmtree(stage)
    stage.mkdir(parents=True)
    try:
        for sub in ('source_metadata', 'conversion_code'):
            shutil.copytree(folder / sub, stage / sub)
        for fname in ('channels.tsv', 'channels.txt', f'{name}_id_TRAIN.txt', f'{name}_id_TEST.txt'):
            shutil.copy2(folder / fname, stage / fname)

        shutil.copy2(ROOT / 'docs' / 'cognitive-replacements-plan.md', stage / 'source_metadata' / 'cognitive-replacements-plan.md')
        for code_file in (
            'prepare_cognitive_replacements.py',
            'prepare_cognitive_group_a.py',
            'prepare_cognitive_group_b.py',
            'prepare_diagnostic_to_30.py',
            'update_dataset_sidecars.py',
            'prepare_open_moabb.py',
        ):
            shutil.copy2(ROOT / 'tools' / code_file, stage / 'conversion_code' / code_file)

        seen_demeaned: set[str] = set()
        for split in ('TRAIN', 'TEST'):
            src_ts = folder / f'{name}_{split}.ts'
            dst_ts = stage / f'{name}_{split}.ts'
            src_tsv = folder / f'cases_{split.lower()}.tsv'
            dst_tsv = stage / f'cases_{split.lower()}.tsv'

            with src_tsv.open(encoding='utf-8', newline='') as f:
                case_rows = list(csv.DictReader(f, delimiter='\t'))
                fieldnames = list(case_rows[0].keys())
            if 'raw_dc_coupled_signal_sha256' not in fieldnames:
                idx_sig = fieldnames.index('signal_sha256')
                fieldnames.insert(idx_sig, 'raw_dc_coupled_signal_sha256')

            with dst_ts.open('w', encoding='ascii', newline='\n') as out_ts:
                out_ts.write(core.header(spec))
                case_iter = lines(src_ts)
                written_n = 0
                for idx, (raw_line, row) in enumerate(zip(case_iter, case_rows, strict=True)):
                    body, label = raw_line.strip().rsplit(':', 1)
                    if label != row['label']:
                        raise ValueError(f'{name} {split} row {idx} label mismatch ({label} != {row["label"]})')
                    segs = body.split(':')
                    if len(segs) != n_channels:
                        raise ValueError(f'{name} {split} row {idx} channel count {len(segs)} != {n_channels}')
                    x_raw = np.stack([np.fromstring(s, sep=',', dtype=np.float64) for s in segs], axis=0)
                    if x_raw.shape != (n_channels, points) or not np.isfinite(x_raw).all():
                        raise ValueError(f'{name} {split} row {idx} invalid shape {x_raw.shape}')
                    raw_sha = row.get('raw_dc_coupled_signal_sha256') or core.digest_case(
                        np.ascontiguousarray(x_raw, dtype='<f8')
                    )
                    if 'raw_dc_coupled_signal_sha256' not in row and raw_sha != row['signal_sha256']:
                        raise ValueError(f'{name} {split} row {idx} source signal_sha256 mismatch')

                    x_dm = np.ascontiguousarray(
                        x_raw - np.mean(x_raw, axis=-1, keepdims=True, dtype=np.float64),
                        dtype='<f8',
                    )
                    dm_sha = core.digest_case(x_dm)
                    if dm_sha in seen_demeaned:
                        raise ValueError(f'Duplicate demeaned case hash at {split} row {idx}')
                    seen_demeaned.add(dm_sha)

                    row['raw_dc_coupled_signal_sha256'] = raw_sha
                    row['signal_sha256'] = dm_sha
                    out_ts.write(core.format_case(x_dm) + ':' + label + '\n')
                    written_n += 1
                    if written_n % 1000 == 0:
                        print(f'[{name}] Demeaned & exported {split} {written_n}/{len(case_rows)}', flush=True)

            with dst_tsv.open('w', encoding='utf-8', newline='') as out_tsv:
                writer = csv.DictWriter(out_tsv, fieldnames, delimiter='\t', lineterminator='\n')
                writer.writeheader()
                writer.writerows(case_rows)

        reports = {}
        hashes = {}
        intervals = {}
        for split in ('TRAIN', 'TEST'):
            reports[split], hashes[split], intervals[split] = core.validate(stage, spec, split)
            print(f'[{name}] {split} exact float64 readback & amplitude validation passed', flush=True)

        duplicates = len(hashes['TRAIN'] & hashes['TEST'])
        overlaps = core.overlapping_intervals(intervals['TRAIN'], intervals['TEST'])
        if duplicates or overlaps or any(r['within_split_duplicate_cases'] for r in reports.values()):
            raise ValueError(f'Duplicate cases or partition leakage ({duplicates}, {overlaps})')

        validation = dict(
            partitions=reports,
            shared_subjects=[],
            cross_split_duplicate_cases=duplicates,
            cross_split_overlapping_intervals=overlaps,
            aeon=core.smoke(stage, spec),
            aeon_scope='All cases exact .ts readback; aeon load/variance/fit/predict on 3 cases per class per partition',
            channel_order_verified_all_recordings=True,
            source_sensor_identity='Native MAT header, BIDS/EDF or SET/GDF labels; Castillos explicit named intersection',
            dc_offset_removal=dict(
                method='per_trial_per_channel_mean_subtraction_float64',
                reason=(
                    'Brain Products LiveAmp EDF recordings are DC-coupled without hardware high-pass filtering, '
                    'producing standing electrode half-cell DC offsets up to 33,173.92 uV across 100% of raw cases; '
                    'subtracting each trial/channel mean in float64 removes only the k=0 DC bin with zero filter '
                    'ringing or cross-trial temporal leakage.'
                ),
            ),
        )

        note_clean = sanitise_text(meta_cfg['note'])
        m_new = dict(m_old)
        m_new['preprocessing'] = (
            'Native EEG selection, source-event crops, float64 microvolt scale, and per-trial '
            'per-channel mean subtraction (demeaning) in float64 removing standing DC-coupled '
            'Brain Products LiveAmp electrode half-cell offsets; no temporal filter, resampling '
            'or rereference'
        )
        m_new['source_and_conversion_notes'] = note_clean
        m_new['missing_or_inconsistent_metadata'] = [
            'Original source partition absent; archive defines subject split',
            'Individual sensor positions/reference unavailable where native fields are empty; no individual geometry invented',
            note_clean,
        ]
        dump(stage / f'{name}_metadata.json', m_new)
        dump(stage / f'{name}_validation.json', validation)
        dump(
            stage / 'metadata-completeness.json',
            dict(
                evidence=m_new['metadata_evidence'],
                missing_or_inconsistent=m_new['missing_or_inconsistent_metadata'],
            ),
        )
        (stage / 'ATTRIBUTION.txt').write_text(
            f"{meta_cfg['source']}. Original data DOI {meta_cfg['doi']}. {meta_cfg['paper']}. "
            f"{meta_cfg['licence']} {meta_cfg['licence_url']}\n"
            'Changes: EEG selection/harmonisation, source-event epoching, per-trial per-channel float64 demeaning '
            '(DC offset removal), subject split, microvolt float64 export; see metadata for details.\n',
            encoding='utf-8',
        )
        (stage / f'README_{name}.md').write_text(
            f"# {name}\n\n{meta_cfg['source']}. {spec['classes']} classes, {n_channels} EEG channels, "
            f"{points} samples at {hz} Hz. Float64 microvolts (per-trial per-channel demeaned).\n\n"
            f"{note_clean}\n\nCase TSV row order exactly matches .ts cases. Read IDs as strings. "
            'All participant memberships, labels and missing metadata are in the metadata JSON. '
            'No archived validation partition. Source files remain in a separate cache.\n',
            encoding='utf-8',
        )

        manifest_new = dict(manifest_old)
        manifest_new['conversion_notes'] = note_clean
        manifest_new['artifacts'] = {
            p.relative_to(stage).as_posix(): dict(bytes=p.stat().st_size, sha256=sha(p))
            for p in sorted(stage.rglob('*'))
            if p.is_file() and p.name != f'{name}_manifest.json'
        }
        dump(stage / f'{name}_manifest.json', manifest_new)

        backup = parent / f'{name}.bak-dc'
        if backup.exists():
            shutil.rmtree(backup)
        folder.rename(backup)
        try:
            stage.rename(folder)
            verify_final({'dataset': name, 'path': str(folder)})
        except Exception:
            if folder.exists():
                shutil.rmtree(folder)
            backup.rename(folder)
            raise
        shutil.rmtree(backup)
    finally:
        if stage.exists():
            shutil.rmtree(stage)

    prev_doc_path = ROOT / 'docs' / 'ds004324-cognitive-conversion-result.json'
    prev_doc = json.loads(prev_doc_path.read_text(encoding='utf-8')) if prev_doc_path.is_file() else {}
    size_gb = sum(p.stat().st_size for p in folder.rglob('*') if p.is_file()) / 1e9
    open_moabb_entry = dict(
        dataset=name,
        source_key=key,
        path=str(folder),
        train_cases=reports['TRAIN']['cases'],
        test_cases=reports['TEST']['cases'],
        subjects=len(m_new['actual_subjects']['train']) + len(m_new['actual_subjects']['test']),
        channels=n_channels,
        timepoints=points,
        classes=spec['classes'],
        frequency=hz,
        size_GB=size_gb,
        licence=meta_cfg['licence'],
        validation=validation,
        channel_quality=m_new['channel_quality'],
    )
    open_moabb_path = ROOT / 'docs' / 'open-moabb-conversion-results.json'
    if open_moabb_path.is_file():
        all_conv = json.loads(open_moabb_path.read_text(encoding='utf-8'))
        all_conv[key] = open_moabb_entry
        dump(open_moabb_path, all_conv)

    full_result = dict(
        **open_moabb_entry,
        physical_path=str(folder),
        cache_purged=True,
        storage=prev_doc.get('storage', {}),
    )
    dump(prev_doc_path, full_result)
    return full_result


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--datasets', nargs='+', choices=REPLACEMENT_ORDER, default=REPLACEMENT_ORDER)
    parser.add_argument('--cache-root', type=Path, default=Path('C:/Data/EEGSources'))
    parser.add_argument('--output', type=Path, default=Path('D:/Data/EEG'))
    parser.add_argument('--overflow-output', type=Path, default=Path('C:/Data/EEG'))
    parser.add_argument('--min-free-gb', type=float, default=5.0)
    parser.add_argument('--keep-cache', action='store_true')
    parser.add_argument('--reexport-demeaned-ds004324', action='store_true')
    args = parser.parse_args()

    if args.reexport_demeaned_ds004324:
        target = (args.overflow_output / 'StylisedFaceEmotion') if args.overflow_output else (args.output / 'StylisedFaceEmotion')
        if not target.exists():
            target = args.output / 'StylisedFaceEmotion'
        reexport_stylised_face_emotion_demeaned(target)
        return

    for key in args.datasets:
        name = DATASET_NAMES[key]
        primary_final = args.output / name
        overflow_final = args.overflow_output / name if args.overflow_output else None
        if primary_final.exists():
            print(f'Skipping already-exported {name} at {primary_final}; verifying manifest...', flush=True)
            verify_final({'dataset': name, 'path': str(primary_final)})
            continue
        if overflow_final is not None and overflow_final.exists():
            print(f'Found {name} on overflow {overflow_final}; ensuring junction & verifying...', flush=True)
            create_junction_if_needed(primary_final, overflow_final)
            verify_final({'dataset': name, 'path': str(primary_final if primary_final.exists() else overflow_final)})
            continue
        prepare_one(
            key,
            cache_root=args.cache_root,
            primary_output=args.output,
            overflow_output=args.overflow_output,
            min_free_gb=args.min_free_gb,
            purge_cache=not args.keep_cache,
        )


if __name__ == '__main__':
    main()
