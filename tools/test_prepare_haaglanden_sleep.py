"""Unit tests for `HaaglandenSleepStages` (`tools/prepare_haaglanden_sleep.py`)."""
from __future__ import annotations

import numpy as np
import pytest

from tools.prepare_haaglanden_sleep import (
    allocate_proportional_stage_quotas,
    extract_hmc_patient_trials,
    parse_hmc_sleepscoring_txt,
    parse_sha256sums,
    select_evenly_spaced_indices,
)


def test_parse_hmc_sleepscoring_txt_keeps_only_30s_five_stage_annotations():
    """Verify non-stage events (Lights off/on) and non-30s rows are ignored and W..R map to 1..5."""
    sample_csv = "\n".join([
        "Date, Time, Recording onset, Duration, Annotation, Linked channel",
        "01.01.01, 23.59.30, 0, 30, Sleep stage W, ",
        "02.01.01, 00.00.03.430, 33.43, 0, Lights off, EEG F4-A1",
        "02.01.01, 00.00.30, 60, 30, Sleep stage N1, ",
        "02.01.01, 00.01.00, 90, 30, Sleep stage N2, ",
        "02.01.01, 00.01.30, 120, 30, Sleep stage N3, ",
        "02.01.01, 00.02.00, 150, 30, Sleep stage R, ",
        "02.01.01, 00.02.30, 180, 15, Sleep stage W, ",
    ])
    rows = parse_hmc_sleepscoring_txt(sample_csv)
    assert [r["label"] for r in rows] == ["1", "2", "3", "4", "5"]
    assert [r["source_label"] for r in rows] == ["Wake", "N1", "N2", "N3", "REM"]
    assert [r["onset_seconds"] for r in rows] == [0.0, 60.0, 90.0, 120.0, 150.0]

    with pytest.raises(ValueError, match="header"):
        parse_hmc_sleepscoring_txt("Wrong,Header\n1,2\n")


def test_allocate_proportional_stage_quotas_and_quantile_indices_are_exact():
    """Verify largest-remainder quotas sum to target_total and preserve present stages >= 5 epochs."""
    target_total = 20
    counts = {"1": 150, "2": 6, "3": 420, "4": 80, "5": 144}
    quotas = allocate_proportional_stage_quotas(counts, target_total=target_total)
    assert sum(quotas.values()) == target_total
    assert set(quotas) == set(counts)
    assert quotas["2"] >= 1
    assert quotas["3"] > quotas["1"] > quotas["4"]

    n_items = 50
    k_pick = 5
    idxs = select_evenly_spaced_indices(n_items, k_pick)
    assert idxs == [5, 15, 25, 35, 45]


def test_extract_hmc_patient_trials_crops_central_10s_and_drops_flat_or_edge_epochs():
    """Verify central [+10 s, +20 s) window crop, flat-channel rejection, and chronological order."""
    n_channels = 4
    hz = 64
    points = 10 * hz
    n_epochs = 8
    total_samples = n_epochs * 30 * hz

    rng = np.random.default_rng(20261117)
    scalp = rng.normal(0.0, 20.0, size=(n_channels, total_samples))
    # Make epoch index 2 flat on channel 0 so it must be rejected
    flat_epoch_idx = 2
    s_flat = (flat_epoch_idx * 30 + 10) * hz
    scalp[0, s_flat : s_flat + points] = 5.0

    stage_cycle = ["Sleep stage W", "Sleep stage N1", "Sleep stage N2", "Sleep stage N3", "Sleep stage R"]
    scoring_rows = []
    # Include one out-of-bounds trailing annotation at epoch n_epochs
    for ep in range(n_epochs + 1):
        ann = stage_cycle[ep % len(stage_cycle)]
        code = str((ep % len(stage_cycle)) + 1)
        scoring_rows.append(
            dict(
                onset_seconds=float(ep * 30),
                duration_seconds=30.0,
                raw_annotation=ann,
                source_label=ann.split()[-1],
                label=code,
            )
        )

    cap = 5
    wins, meta, dropped = extract_hmc_patient_trials(
        scalp,
        scoring_rows,
        hz=hz,
        points=points,
        subwindow_offset_sec=10.0,
        epochs_per_patient=cap,
        seen_hashes=set(),
    )
    assert len(wins) == cap
    starts = [m["start_sample"] for m in meta]
    assert starts == sorted(starts)
    assert s_flat not in starts
    reasons = {d["reason"] for d in dropped}
    assert {"incomplete_30s_epoch_at_recording_edge", "flat_or_railed_channel"} <= reasons

    for w, m in zip(wins, meta, strict=True):
        s0 = m["start_sample"]
        assert s0 == m["aasm_epoch_start_sample"] + 10 * hz
        np.testing.assert_array_equal(w, scalp[:, s0 : s0 + points])


def test_parse_sha256sums_validates_hex_digest_length():
    """Verify SHA256SUMS parser handles standard entries and rejects truncated digests."""
    digest_a = "a" * 64
    digest_b = "b" * 64
    parsed = parse_sha256sums(f"{digest_a} LICENSE.txt\n{digest_b} recordings/SN001.edf\n")
    assert parsed == {"LICENSE.txt": digest_a, "recordings/SN001.edf": digest_b}

    with pytest.raises(ValueError, match="Malformed SHA256SUMS"):
        parse_sha256sums("deadbeef LICENSE.txt\n")
