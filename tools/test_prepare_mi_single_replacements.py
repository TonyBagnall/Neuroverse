"""Unit tests for `ImaginedLimbActions` (`ds004022`) and `ImaginedArmGraspElbow` (`Tavakolan2017`)."""
from __future__ import annotations

import tempfile
from pathlib import Path

import numpy as np
import pytest

from tools import read_bci2000_native as bci
from tools.prepare_mi_single_replacements import (
    LEE_CUE_MAP,
    LEE_IMAGERY_MARKER,
    TAV_HZ,
    extract_ds004022_imagery_trials,
    extract_tavakolan_bci2000_trials,
)


def test_extract_ds004022_imagery_trials_pairs_cues_with_s8_onsets():
    """Each `S  3..S  6` cue pairs with its following `S  8` marker at 0-based sample indices."""
    n_points = 100
    cue_keys = list(LEE_CUE_MAP)
    n_trials = len(cue_keys)
    trial_stride = 250
    n_samples = n_trials * trial_stride + n_points

    events = [{"type": "boundary", "latency": 1.0}]
    expected_starts = []
    for idx, cue_code in enumerate(cue_keys):
        cue_lat_1based = float(idx * trial_stride + 21)
        imagery_lat_1based = float(idx * trial_stride + 71)
        expected_starts.append(int(imagery_lat_1based) - 1)
        events.extend(
            [
                {"type": "S  2", "latency": cue_lat_1based - 10.0},
                {"type": cue_code, "latency": cue_lat_1based},
                {"type": "S  7", "latency": cue_lat_1based + 25.0},
                {"type": LEE_IMAGERY_MARKER, "latency": imagery_lat_1based},
                {"type": "S 10", "latency": imagery_lat_1based + float(n_points + 5)},
            ]
        )

    extracted = extract_ds004022_imagery_trials(events, n_samples=n_samples, points=n_points)
    assert len(extracted) == n_trials
    assert [row["start_sample"] for row in extracted] == expected_starts
    assert [row["end_sample"] for row in extracted] == [s + n_points for s in expected_starts]
    assert [row["label"] for row in extracted] == [LEE_CUE_MAP[k][0] for k in cue_keys]
    assert [row["source_label"] for row in extracted] == [LEE_CUE_MAP[k][1] for k in cue_keys]


def test_extract_ds004022_imagery_trials_rejects_mid_epoch_boundary_or_truncation():
    """Imagery epochs crossing a `boundary` event or exceeding recording length raise ValueError."""
    n_points = 80
    n_samples = 200
    crossing_events = [
        {"type": "S  3", "latency": 11.0},
        {"type": LEE_IMAGERY_MARKER, "latency": 51.0},
        {"type": "boundary", "latency": 90.0},
    ]
    with pytest.raises(ValueError, match="crosses boundary"):
        extract_ds004022_imagery_trials(crossing_events, n_samples=n_samples, points=n_points)

    truncated_events = [
        {"type": "S  4", "latency": 100.0},
        {"type": LEE_IMAGERY_MARKER, "latency": float(n_samples - n_points + 2)},
    ]
    with pytest.raises(ValueError, match="Incomplete ds004022"):
        extract_ds004022_imagery_trials(truncated_events, n_samples=n_samples, points=n_points)


def _write_synthetic_tavakolan_dat(
    path: Path,
    n_source_ch: int,
    n_eeg: int,
    points: int,
    gain_uv: float,
) -> tuple[np.ndarray, list[int]]:
    n_classes_all = 4  # StimulusCode 1..3 retained, 4 excluded
    gap = 4
    total_samples = gap + n_classes_all * (points + gap)
    gains_str = " ".join([f"{gain_uv}muV"] * n_source_ch)
    offsets_str = " ".join(["0"] * n_source_ch)
    header = (
        f"BCI2000V= 1.1 HeaderLen= 4096 SourceCh= {n_source_ch} StatevectorLen= 4 DataFormat= float32\r\n"
        "[ State Vector Definition ]\r\n"
        "StimulusCode 16 0 0 0\r\n"
        "[ Parameter Definition ]\r\n"
        f"Source int SamplingRate= {TAV_HZ}Hz\r\n"
        f"Source list SourceChGain= {n_source_ch} {gains_str}\r\n"
        f"Source list SourceChOffset= {n_source_ch} {offsets_str}\r\n"
        "Source list ChannelNames= 0\r\n"
    ).encode("latin1")
    assert len(header) <= 4096

    rec_dtype = np.dtype([("signal", "<f4", (n_source_ch,)), ("states", "u1", (4,))])
    records = np.zeros(total_samples, dtype=rec_dtype)
    rng = np.random.default_rng(123)
    raw_f32 = rng.normal(loc=50.0, scale=25.0, size=(total_samples, n_source_ch)).astype("<f4")
    records["signal"] = raw_f32

    starts_retained = []
    cursor = gap
    for stim_code in range(1, n_classes_all + 1):
        if stim_code <= 3:
            starts_retained.append(cursor)
        for s_idx in range(cursor, cursor + points):
            records["states"][s_idx, :2] = np.frombuffer(stim_code.to_bytes(2, "little"), dtype="u1")
        cursor += points + gap

    path.write_bytes(header.ljust(4096, b" ") + records.tobytes())
    expected_uV = np.stack(
        [
            (raw_f32[s0 : s0 + points, :n_eeg].astype(np.float64) * gain_uv).T
            for s0 in starts_retained
        ],
        axis=0,
    )
    return expected_uV, starts_retained


def test_extract_tavakolan_bci2000_trials_calibrates_eeg_and_excludes_code_4():
    """BCI2000 StimulusCode 1..3 intervals yield float64 calibrated EEG while excluding StimulusCode 4."""
    n_source_ch = 10
    n_eeg = 6
    n_points = 32
    gain_uv = 0.0238419

    with tempfile.TemporaryDirectory() as tmp_dir:
        dat_path = Path(tmp_dir) / "P01Se01.DAT"
        expected_uV, expected_starts = _write_synthetic_tavakolan_dat(
            dat_path,
            n_source_ch=n_source_ch,
            n_eeg=n_eeg,
            points=n_points,
            gain_uv=gain_uv,
        )
        rec = bci.read(dat_path)
        try:
            x_trials, rows_meta, summary = extract_tavakolan_bci2000_trials(
                rec, points=n_points, n_eeg=n_eeg
            )
        finally:
            rec["data"]._mmap.close()
            del rec

    assert x_trials.shape == (len(expected_starts), n_eeg, n_points)
    assert x_trials.dtype == np.dtype("<f8")
    np.testing.assert_allclose(x_trials, expected_uV, rtol=0.0, atol=0.0)
    assert [r["start_sample"] for row_idx, r in enumerate(rows_meta)] == expected_starts
    assert [r["label"] for r in rows_meta] == ["1", "2", "3"]
    assert summary["excluded_stimulus_code_counts"] == {"4": 1}
    assert summary["excluded_boundary_fragments"] == []

