"""Prepare `TaskStress` (Figshare `14562090` v1, SAM 40).

Replaces unresolved-licence `NBackAudioCondition` in `by_type("Cognitive")` with an
open-access (`CC-BY-4.0`), 40-participant induced cognitive task-stress scalp-EEG
benchmark (`32` named 10-20 channels @ `128 Hz`, `5.0 s` = `640`-sample
non-overlapping windows from unfiltered `25.0 s` `/raw_data` trials across `4`
tasks: `relax`, `stroop`, `arithmetic`, `mirror_image` -> `1,800 TRAIN / 600 TEST
= 2,400` cases).

Verifies Figshare `Data.rar` byte count, MD5, and SHA-256, extracts with Windows
`bsdtar`, parses `Data/Coordinates.locs` for the exact 32-channel array order and
polar coordinates, exports unmodified `float64` microvolt signals to `C:/Data/EEG`
with a junction at `D:/Data/EEG/TaskStress` when `D:` headroom is below threshold,
writes and manifest-locks `TaskStress_id_{TRAIN,TEST}.txt`, runs `verify_final`,
and purges staged raw archives and intermediate `.npz` caches.
"""
from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path
import re
import shutil
import subprocess

import numpy as np
import scipy.io

from tools import prepare_open_moabb as core
from tools.prepare_cognitive_group_a import verify_final, whole_subject_split
from tools.prepare_cognitive_group_b import (
    create_junction_if_needed,
    resolve_storage_destination,
)
from tools.prepare_cognitive_replacements import write_participant_id_sidecars
from tools.prepare_diagnostic_to_30 import (
    SAMPLE_REF_CONT,
    disk_free_gb,
    extract_clean_windows,
    sanitise_text,
)
from tools.prepare_moabb import dump, sha
from tools.prepare_small_moabb import fetch
from tools.update_dataset_sidecars import finish

ROOT = Path(__file__).resolve().parents[1]

DATASET_NAME = 'TaskStress'
SOURCE_KEY = 'sam40_v1'
ESTIMATED_EXPORT_GB = 0.45

SAM40_FIGSHARE_ID = '14562090'
SAM40_VERSION = '1'
SAM40_DOI = '10.6084/m9.figshare.14562090.v1'
SAM40_DOWNLOAD_URL = 'https://ndownloader.figshare.com/files/27956376'
SAM40_RAR_BYTES = 760373159
SAM40_RAR_MD5 = '318b8b0c4e5a22c6e903534a842ce683'
SAM40_RAR_SHA256 = '5286eafc236bbff344bdaa34f9205ad350cf2e233ebc97898a141d689c40a6a1'

SAM40_LICENCE = 'CC-BY-4.0'
SAM40_LICENCE_URL = 'https://creativecommons.org/licenses/by/4.0/'
SAM40_PAPER = (
    'Ghosh, Deb, Sengupta, Phukan, Choudhury, Bhattacharyya & Janarthanan (2022), '
    'SAM 40: Dataset of 40 Subject EEG Recordings to Monitor the Induced-Stress while '
    'performing Stroop Color-Word Test, Arithmetic Task, and Mirror Image Recognition Task, '
    'Data in Brief 40:107772, DOI 10.1016/j.dib.2021.107772; Figshare 14562090 v1'
)
SAM40_SOURCE = (
    'Ghosh et al. (2022) / Jadavpur University & Ulster University / '
    'Figshare SAM 40 v1 (10.6084/m9.figshare.14562090.v1)'
)

SAM40_CANONICAL_32 = [
    'Cz', 'Fz', 'Fp1', 'F7', 'F3', 'FC1', 'C3', 'FC5',
    'FT9', 'T7', 'CP5', 'CP1', 'P3', 'P7', 'PO9', 'O1',
    'Pz', 'Oz', 'O2', 'PO10', 'P8', 'P4', 'CP2', 'CP6',
    'T8', 'FT10', 'FC6', 'C4', 'FC2', 'F4', 'F8', 'Fp2',
]

SAM40_TASK_MAP = {
    'Relax': ('1', 'relax'),
    'Stroop': ('2', 'stroop'),
    'Arithmetic': ('3', 'arithmetic'),
    'Mirror_image': ('4', 'mirror_image'),
}
SAM40_TASK_ORDER = {'Relax': 0, 'Stroop': 1, 'Arithmetic': 2, 'Mirror_image': 3}
SAM40_LABELS = {code: desc for code, desc in SAM40_TASK_MAP.values()}

SAM40_HZ = 128
SAM40_TRIAL_SAMPLES = 3200  # 25.0 s @ 128 Hz
SAM40_POINTS = 640  # 5.0 s non-overlapping windows (5 per 25.0 s trial)
SAM40_WINDOWS_PER_TRIAL = 5

SAM40_NOTE = (
    '4-class induced cognitive task-stress classification (relax, stroop, arithmetic, '
    'mirror_image) across 40 healthy young adults recorded with a 32-channel Emotiv Epoc '
    'Flex gel kit (CMS/DRL mastoid reference) at native 128 Hz (30 TRAIN sub-01..sub-30, '
    '10 TEST sub-31..sub-40 deterministic 75/25 whole-participant split). Uses exclusively '
    'the unfiltered Data/raw_data/*.mat recordings (Data/filtered_data Savitzky-Golay and '
    'wavelet-thresholded derivatives excluded) in unmodified float64 microvolts without '
    'added filtering, resampling, demeaning, baseline subtraction, or rereferencing. '
    'Partitions each 25.0-second (3,200-sample) trial into 5 contiguous non-overlapping '
    '5.0-second (640-sample) windows. Channel order follows Data/Coordinates.locs '
    '(Cz, Fz, Fp1..Fp2), verified against empirical inter-electrode spatial correlations. '
    'Open-access CC-BY-4.0 replacement for NBackAudioCondition in Core 90 Cognitive.'
)

_FILENAME_RE = re.compile(r'^([A-Za-z_]+)_sub_(\d+)_trial(\d+)\.mat$')


def parse_sam40_locs(text: str) -> list[dict]:
    """Parse EEGLAB `Coordinates.locs` lines into ordered 32-channel sensor records."""
    sensors: list[dict] = []
    for raw_line in text.splitlines():
        line = raw_line.strip()
        if not line:
            continue
        parts = line.split()
        if len(parts) != 4:
            raise ValueError(f'Malformed Coordinates.locs line: {raw_line!r}')
        idx_1based = int(parts[0])
        theta_deg = float(parts[1])
        radius = float(parts[2])
        label = parts[3].strip()
        if idx_1based != len(sensors) + 1:
            raise ValueError(f'Non-contiguous channel index {idx_1based} in Coordinates.locs')
        sensors.append(
            dict(
                index_1based=idx_1based,
                name=label,
                theta_degrees=theta_deg,
                polar_radius=radius,
            )
        )
    if [s['name'] for s in sensors] != SAM40_CANONICAL_32:
        raise ValueError(
            f"Coordinates.locs labels {[s['name'] for s in sensors]} do not match canonical {SAM40_CANONICAL_32}"
        )
    return sensors


def parse_sam40_raw_filename(filename: str) -> dict:
    """Parse `<Task>_sub_<1..40>_trial<1..3>.mat` into canonical metadata."""
    m = _FILENAME_RE.match(filename)
    if not m:
        raise ValueError(f'Unexpected SAM40 raw_data filename: {filename!r}')
    task_raw, sub_num_str, trial_num_str = m.group(1), m.group(2), m.group(3)
    if task_raw not in SAM40_TASK_MAP:
        raise ValueError(f'Unrecognised SAM40 task {task_raw!r} in {filename!r}')
    sub_num = int(sub_num_str)
    trial_num = int(trial_num_str)
    if not (1 <= sub_num <= 40):
        raise ValueError(f'Out-of-range subject number {sub_num} in {filename!r}')
    if not (1 <= trial_num <= 3):
        raise ValueError(f'Out-of-range trial number {trial_num} in {filename!r}')
    encoded, source_label = SAM40_TASK_MAP[task_raw]
    return dict(
        filename=filename,
        raw_task=task_raw,
        subject_number=sub_num,
        participant_id=f'sub-{sub_num:02d}',
        trial_number=trial_num,
        run_id=f'{source_label}_trial-{trial_num:02d}',
        source_label=source_label,
        label=encoded,
    )


def extract_sam40_trial_windows(
    trial_eeg: np.ndarray,
    points: int = SAM40_POINTS,
    expected_samples: int = SAM40_TRIAL_SAMPLES,
    expected_channels: int = len(SAM40_CANONICAL_32),
    seen_hashes: set[str] | None = None,
) -> tuple[list[np.ndarray], list[int], list[dict]]:
    """Partition one `(32, 3200)` raw trial into 5 non-overlapping 640-sample windows."""
    if trial_eeg.ndim != 2 or trial_eeg.shape != (expected_channels, expected_samples):
        raise ValueError(
            f'Expected SAM40 trial shape ({expected_channels}, {expected_samples}), got {trial_eeg.shape}'
        )
    n_windows = expected_samples // points
    candidate_starts = [i * points for i in range(n_windows)]
    wins, starts, dropped = extract_clean_windows(
        np.asarray(trial_eeg, dtype='<f8'),
        candidate_starts,
        points=points,
        boundary_samples=[],
        max_windows=None,
        seen_hashes=seen_hashes,
    )
    return wins, starts, dropped


def _md5_and_sha256(path: Path) -> tuple[str, str]:
    md5 = hashlib.md5()
    sha256 = hashlib.sha256()
    with path.open('rb') as f:
        for chunk in iter(lambda: f.read(4 * 1024 * 1024), b''):
            md5.update(chunk)
            sha256.update(chunk)
    return md5.hexdigest(), sha256.hexdigest()


def stage_and_extract_sam40(cache: Path, legacy_rar: Path | None = None) -> tuple[dict, Path, list[dict]]:
    """Verify or download `Data.rar`, extract via `bsdtar`, and write cryptographic source lock."""
    cache.mkdir(parents=True, exist_ok=True)
    rar_path = cache / 'Data.rar'
    if not rar_path.is_file() and legacy_rar is not None and legacy_rar.is_file():
        if legacy_rar.resolve() != rar_path.resolve():
            shutil.move(str(legacy_rar), str(rar_path))

    if not rar_path.is_file() or rar_path.stat().st_size != SAM40_RAR_BYTES:
        fetch(SAM40_DOWNLOAD_URL, rar_path, checksum=f'sha256:{SAM40_RAR_SHA256}')

    actual_bytes = rar_path.stat().st_size
    actual_md5, actual_sha256 = _md5_and_sha256(rar_path)
    if actual_bytes != SAM40_RAR_BYTES or actual_md5 != SAM40_RAR_MD5 or actual_sha256 != SAM40_RAR_SHA256:
        raise ValueError(
            f'SAM40 Data.rar checksum mismatch: size={actual_bytes}, md5={actual_md5}, sha256={actual_sha256}'
        )

    extract_root = cache / 'extracted'
    data_dir = extract_root / 'Data'
    if not (data_dir / 'Coordinates.locs').is_file() or not (data_dir / 'raw_data').is_dir():
        legacy_extract = legacy_rar.parent / 'extracted' if legacy_rar is not None else None
        if legacy_extract is not None and (legacy_extract / 'Data' / 'Coordinates.locs').is_file():
            if extract_root.exists():
                shutil.rmtree(extract_root)
            shutil.move(str(legacy_extract), str(extract_root))
        else:
            extract_root.mkdir(parents=True, exist_ok=True)
            subprocess.run(
                [r'C:\Windows\System32\tar.exe', '-xf', str(rar_path), '-C', str(extract_root)],
                check=True,
            )

    locs_path = data_dir / 'Coordinates.locs'
    sensors = parse_sam40_locs(locs_path.read_text(encoding='utf-8'))
    shutil.copy2(locs_path, cache / 'Coordinates.locs')

    scales_path = data_dir / 'scales.xls'
    if scales_path.is_file():
        shutil.copy2(scales_path, cache / 'scales.xls')

    inline_files = [
        dict(
            name='Data.rar',
            url=SAM40_DOWNLOAD_URL,
            bytes=actual_bytes,
            md5=actual_md5,
            checksum=f'sha256:{actual_sha256}',
            sha256=actual_sha256,
        ),
        dict(
            name='Coordinates.locs',
            url=f'https://doi.org/{SAM40_DOI}',
            bytes=locs_path.stat().st_size,
            checksum='sha256:' + sha(locs_path),
            sha256=sha(locs_path),
        ),
    ]
    if scales_path.is_file():
        inline_files.append(
            dict(
                name='scales.xls',
                url=f'https://doi.org/{SAM40_DOI}',
                bytes=scales_path.stat().st_size,
                checksum='sha256:' + sha(scales_path),
                sha256=sha(scales_path),
            )
        )

    receipt = dict(
        dataset=DATASET_NAME,
        source_record_id=f'figshare:{SAM40_FIGSHARE_ID}.v{SAM40_VERSION}',
        source_revision=f'Figshare {SAM40_FIGSHARE_ID} v{SAM40_VERSION} (DOI {SAM40_DOI})',
        licence=SAM40_LICENCE,
        licence_evidence='Figshare API v2 articles/14562090 license=CC BY 4.0',
        source_urls=[f'https://doi.org/{SAM40_DOI}', SAM40_DOWNLOAD_URL],
        files=inline_files,
    )
    for alias in ('download-receipt.json', 'source-record.json', 'original-source-lock.json'):
        dump(cache / alias, receipt)
    dump(ROOT / 'docs' / 'sam40-source-lock.json', receipt)
    return receipt, data_dir, sensors


def sam40_records(cache: Path, spec: dict):
    receipt = json.loads((cache / 'download-receipt.json').read_text(encoding='utf-8'))
    data_dir = Path(spec['_data_dir'])
    raw_dir = data_dir / 'raw_data'

    parsed_items = []
    for mat_path in raw_dir.glob('*.mat'):
        meta = parse_sam40_raw_filename(mat_path.name)
        meta['path'] = mat_path
        parsed_items.append(meta)

    if len(parsed_items) != 480:
        raise ValueError(f'Expected 480 raw_data .mat files in SAM40, got {len(parsed_items)}')

    parsed_items.sort(
        key=lambda item: (
            item['participant_id'],
            SAM40_TASK_ORDER[item['raw_task']],
            item['trial_number'],
        )
    )

    pids = sorted({item['participant_id'] for item in parsed_items})
    if len(pids) != 40:
        raise ValueError(f'Expected 40 participants in SAM40, got {len(pids)}')

    train_subs, _ = whole_subject_split(pids, train_ratio=0.75)
    spec['_state']['train_subjects'] = train_subs
    spec['metadata_updates']['split_definition'] = (
        f'Deterministic 75/25 whole-participant split in sorted subject ID order '
        f'(first {len(train_subs)} participants sub-01..sub-30 TRAIN, remaining '
        f'{len(pids) - len(train_subs)} participants sub-31..sub-40 TEST); zero shared participants.'
    )

    seen_hashes: set[str] = set()
    raw_file_records: list[dict] = []

    for item in parsed_items:
        mp: Path = item['path']
        rel_name = f"Data/raw_data/{item['filename']}"
        file_sha = sha(mp)
        raw_file_records.append(
            dict(
                name=rel_name,
                url=f'https://doi.org/{SAM40_DOI}',
                bytes=mp.stat().st_size,
                checksum=f'sha256:{file_sha}',
                sha256=file_sha,
            )
        )

        mat_obj = scipy.io.loadmat(mp)
        non_private = [k for k in mat_obj if not k.startswith('__')]
        if non_private != ['Data']:
            raise ValueError(f'Unexpected MAT variables in {rel_name}: {non_private}')
        scalp = np.asarray(mat_obj['Data'], dtype='<f8')

        wins, starts, dropped = extract_sam40_trial_windows(
            scalp,
            points=SAM40_POINTS,
            expected_samples=SAM40_TRIAL_SAMPLES,
            expected_channels=len(SAM40_CANONICAL_32),
            seen_hashes=seen_hashes,
        )
        if len(wins) != SAM40_WINDOWS_PER_TRIAL or dropped:
            raise ValueError(
                f'Expected {SAM40_WINDOWS_PER_TRIAL} clean windows in {rel_name}, got {len(wins)} (dropped={dropped})'
            )

        rows = []
        for w_idx, start_sample in enumerate(starts):
            r = core.base_row(
                item['participant_id'],
                'ses-01',
                item['run_id'],
                rel_name,
                w_idx,
                start_sample,
                SAM40_POINTS,
                SAM40_HZ,
                item['source_label'],
                item['label'],
            )
            r.update(
                sample_reference=SAMPLE_REF_CONT,
                raw_task_prefix=item['raw_task'],
                source_trial_number=item['trial_number'],
                window_index_within_trial=w_idx,
            )
            rows.append(r)

        info = dict(
            recording_id=rel_name,
            participant_id=item['participant_id'],
            session_id='ses-01',
            run_id=item['run_id'],
            source_file=rel_name,
            source_file_sha256=file_sha,
            native_sampling_frequency_hz=float(SAM40_HZ),
            native_samples=int(scalp.shape[1]),
            native_channels=int(scalp.shape[0]),
            retained_windows=len(wins),
            dropped_windows_count=len(dropped),
        )
        yield np.stack(wins, axis=0), rows, list(SAM40_CANONICAL_32), info

    full_files = sorted(receipt['files'] + raw_file_records, key=lambda x: x['name'])
    spec['_state']['all_source_files'] = full_files
    dump(ROOT / 'docs' / 'sam40-source-lock.json', {**receipt, 'files': full_files})


def build_sam40_spec(cache_root: Path, data_dir: Path, sensors: list[dict]) -> tuple[dict, Path]:
    sub_cache = 'TaskStress/sam40_v1'
    cache = Path(cache_root) / sub_cache
    cache_ev = [
        fn for fn in ('Coordinates.locs', 'scales.xls', 'original-source-lock.json')
        if (cache / fn).is_file()
    ]
    state: dict = {}
    spec = dict(
        name=DATASET_NAME,
        source=SAM40_SOURCE,
        cache=sub_cache,
        hz=SAM40_HZ,
        points=SAM40_POINTS,
        classes=len(SAM40_LABELS),
        train_subjects=0,
        licence=SAM40_LICENCE,
        licence_url=SAM40_LICENCE_URL,
        moabb_revision=None,
        doi=SAM40_DOI,
        paper=SAM40_PAPER,
        labels=SAM40_LABELS,
        splitter=lambda people, chunks, st=state: st['train_subjects'],
        evidence_files=['sam40-source-lock.json'],
        cache_evidence_files=cache_ev,
        conversion_files=[
            'prepare_sam40.py',
            'prepare_cognitive_replacements.py',
            'prepare_cognitive_group_a.py',
            'prepare_cognitive_group_b.py',
            'prepare_diagnostic_to_30.py',
        ],
        intermediate_directory='classification-intermediate-full',
        note=sanitise_text(SAM40_NOTE),
        _data_dir=str(data_dir),
        _sensors=sensors,
        _state=state,
        metadata_updates=dict(
            domain='Psy',
            original_source_url=f'https://doi.org/{SAM40_DOI}',
            paper_reference=sanitise_text(SAM40_PAPER),
            window_overlap_seconds=0,
            parent_trial_seconds=25.0,
            windows_per_trial=SAM40_WINDOWS_PER_TRIAL,
            excluded_participants=[],
        ),
    )
    return spec, cache


def prepare_sam40(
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
        f'[{DATASET_NAME}] Starting SAM40 v1 conversion: '
        f'D: free={d_before:.2f} GB, C: free={c_before:.2f} GB, '
        f'target={dest_root / DATASET_NAME} (overflow={use_junction})',
        flush=True,
    )

    cache = cache_root / 'TaskStress' / 'sam40_v1'
    legacy_rar = cache_root / 'SAM40' / 'Data.rar'
    _, data_dir, sensors_meta = stage_and_extract_sam40(cache, legacy_rar=legacy_rar)
    spec, cache = build_sam40_spec(cache_root, data_dir, sensors_meta)
    core.SPECS[SOURCE_KEY] = spec
    core.READERS[SOURCE_KEY] = sam40_records

    result = core.prepare(SOURCE_KEY, cache_root, dest_root)
    folder = Path(result['path'])
    m = json.loads((folder / f'{DATASET_NAME}_metadata.json').read_text(encoding='utf-8'))

    for sensor in m['sensors']:
        pre_idx = sensor['pre_flat_removal_array_index']
        s_ref = sensors_meta[pre_idx]
        sensor['native_channel_index'] = pre_idx
        sensor['polar_theta_degrees'] = s_ref['theta_degrees']
        sensor['polar_radius'] = s_ref['polar_radius']
        sensor['identity_evidence'] = (
            'Data/Coordinates.locs 32-channel Emotiv Epoc Flex 10-20 gel layout, '
            'verified against inter-electrode spatial correlations across all 40 participants'
        )

    full_files = spec['_state'].get('all_source_files')
    manifest_updates = dict(
        label_mapping=spec['labels'],
        split_definition=m['split_definition'],
        excluded_participants=[],
    )
    if full_files is not None:
        manifest_updates['source_files'] = full_files
        lock_doc = ROOT / 'docs' / 'sam40-source-lock.json'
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

    if purge_cache:
        if cache.parent.is_dir():
            shutil.rmtree(cache.parent)
        legacy_dir = cache_root / 'SAM40'
        if legacy_dir.is_dir():
            shutil.rmtree(legacy_dir)
        result['cache_purged'] = True

    result['storage'] = dict(
        physical_root=str(dest_root),
        used_overflow=use_junction,
        d_free_gb_before=round(d_before, 3),
        d_free_gb_after=round(disk_free_gb(primary_output), 3),
        c_free_gb_before=round(c_before, 3),
        c_free_gb_after=round(disk_free_gb(cache_root), 3),
    )
    dump(ROOT / 'docs' / 'sam40-conversion-result.json', result)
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

    prepare_sam40(
        cache_root=args.cache_root,
        primary_output=args.output,
        overflow_output=args.overflow_output,
        min_free_gb=args.min_free_gb,
        purge_cache=not args.keep_cache,
    )


if __name__ == '__main__':
    main()
