"""Unit tests for Cognitive Replacements (`IllusoryMovement` & `StylisedFaceEmotion`)."""
from __future__ import annotations

import csv
from pathlib import Path
import tempfile

import numpy as np
import pytest

from tools.prepare_cognitive_group_a import verify_final
from tools.prepare_cognitive_replacements import (
    DS003343_AUX_TAIL,
    DS003343_CANONICAL_16,
    decode_ds003343_bdf,
    extract_ds003343_trials,
    extract_ds004324_block1_trials,
    write_participant_id_sidecars,
)
from tools.prepare_moabb import dump, sha


def _pack_int24_le(values: np.ndarray) -> bytes:
    """Pack 1D signed int32 values into 24-bit two's-complement little-endian bytes."""
    clipped = np.asarray(values, dtype=np.int32)
    u24 = clipped & 0xFFFFFF
    out = np.empty((u24.size, 3), dtype=np.uint8)
    out[:, 0] = u24 & 0xFF
    out[:, 1] = (u24 >> 8) & 0xFF
    out[:, 2] = (u24 >> 16) & 0xFF
    return out.tobytes()


def _build_synthetic_overwritten_bdf(
    eeg_uV: np.ndarray,
    status_codes: np.ndarray,
    declared_header_records: int,
    srate: int,
) -> bytes:
    """Construct a BDF byte buffer reproducing ds003343's header-overwritten layout."""
    n_eeg, n_samples = eeg_uV.shape
    n_aux = len(DS003343_AUX_TAIL)
    ns = n_eeg + n_aux
    n_records = n_samples // srate
    header_bytes = 256 * declared_header_records

    fixed = bytearray(b' ' * 256)
    fixed[0] = 0xFF
    fixed[1:8] = b'BIOSEMI'
    fixed[184:192] = f'{header_bytes:<8d}'.encode('ascii')
    fixed[236:244] = f'{n_records:<8d}'.encode('ascii')
    fixed[244:252] = f'{1:<8d}'.encode('ascii')
    fixed[252:256] = f'{ns:<4d}'.encode('ascii')

    labels = list(DS003343_CANONICAL_16[:n_eeg]) + list(DS003343_AUX_TAIL)
    units = ['uV'] * n_eeg + [''] * n_aux
    phys_min = [-1000.0] * n_eeg + [0.0] * n_aux
    phys_max = [1000.0] * n_eeg + [65535.0] * n_aux
    dig_min = [-100000] * n_eeg + [0] * n_aux
    dig_max = [100000] * n_eeg + [65535] * n_aux
    spr = [srate] * ns

    def _pad_block(items: list[str], width: int) -> bytes:
        return b''.join(f'{str(v):<{width}s}'[:width].encode('latin-1') for v in items)

    sig_hdr = b''.join([
        _pad_block(labels, 16),
        _pad_block(['Active'] * ns, 80),
        _pad_block(units, 8),
        _pad_block([f'{v:.1f}' for v in phys_min], 8),
        _pad_block([f'{v:.1f}' for v in phys_max], 8),
        _pad_block([str(v) for v in dig_min], 8),
        _pad_block([str(v) for v in dig_max], 8),
        _pad_block([''] * ns, 80),
        _pad_block([str(v) for v in spr], 8),
        _pad_block([''] * ns, 32),
    ])
    full_ascii_header = bytes(fixed) + sig_hdr

    # Gain is 2000 / 200000 = 0.01 uV per digital step
    eeg_dig = np.rint(eeg_uV * 100.0).astype(np.int32).reshape(n_eeg, n_records, srate)
    aux_dig = np.zeros((n_aux, n_records, srate), dtype=np.int32)
    aux_dig[-1] = status_codes.reshape(n_records, srate)
    all_dig = np.concatenate([eeg_dig, aux_dig], axis=0).transpose(1, 0, 2).reshape(-1)
    payload = _pack_int24_le(all_dig)

    buf = bytearray(header_bytes + len(payload))
    buf[header_bytes:] = payload
    # Upstream bug: writing full_ascii_header (> header_bytes) overwrites start of Record 0 ch 0
    buf[: len(full_ascii_header)] = full_ascii_header
    return bytes(buf)


def test_decode_ds003343_bdf_recovers_microvolts_and_status_past_overwritten_header():
    """Verify BDF decoder recovers exact uV signals and STATUS triggers despite header_bytes < 256*(ns+1)."""
    n_eeg = len(DS003343_CANONICAL_16)
    srate = 100
    n_records = 6
    n_samples = n_records * srate
    declared_header_records = 18  # 4,608 bytes vs 21 * 256 = 5,376 signal header bytes

    rng = np.random.default_rng(20261115)
    eeg_true = np.round(rng.normal(0.0, 25.0, size=(n_eeg, n_samples)), 2)
    status_true = np.zeros(n_samples, dtype=np.int32)
    illusion_sample = 3 * srate + 17
    sham_sample = 4 * srate + 43
    status_true[illusion_sample] = 82
    status_true[sham_sample] = 62

    raw_bytes = _build_synthetic_overwritten_bdf(
        eeg_true, status_true, declared_header_records=declared_header_records, srate=srate
    )
    with tempfile.TemporaryDirectory() as tmp:
        bdf_path = Path(tmp) / 'synthetic_run.bdf'
        bdf_path.write_bytes(raw_bytes)

        eeg_dec, status_dec, meta = decode_ds003343_bdf(
            bdf_path, eeg_picks=list(range(n_eeg)), status_index=n_eeg + len(DS003343_AUX_TAIL) - 1
        )

        overwritten = meta['overwritten_record0_ch0_samples']
        assert overwritten == (256 * (n_eeg + len(DS003343_AUX_TAIL) + 1) - 256 * declared_header_records) // 3
        assert eeg_dec.shape == (n_eeg, n_samples)
        assert status_dec.shape == (n_samples,)
        # Past Record 0 ch 0's overwritten prefix, every sample matches within 0.01 uV quantisation
        np.testing.assert_allclose(eeg_dec[:, srate:], eeg_true[:, srate:], atol=1e-6)
        assert int(status_dec[illusion_sample]) == 82
        assert int(status_dec[sham_sample]) == 62

        # Truncating 3 bytes must trigger payload byte mismatch check
        bad_path = Path(tmp) / 'truncated.bdf'
        bad_path.write_bytes(raw_bytes[:-3])
        with pytest.raises(ValueError, match='payload byte mismatch'):
            decode_ds003343_bdf(bad_path, eeg_picks=list(range(n_eeg)), status_index=n_eeg + 3)


def test_extract_ds003343_trials_enforces_safe_offset_and_hardware_status_match():
    """Verify 1-based BIDS onset maps to 0-based STATUS trigger and rejects mismatched triggers."""
    n_channels = 4
    points = 60
    min_safe = 50
    n_samples = 400
    rng = np.random.default_rng(42)
    scalp = rng.normal(0.0, 20.0, size=(n_channels, n_samples))
    status = np.zeros(n_samples, dtype=np.int32)

    s_illusion = 100
    s_peak_ignored = 120
    s_sham = 220
    status[s_illusion] = 82
    status[s_peak_ignored] = 90
    status[s_sham] = 62

    events = [
        dict(onset=str(s_illusion + 1), duration='0', event_value='82', event_name='illusion_start'),
        dict(onset=str(s_peak_ignored + 1), duration='0', event_value='90', event_name='illusion_peak'),
        dict(onset=str(s_sham + 1), duration='0', event_value='62', event_name='sham_start'),
    ]
    wins, meta, dropped = extract_ds003343_trials(
        scalp, status, events, points=points, min_safe_sample=min_safe, seen_hashes=set()
    )
    assert len(wins) == 2
    assert not dropped
    assert [m['start_sample'] for m in meta] == [s_illusion, s_sham]
    assert [m['label'] for m in meta] == ['1', '2']
    np.testing.assert_array_equal(wins[0], scalp[:, s_illusion : s_illusion + points])
    np.testing.assert_array_equal(wins[1], scalp[:, s_sham : s_sham + points])

    # Corrupting hardware trigger must raise ValueError
    status_bad = status.copy()
    status_bad[s_sham] = 0
    with pytest.raises(ValueError, match='Hardware STATUS mismatch'):
        extract_ds003343_trials(scalp, status_bad, events, points=points, min_safe_sample=min_safe)

    # Trial inside overwritten header zone must raise ValueError
    unsafe_events = [dict(onset='10', duration='0', event_value='82', event_name='illusion_start')]
    with pytest.raises(ValueError, match='safe guard'):
        extract_ds003343_trials(scalp, status, unsafe_events, points=points, min_safe_sample=min_safe)


def test_extract_ds004324_block1_trials_restricts_to_block1_and_maps_three_face_styles():
    """Verify only Block 1 stimuli are extracted, railed trials are dropped, and img/sf/toon map to 1/2/3."""
    n_channels = 4
    hz = 500.0
    points = 450
    n_seconds = 12
    n_samples = int(n_seconds * hz)
    rng = np.random.default_rng(99)
    dc_offsets = np.array([25000.0, -18500.0, 31200.0, -9400.0])[:, None]
    ac_signal = rng.normal(0.0, 15.0, size=(n_channels, n_samples))
    scalp = ac_signal + dc_offsets

    s_pre = int(1.0 * hz)
    s_img = int(3.0 * hz)
    s_railed = int(4.0 * hz)
    s_sf = int(5.0 * hz)
    s_toon = int(6.0 * hz)
    s_block2 = int(9.0 * hz)
    scalp[1, s_railed : s_railed + points] = dc_offsets[1, 0]

    events = [
        dict(onset='0.5', duration='0.0', trial_type='PracticeInstructions', value='6', sample=str(int(0.5 * hz))),
        # Any stimulus before block1 marker must be ignored
        dict(onset='1.0', duration='0.0', trial_type='img/1', value='11', sample=str(s_pre)),
        dict(onset='2.5', duration='0.0', trial_type='block1', value='7', sample=str(int(2.5 * hz))),
        dict(onset='3.0', duration='0.0', trial_type='img/1', value='11', sample=str(s_img)),
        dict(onset='4.0', duration='0.0', trial_type='sf/0', value='15', sample=str(s_railed)),
        dict(onset='5.0', duration='0.0', trial_type='sf/4', value='19', sample=str(s_sf)),
        dict(onset='6.0', duration='0.0', trial_type='toon/2', value='22', sample=str(s_toon)),
        dict(onset='8.5', duration='0.0', trial_type='block2', value='8', sample=str(int(8.5 * hz))),
        # Block 2 repeats must not be included
        dict(onset='9.0', duration='0.0', trial_type='toon/1', value='21', sample=str(s_block2)),
    ]
    wins, meta, dropped = extract_ds004324_block1_trials(
        scalp, events, points=points, hz=hz, seen_hashes=set()
    )
    assert len(wins) == 3
    assert [m['start_sample'] for m in meta] == [s_img, s_sf, s_toon]
    assert [m['label'] for m in meta] == ['1', '2', '3']
    assert [m['affect_quadrant_code'] for m in meta] == ['1', '4', '2']
    assert [d['reason'] for d in dropped] == ['flat_or_railed_channel']
    for w, start in zip(wins, [s_img, s_sf, s_toon], strict=True):
        expected_ac = ac_signal[:, start : start + points] - np.mean(
            ac_signal[:, start : start + points], axis=-1, keepdims=True
        )
        np.testing.assert_allclose(w.mean(axis=-1), 0.0, atol=1e-11)
        np.testing.assert_allclose(w, expected_ac, atol=1e-10)
        assert float(np.max(np.abs(w))) < 200.0

    # Sample/onset disagreement must raise ValueError
    bad_events = [
        dict(onset='2.5', duration='0.0', trial_type='block1', value='7', sample=str(int(2.5 * hz))),
        dict(onset='3.0', duration='0.0', trial_type='img/1', value='11', sample=str(s_img + 10)),
    ]
    with pytest.raises(ValueError, match='sample/onset mismatch'):
        extract_ds004324_block1_trials(scalp, bad_events, points=points, hz=hz)


def test_write_participant_id_sidecars_emits_lf_files_and_passes_verify_final():
    """Verify participant ID files match cases TSV row-for-row with LF endings and manifest lock."""
    dataset_name = 'SyntheticCognitive'
    train_ids = ['sub-01', 'sub-01', 'sub-02']
    test_ids = ['sub-03', 'sub-04']

    with tempfile.TemporaryDirectory() as tmp:
        folder = Path(tmp) / dataset_name
        folder.mkdir()
        for split, ids in (('train', train_ids), ('test', test_ids)):
            tsv_path = folder / f'cases_{split}.tsv'
            with tsv_path.open('w', encoding='utf-8', newline='') as f:
                w = csv.DictWriter(f, fieldnames=['participant_id', 'label'], delimiter='\t', lineterminator='\n')
                w.writeheader()
                for pid in ids:
                    w.writerow({'participant_id': pid, 'label': '1'})

        manifest_path = folder / f'{dataset_name}_manifest.json'
        dump(
            manifest_path,
            dict(
                name=dataset_name,
                artifacts={
                    p.relative_to(folder).as_posix(): dict(bytes=p.stat().st_size, sha256=sha(p))
                    for p in folder.iterdir()
                    if p.is_file()
                },
            ),
        )

        written = write_participant_id_sidecars(folder, dataset_name)
        assert set(written) == {f'{dataset_name}_id_TRAIN.txt', f'{dataset_name}_id_TEST.txt'}
        verify_final({'dataset': dataset_name, 'path': str(folder)})

        raw_train = (folder / f'{dataset_name}_id_TRAIN.txt').read_bytes()
        raw_test = (folder / f'{dataset_name}_id_TEST.txt').read_bytes()
        assert b'\r' not in raw_train and b'\r' not in raw_test
        assert raw_train.decode('utf-8').splitlines() == train_ids
        assert raw_test.decode('utf-8').splitlines() == test_ids
