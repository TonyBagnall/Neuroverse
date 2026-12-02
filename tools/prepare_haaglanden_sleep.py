"""Prepare `HaaglandenSleepStages` (PhysioNet `hmc-sleep-staging` v1.1).

Replaces oversized `ClinicalSleepStages` (`ISRUC-Sleep`, 73,692 cases, 30.5 GB)
in `by_type("Clinical")` with an open-access (`CC-BY-4.0`), 151-patient clinical
sleep-staging benchmark (`4` scalp EEG derivations @ `256 Hz`, central `10.0 s`
= `2,560`-sample windows, `20` deterministically stratified epochs per patient
-> `2,260 TRAIN / 760 TEST = 3,020` cases).

Streams recordings in bounded batches from PhysioNet v1.1, verifies every file
against official `SHA256SUMS.txt`, exports to `C:/Data/EEG/HaaglandenSleepStages`
when `D:/Data/EEG` headroom is below threshold, writes and manifest-locks
`HaaglandenSleepStages_id_{TRAIN,TEST}.txt`, runs `verify_final`, and purges
staged raw EDFs and intermediate `.npz` caches.
"""
from __future__ import annotations

import argparse
from collections import defaultdict
from concurrent.futures import ThreadPoolExecutor
import json
from pathlib import Path
import shutil

import numpy as np

from tools import prepare_open_moabb as core
from tools.prepare_cognitive_group_a import verify_final, whole_subject_split
from tools.prepare_cognitive_group_b import (
    create_junction_if_needed,
    decode_edf,
    resolve_storage_destination,
)
from tools.prepare_cognitive_replacements import write_participant_id_sidecars
from tools.prepare_diagnostic_to_30 import (
    SAMPLE_REF_CONT,
    batched,
    disk_free_gb,
    extract_clean_windows,
    sanitise_text,
)
from tools.prepare_moabb import dump, sha
from tools.prepare_small_moabb import fetch
from tools.update_dataset_sidecars import finish

ROOT = Path(__file__).resolve().parents[1]

DATASET_NAME = 'HaaglandenSleepStages'
SOURCE_KEY = 'hmc_sleep_v1_1'
ESTIMATED_EXPORT_GB = 0.50

HMC_VERSION = '1.1'
HMC_BASE_URL = f'https://physionet.org/files/hmc-sleep-staging/{HMC_VERSION}'
HMC_DOI = '10.13026/t79q-fr32'
HMC_LICENCE = 'CC-BY-4.0'
HMC_LICENCE_URL = 'https://creativecommons.org/licenses/by/4.0/'
HMC_PAPER = (
    'Alvarez-Estevez & Rijsman (2021), Inter-database validation of a deep learning '
    'approach for automatic sleep scoring, PLOS ONE 16(8):e0256111, '
    'DOI 10.1371/journal.pone.0256111; PhysioNet hmc-sleep-staging v1.1'
)
HMC_SOURCE = (
    'Alvarez-Estevez & Rijsman / Haaglanden Medisch Centrum (The Hague) / '
    'PhysioNet hmc-sleep-staging v1.1'
)

HMC_NATIVE_EEG_LABELS = ['EEG F4-M1', 'EEG C4-M1', 'EEG O2-M1', 'EEG C3-M2']
HMC_EXPORT_CHANNELS = ['F4-M1', 'C4-M1', 'O2-M1', 'C3-M2']
HMC_EXCLUDED_AUX = ['EMG chin', 'EOG E1-M2', 'EOG E2-M2', 'ECG']

HMC_STAGE_MAP = {
    'Sleep stage W': ('1', 'Wake'),
    'Sleep stage N1': ('2', 'N1'),
    'Sleep stage N2': ('3', 'N2'),
    'Sleep stage N3': ('4', 'N3'),
    'Sleep stage R': ('5', 'REM'),
}
HMC_LABELS = {code: desc for code, desc in HMC_STAGE_MAP.values()}

HMC_HZ = 256
HMC_EPOCH_SECONDS = 30.0
HMC_SUBWINDOW_OFFSET_SECONDS = 10.0
HMC_POINTS = 2560  # Central 10.0 s ([+10 s, +20 s)) @ 256 Hz
HMC_EPOCHS_PER_PATIENT = 20

HMC_NOTE = (
    '5-class clinical AASM sleep staging (Wake, N1, N2, N3, REM) across 151 adult sleep-disorder '
    'patients referred for overnight polysomnography at Haaglanden Medisch Centrum (SN001..SN154; '
    '113 TRAIN, 38 TEST deterministic 75/25 whole-patient split). Retains all 4 mastoid-referenced '
    'scalp EEG derivations (F4-M1, C4-M1, O2-M1, C3-M2; EMG chin, EOG E1-M2, EOG E2-M2, and ECG '
    'excluded) at native 256 Hz in calibrated float64 microvolts without added filtering, demeaning, '
    'resampling, or rereferencing. Extracts the central 10.0-second (2,560-sample, [onset+10 s, '
    'onset+20 s)) window strictly inside each expert-scored 30-second AASM epoch, selecting 20 '
    'non-overlapping epochs per patient via deterministic largest-remainder proportional stage '
    'allocation and evenly spaced mid-quantile sampling across the night (preserving natural sleep '
    'stage priors in both splits). Open-access CC-BY-4.0 replacement for ClinicalSleepStages in '
    'Core 90 Clinical.'
)


def parse_sha256sums(text: str) -> dict[str, str]:
    """Parse PhysioNet `SHA256SUMS.txt` into `{relative_path: sha256_hex}`."""
    out: dict[str, str] = {}
    for raw_line in text.splitlines():
        line = raw_line.strip()
        if not line:
            continue
        parts = line.split(None, 1)
        if len(parts) != 2 or len(parts[0]) != 64:
            raise ValueError(f'Malformed SHA256SUMS line: {raw_line!r}')
        digest, rel = parts[0].lower(), parts[1].strip()
        out[rel] = digest
    return out


def bootstrap_hmc_metadata(cache: Path) -> tuple[dict, list[dict]]:
    """Fetch and SHA-256-verify top-level PhysioNet HMC v1.1 metadata and build deferred recording list."""
    cache.mkdir(parents=True, exist_ok=True)
    sums_path = cache / 'SHA256SUMS.txt'
    fetch(f'{HMC_BASE_URL}/SHA256SUMS.txt', sums_path)
    sums = parse_sha256sums(sums_path.read_text(encoding='utf-8'))

    inline_names = ['LICENSE.txt', 'RECORDS', 'HMCdatabase_quickcheck.xml']
    inline_files: list[dict] = [
        dict(
            name='SHA256SUMS.txt',
            url=f'{HMC_BASE_URL}/SHA256SUMS.txt',
            bytes=sums_path.stat().st_size,
            checksum='sha256:' + sha(sums_path),
            sha256=sha(sums_path),
        )
    ]
    for fn in inline_names:
        if fn not in sums:
            raise ValueError(f'Missing {fn} in HMC SHA256SUMS.txt')
        target = cache / fn
        fetch(f'{HMC_BASE_URL}/{fn}', target, checksum=f'sha256:{sums[fn]}')
        inline_files.append(
            dict(
                name=fn,
                url=f'{HMC_BASE_URL}/{fn}',
                bytes=target.stat().st_size,
                checksum=f'sha256:{sums[fn]}',
                sha256=sums[fn],
            )
        )

    lic_first = (cache / 'LICENSE.txt').read_text(encoding='utf-8', errors='replace').splitlines()[0].strip()
    if 'Creative Commons Attribution 4.0' not in lic_first:
        raise ValueError(f'Unexpected HMC LICENSE.txt header: {lic_first!r}')

    deferred_pairs: list[dict] = []
    edf_rels = sorted(
        rel for rel in sums
        if rel.startswith('recordings/SN') and rel.endswith('.edf') and not rel.endswith('_sleepscoring.edf')
    )
    if len(edf_rels) != 151:
        raise ValueError(f'Expected 151 patient EDFs in HMC v1.1, got {len(edf_rels)}')

    for edf_rel in edf_rels:
        stem = Path(edf_rel).stem
        txt_rel = f'recordings/{stem}_sleepscoring.txt'
        if txt_rel not in sums:
            raise ValueError(f'Missing companion scoring file {txt_rel} in SHA256SUMS.txt')
        deferred_pairs.append(
            dict(
                participant_id=stem,
                edf_name=edf_rel,
                edf_url=f'{HMC_BASE_URL}/{edf_rel}',
                edf_sha256=sums[edf_rel],
                txt_name=txt_rel,
                txt_url=f'{HMC_BASE_URL}/{txt_rel}',
                txt_sha256=sums[txt_rel],
            )
        )

    inline_files.sort(key=lambda item: item['name'])
    receipt = dict(
        dataset=DATASET_NAME,
        source_record_id=f'hmc-sleep-staging/{HMC_VERSION}',
        source_revision=f'PhysioNet hmc-sleep-staging v{HMC_VERSION} (DOI {HMC_DOI})',
        licence=HMC_LICENCE,
        licence_evidence=f'Upstream LICENSE.txt ({lic_first})',
        source_urls=[f'https://physionet.org/content/hmc-sleep-staging/{HMC_VERSION}/'],
        files=inline_files,
    )
    for alias in ('download-receipt.json', 'source-record.json', 'original-source-lock.json'):
        dump(cache / alias, receipt)
    dump(ROOT / 'docs' / 'hmc-sleep-source-lock.json', receipt)
    return receipt, deferred_pairs


def parse_hmc_sleepscoring_txt(text: str) -> list[dict]:
    """Parse `SN*_sleepscoring.txt` rows into structured AASM 30 s stage annotations."""
    lines = [ln.strip() for ln in text.splitlines() if ln.strip()]
    if not lines:
        raise ValueError('Empty sleepscoring.txt file')
    header_cols = [c.strip() for c in lines[0].split(',')]
    if header_cols[:5] != ['Date', 'Time', 'Recording onset', 'Duration', 'Annotation']:
        raise ValueError(f'Unexpected HMC sleepscoring header: {header_cols}')

    rows: list[dict] = []
    for raw_line in lines[1:]:
        parts = [c.strip() for c in raw_line.split(',')]
        if len(parts) < 5:
            continue
        ann = parts[4]
        if ann not in HMC_STAGE_MAP:
            continue
        onset_sec = float(parts[2])
        duration_sec = float(parts[3])
        if duration_sec != HMC_EPOCH_SECONDS:
            continue
        encoded, stage_name = HMC_STAGE_MAP[ann]
        rows.append(
            dict(
                onset_seconds=onset_sec,
                duration_seconds=duration_sec,
                raw_annotation=ann,
                source_label=stage_name,
                label=encoded,
            )
        )
    return rows


def allocate_proportional_stage_quotas(stage_counts: dict[str, int], target_total: int) -> dict[str, int]:
    """Deterministic largest-remainder quota allocation across non-empty stages, capped by availability."""
    available = {k: int(v) for k, v in sorted(stage_counts.items()) if int(v) > 0}
    total_avail = sum(available.values())
    if total_avail == 0 or target_total <= 0:
        return {}
    if total_avail <= target_total:
        return dict(available)

    exact = {k: (target_total * cnt) / total_avail for k, cnt in available.items()}
    quotas = {k: min(available[k], int(np.floor(exact[k]))) for k in available}

    # Ensure any stage with >= 5 clean epochs receives at least 1 representative when budget permits
    eligible_min1 = [k for k in sorted(available) if available[k] >= 5 and quotas[k] == 0]
    for k in eligible_min1:
        if sum(quotas.values()) < target_total:
            quotas[k] = 1

    while sum(quotas.values()) < target_total:
        candidates = [k for k in sorted(available) if quotas[k] < available[k]]
        if not candidates:
            break
        # Sort descending by fractional remainder, breaking ties by stage code ascending
        best_k = max(candidates, key=lambda k: (exact[k] - quotas[k], -int(k)))
        quotas[best_k] += 1

    while sum(quotas.values()) > target_total:
        reducible = [k for k in sorted(available) if quotas[k] > 1]
        if not reducible:
            reducible = [k for k in sorted(available) if quotas[k] > 0]
        worst_k = min(reducible, key=lambda k: (exact[k] - quotas[k], int(k)))
        quotas[worst_k] -= 1

    return {k: q for k, q in sorted(quotas.items()) if q > 0}


def select_evenly_spaced_indices(n_items: int, k_pick: int) -> list[int]:
    """Select `k_pick` strictly increasing mid-quantile indices from `range(n_items)`."""
    if k_pick <= 0 or n_items <= 0:
        return []
    if k_pick >= n_items:
        return list(range(n_items))
    # Mid-quantile positions (j + 0.5) * n_items / k_pick are strictly separated when n_items >= k_pick
    chosen: list[int] = []
    used: set[int] = set()
    for j in range(k_pick):
        ideal = int(np.floor((j + 0.5) * n_items / k_pick))
        idx = min(max(ideal, 0), n_items - 1)
        while idx in used and idx + 1 < n_items:
            idx += 1
        while idx in used and idx - 1 >= 0:
            idx -= 1
        used.add(idx)
        chosen.append(idx)
    chosen.sort()
    return chosen


def extract_hmc_patient_trials(
    scalp_eeg: np.ndarray,
    scoring_rows: list[dict],
    hz: int = HMC_HZ,
    points: int = HMC_POINTS,
    subwindow_offset_sec: float = HMC_SUBWINDOW_OFFSET_SECONDS,
    epochs_per_patient: int = HMC_EPOCHS_PER_PATIENT,
    seen_hashes: set[str] | None = None,
) -> tuple[list[np.ndarray], list[dict], list[dict]]:
    """Extract clean, non-overlapping central 10 s AASM epochs and select stratified night quantiles."""
    n_samples = int(scalp_eeg.shape[1])
    offset_samples = int(round(subwindow_offset_sec * hz))
    epoch_samples = int(round(HMC_EPOCH_SECONDS * hz))
    if offset_samples < 0 or offset_samples + points > epoch_samples:
        raise ValueError('Subwindow must lie strictly inside the 30 s AASM epoch')

    candidate_starts: list[int] = []
    by_start: dict[int, dict] = {}
    dropped: list[dict] = []

    for idx_ann, row in enumerate(scoring_rows):
        epoch_start = int(round(row['onset_seconds'] * hz))
        epoch_end = epoch_start + epoch_samples
        win_start = epoch_start + offset_samples
        if epoch_start < 0 or epoch_end > n_samples:
            dropped.append(dict(start_sample=win_start, reason='incomplete_30s_epoch_at_recording_edge'))
            continue
        if win_start in by_start:
            dropped.append(dict(start_sample=win_start, reason='duplicate_epoch_onset'))
            continue
        candidate_starts.append(win_start)
        by_start[win_start] = dict(
            start_sample=win_start,
            aasm_epoch_start_sample=epoch_start,
            aasm_epoch_onset_seconds=row['onset_seconds'],
            aasm_annotation_index=idx_ann,
            raw_annotation=row['raw_annotation'],
            source_label=row['source_label'],
            label=row['label'],
        )

    candidate_starts.sort()
    # Clean-window check without global hash mutation yet (only selected windows enter seen_hashes)
    clean_wins, clean_starts, clean_dropped = extract_clean_windows(
        scalp_eeg,
        candidate_starts,
        points=points,
        boundary_samples=[],
        max_windows=None,
        seen_hashes=None,
    )
    dropped.extend(clean_dropped)
    if not clean_wins:
        return [], [], dropped

    by_stage_indices: dict[str, list[int]] = defaultdict(list)
    for pos, s in enumerate(clean_starts):
        by_stage_indices[by_start[s]['label']].append(pos)

    quotas = allocate_proportional_stage_quotas(
        {stage: len(idxs) for stage, idxs in by_stage_indices.items()},
        target_total=epochs_per_patient,
    )

    selected_positions: list[int] = []
    for stage, quota in sorted(quotas.items()):
        stage_pos_list = by_stage_indices[stage]
        picked_local = select_evenly_spaced_indices(len(stage_pos_list), quota)
        selected_positions.extend(stage_pos_list[i] for i in picked_local)

    # Preserve chronological night order within each patient
    selected_positions.sort()

    final_wins: list[np.ndarray] = []
    final_meta: list[dict] = []
    for pos in selected_positions:
        w = np.ascontiguousarray(clean_wins[pos], dtype='<f8')
        s = clean_starts[pos]
        if seen_hashes is not None:
            digest = core.digest_case(w)
            if digest in seen_hashes:
                dropped.append(dict(start_sample=s, reason='duplicate_signal_sha256'))
                continue
            seen_hashes.add(digest)
        final_wins.append(w)
        final_meta.append(by_start[s])

    return final_wins, final_meta, dropped


def hmc_records(cache: Path, spec: dict):
    receipt = json.loads((cache / 'download-receipt.json').read_text(encoding='utf-8'))
    pairs = spec['_deferred_pairs']
    pids = sorted(p['participant_id'] for p in pairs)
    if len(pids) != 151:
        raise ValueError(f'Expected 151 HMC patients, got {len(pids)}')

    train_subs, _ = whole_subject_split(pids, train_ratio=0.75)
    spec['_state']['train_subjects'] = train_subs
    spec['metadata_updates']['split_definition'] = (
        f'Deterministic 75/25 whole-patient split in sorted PhysioNet patient ID order '
        f'(first {len(train_subs)} patients SN001..SN116 TRAIN, remaining '
        f'{len(pids) - len(train_subs)} patients SN117..SN154 TEST); zero shared patients.'
    )

    picks = [0, 1, 2, 3]
    verified_stream: list[dict] = []
    seen_hashes: set[str] = set()

    for batch in batched(pairs, 8):
        def _dl_pair(item: dict) -> list[dict]:
            edf_target = (cache / item['edf_name']).resolve()
            txt_target = (cache / item['txt_name']).resolve()
            fetch(item['edf_url'], edf_target, checksum=f"sha256:{item['edf_sha256']}")
            fetch(item['txt_url'], txt_target, checksum=f"sha256:{item['txt_sha256']}")
            return [
                dict(
                    name=item['edf_name'],
                    url=item['edf_url'],
                    bytes=edf_target.stat().st_size,
                    checksum=f"sha256:{item['edf_sha256']}",
                    sha256=item['edf_sha256'],
                ),
                dict(
                    name=item['txt_name'],
                    url=item['txt_url'],
                    bytes=txt_target.stat().st_size,
                    checksum=f"sha256:{item['txt_sha256']}",
                    sha256=item['txt_sha256'],
                ),
            ]

        with ThreadPoolExecutor(max_workers=6) as pool:
            batch_file_lists = list(pool.map(_dl_pair, batch))
        for flist in batch_file_lists:
            verified_stream.extend(flist)

        for item in batch:
            pid = item['participant_id']
            edf_rel = item['edf_name']
            txt_rel = item['txt_name']
            edf_path = cache / edf_rel
            txt_path = cache / txt_rel
            try:
                scalp, meta = decode_edf(edf_path, picks=picks)
                ch_names = [c.strip() for c in meta['ch_names']]
                phys_dims = [u.strip() for u in meta['phys_dims']]
                srate = float(meta['srate'])
                if ch_names[:4] != HMC_NATIVE_EEG_LABELS or ch_names[4:] != HMC_EXCLUDED_AUX:
                    raise ValueError(f'Unexpected HMC channel layout in {edf_rel}: {ch_names}')
                if any(u != 'uV' for u in phys_dims[:4]):
                    raise ValueError(f'Unexpected HMC EEG physical units in {edf_rel}: {phys_dims[:4]}')
                if round(srate) != HMC_HZ:
                    raise ValueError(f'Expected {HMC_HZ} Hz in {edf_rel}, got {srate}')

                scoring_rows = parse_hmc_sleepscoring_txt(
                    txt_path.read_text(encoding='utf-8', errors='replace')
                )
                wins, retained_meta, dropped = extract_hmc_patient_trials(
                    scalp,
                    scoring_rows,
                    hz=HMC_HZ,
                    points=HMC_POINTS,
                    subwindow_offset_sec=HMC_SUBWINDOW_OFFSET_SECONDS,
                    epochs_per_patient=HMC_EPOCHS_PER_PATIENT,
                    seen_hashes=seen_hashes,
                )
                if not wins:
                    raise ValueError(f'Zero clean sleep epochs extracted from {edf_rel}')

                rows = []
                for idx, m_item in enumerate(retained_meta):
                    r = core.base_row(
                        pid,
                        'night-01',
                        'psg',
                        edf_rel,
                        idx,
                        m_item['start_sample'],
                        HMC_POINTS,
                        HMC_HZ,
                        m_item['source_label'],
                        m_item['label'],
                    )
                    r.update(
                        sample_reference=SAMPLE_REF_CONT,
                        aasm_epoch_start_sample=m_item['aasm_epoch_start_sample'],
                        aasm_epoch_onset_seconds=m_item['aasm_epoch_onset_seconds'],
                        aasm_annotation_index=m_item['aasm_annotation_index'],
                        raw_annotation=m_item['raw_annotation'],
                        scoring_file=txt_rel,
                    )
                    rows.append(r)

                info = dict(
                    recording_id=edf_rel,
                    participant_id=pid,
                    session_id='night-01',
                    run_id='psg',
                    source_file=edf_rel,
                    source_file_sha256=item['edf_sha256'],
                    scoring_file=txt_rel,
                    scoring_file_sha256=item['txt_sha256'],
                    native_sampling_frequency_hz=srate,
                    native_samples=int(scalp.shape[1]),
                    native_channels=len(ch_names),
                    native_eeg_labels=HMC_NATIVE_EEG_LABELS,
                    source_eeg_indices=picks,
                    excluded_channels=HMC_EXCLUDED_AUX,
                    scored_30s_epochs=len(scoring_rows),
                    retained_windows=len(wins),
                    dropped_windows_count=len(dropped),
                )
                yield np.stack(wins, axis=0), rows, HMC_EXPORT_CHANNELS, info
            finally:
                if edf_path.exists():
                    edf_path.unlink()
                if txt_path.exists():
                    txt_path.unlink()

    full_files = sorted(receipt['files'] + verified_stream, key=lambda x: x['name'])
    spec['_state']['all_source_files'] = full_files
    dump(ROOT / 'docs' / 'hmc-sleep-source-lock.json', {**receipt, 'files': full_files})


def build_hmc_spec(cache_root: Path, deferred_pairs: list[dict]) -> tuple[dict, Path]:
    sub_cache = 'HaaglandenSleepStages/hmc_v1_1'
    cache = Path(cache_root) / sub_cache
    cache_ev = [
        fn for fn in ('LICENSE.txt', 'RECORDS', 'SHA256SUMS.txt', 'HMCdatabase_quickcheck.xml', 'original-source-lock.json')
        if (cache / fn).is_file()
    ]
    state: dict = {}
    spec = dict(
        name=DATASET_NAME,
        source=HMC_SOURCE,
        cache=sub_cache,
        hz=HMC_HZ,
        points=HMC_POINTS,
        classes=len(HMC_LABELS),
        train_subjects=0,
        licence=HMC_LICENCE,
        licence_url=HMC_LICENCE_URL,
        moabb_revision=None,
        doi=HMC_DOI,
        paper=HMC_PAPER,
        labels=HMC_LABELS,
        splitter=lambda people, chunks, st=state: st['train_subjects'],
        evidence_files=['haaglanden-sleep-plan.md', 'hmc-sleep-source-lock.json'],
        cache_evidence_files=cache_ev,
        conversion_files=[
            'prepare_haaglanden_sleep.py',
            'prepare_cognitive_replacements.py',
            'prepare_cognitive_group_a.py',
            'prepare_cognitive_group_b.py',
            'prepare_diagnostic_to_30.py',
        ],
        intermediate_directory='classification-intermediate-full',
        note=sanitise_text(HMC_NOTE),
        _deferred_pairs=deferred_pairs,
        _state=state,
        metadata_updates=dict(
            domain='Med',
            original_source_url=f'https://physionet.org/content/hmc-sleep-staging/{HMC_VERSION}/',
            paper_reference=sanitise_text(HMC_PAPER),
            window_overlap_seconds=0,
            aasm_parent_epoch_seconds=HMC_EPOCH_SECONDS,
            subwindow_offset_within_epoch_seconds=HMC_SUBWINDOW_OFFSET_SECONDS,
            epochs_per_participant_cap=HMC_EPOCHS_PER_PATIENT,
            excluded_participants=[],
        ),
    )
    return spec, cache


def prepare_haaglanden_sleep(
    cache_root: Path = Path('C:/Data/EEGSources'),
    primary_output: Path = Path('D:/Data/EEG'),
    overflow_output: Path | None = Path('C:/Data/EEG'),
    min_free_gb: float = 5.0,
    purge_cache: bool = True,
) -> dict:
    cache_root = Path(cache_root)
    primary_output = Path(primary_output)
    primary_final = primary_output / DATASET_NAME

    c_before = disk_free_gb(cache_root)
    d_before = disk_free_gb(primary_output)
    dest_root, use_junction = resolve_storage_destination(
        DATASET_NAME, ESTIMATED_EXPORT_GB, primary_output, overflow_output, min_free_gb=min_free_gb
    )
    if not use_junction and overflow_output is not None and (d_before - ESTIMATED_EXPORT_GB) < min_free_gb:
        Path(overflow_output).mkdir(parents=True, exist_ok=True)
        dest_root, use_junction = Path(overflow_output), True

    print(
        f'[{DATASET_NAME}] Starting HMC v1.1 conversion: '
        f'D: free={d_before:.2f} GB, C: free={c_before:.2f} GB, '
        f'target={dest_root / DATASET_NAME} (overflow={use_junction})',
        flush=True,
    )

    cache = cache_root / 'HaaglandenSleepStages' / 'hmc_v1_1'
    _, deferred = bootstrap_hmc_metadata(cache)
    spec, cache = build_hmc_spec(cache_root, deferred)
    core.SPECS[SOURCE_KEY] = spec
    core.READERS[SOURCE_KEY] = hmc_records

    result = core.prepare(SOURCE_KEY, cache_root, dest_root)
    folder = Path(result['path'])
    m = json.loads((folder / f'{DATASET_NAME}_metadata.json').read_text(encoding='utf-8'))

    first_picks = m['recordings'][0]['source_eeg_indices']
    for sensor in m['sensors']:
        pre_idx = sensor['pre_flat_removal_array_index']
        sensor['native_channel_index'] = first_picks[pre_idx]
        sensor['native_edf_label'] = HMC_NATIVE_EEG_LABELS[pre_idx]
        sensor['identity_evidence'] = (
            'Verified uniform native EDF scalp EEG derivation across all 151 recordings; '
            'EMG chin, EOG E1-M2, EOG E2-M2, and ECG excluded'
        )

    full_files = spec['_state'].get('all_source_files')
    manifest_updates = dict(
        label_mapping=spec['labels'],
        split_definition=m['split_definition'],
        excluded_participants=[],
    )
    if full_files is not None:
        manifest_updates['source_files'] = full_files
        lock_doc = ROOT / 'docs' / 'hmc-sleep-source-lock.json'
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

    manifest_path = folder / f'{DATASET_NAME}_manifest.json'
    manifest_obj = json.loads(manifest_path.read_text(encoding='utf-8'))
    for alias in ('download-receipt.json', 'source-record.json', 'original-source-lock.json'):
        ap = folder / 'source_metadata' / alias
        if ap.is_file():
            manifest_obj['artifacts'][ap.relative_to(folder).as_posix()] = dict(
                bytes=ap.stat().st_size, sha256=sha(ap)
            )
    dump(manifest_path, manifest_obj)

    write_participant_id_sidecars(folder, DATASET_NAME)
    verify_final(result)

    if use_junction:
        result['physical_path'] = str(dest_root / DATASET_NAME)
        if create_junction_if_needed(primary_final, dest_root / DATASET_NAME):
            result['junction_path'] = str(primary_final)
            result['path'] = str(primary_final)
            verify_final(result)

    if purge_cache and cache.parent.is_dir():
        shutil.rmtree(cache.parent)
        result['cache_purged'] = True

    result['storage'] = dict(
        physical_root=str(dest_root),
        used_overflow=use_junction,
        d_free_gb_before=round(d_before, 3),
        d_free_gb_after=round(disk_free_gb(primary_output), 3),
        c_free_gb_before=round(c_before, 3),
        c_free_gb_after=round(disk_free_gb(cache_root), 3),
    )
    dump(ROOT / 'docs' / 'hmc-sleep-conversion-result.json', result)
    print(
        f'[{DATASET_NAME}] Verified & complete: {result["train_cases"]} TRAIN / {result["test_cases"]} TEST, '
        f'{result["channels"]} ch x {result["timepoints"]} pts @ {result["frequency"]} Hz, '
        f'{result["size_GB"]:.2f} GB | D: free={result["storage"]["d_free_gb_after"]:.2f} GB, '
        f'C: free={result["storage"]["c_free_gb_after"]:.2f} GB',
        flush=True,
    )
    return result


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--cache-root', type=Path, default=Path('C:/Data/EEGSources'))
    parser.add_argument('--output', type=Path, default=Path('D:/Data/EEG'))
    parser.add_argument('--overflow-output', type=Path, default=Path('C:/Data/EEG'))
    parser.add_argument('--min-free-gb', type=float, default=5.0)
    parser.add_argument('--keep-cache', action='store_true')
    args = parser.parse_args()

    primary_final = args.output / DATASET_NAME
    overflow_final = args.overflow_output / DATASET_NAME if args.overflow_output else None
    if primary_final.exists():
        print(f'Skipping already-exported {DATASET_NAME} at {primary_final}; verifying...', flush=True)
        verify_final({'dataset': DATASET_NAME, 'path': str(primary_final)})
        return
    if overflow_final is not None and overflow_final.exists():
        print(f'Found {DATASET_NAME} on overflow {overflow_final}; verifying...', flush=True)
        create_junction_if_needed(primary_final, overflow_final)
        verify_final({'dataset': DATASET_NAME, 'path': str(primary_final if primary_final.exists() else overflow_final)})
        return

    prepare_haaglanden_sleep(
        cache_root=args.cache_root,
        primary_output=args.output,
        overflow_output=args.overflow_output,
        min_free_gb=args.min_free_gb,
        purge_cache=not args.keep_cache,
    )


if __name__ == '__main__':
    main()
