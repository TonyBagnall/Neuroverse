"""Unit tests for `prepare_clinical_final_pair.py` extraction and split contracts."""
from __future__ import annotations

import pytest

from tools.prepare_clinical_final_pair import (
    extract_attlapse_nogo_trials,
    extract_ds003478_rest_epochs,
    stratified_subject_split,
)


def test_stratified_subject_split_preserves_class_ratios_and_disjointness() -> None:
    """Stratified whole-participant split selects deterministic 75% per class with zero overlap."""
    n_controls = 8
    n_cases_cls = 4
    mapping = {
        **{f"sub-C{i:02d}": "1" for i in range(1, n_controls + 1)},
        **{f"sub-P{i:02d}": "2" for i in range(1, n_cases_cls + 1)},
    }
    train_ids = stratified_subject_split(mapping, train_ratio=0.75)
    expected_train_controls = {f"sub-C{i:02d}" for i in range(1, int(0.75 * n_controls) + 1)}
    expected_train_cases = {f"sub-P{i:02d}" for i in range(1, int(0.75 * n_cases_cls) + 1)}
    assert train_ids == (expected_train_controls | expected_train_cases)
    test_ids = set(mapping) - train_ids
    assert len(test_ids) == (n_controls + n_cases_cls) - len(train_ids)
    assert train_ids.isdisjoint(test_ids)


def test_extract_ds003478_rest_epochs_balances_eyes_states_and_skips_boundaries() -> None:
    """ds003478 extractor selects equal Eyes-Closed and Eyes-Open windows while skipping boundaries."""
    points = 1000
    per_eye = 3
    spacing = 1100
    n_samples = 20000
    # First EC trigger at latency 501 (0-based 500) is crossed by a boundary at latency 901 (0-based 900)
    events = [
        {"type": "11", "latency": 501},
        {"type": "boundary", "latency": 901},
    ]
    cursor = 2001
    for i in range(per_eye + 1):
        events.append({"type": "12", "latency": cursor})
        cursor += spacing
    for i in range(per_eye + 1):
        events.append({"type": "13", "latency": cursor})
        cursor += spacing

    selected = extract_ds003478_rest_epochs(
        events, n_samples=n_samples, points=points, per_eye_condition=per_eye
    )
    assert len(selected) == 2 * per_eye
    assert sum(1 for e in selected if e["eyes_state"] == "eyes_closed") == per_eye
    assert sum(1 for e in selected if e["eyes_state"] == "eyes_open") == per_eye
    assert all(e["start_sample"] != 500 for e in selected)
    assert [e["start_sample"] for e in selected] == sorted(e["start_sample"] for e in selected)
    for left, right in zip(selected, selected[1:]):
        assert left["end_sample"] <= right["start_sample"]


def test_extract_ds003478_rest_epochs_raises_when_condition_underpopulated() -> None:
    """ds003478 extractor raises ValueError when clean triggers fall short of quota."""
    points = 1000
    per_eye = 2
    events = [
        {"type": "11", "latency": 1},
        {"type": "12", "latency": 1201},
        {"type": "12", "latency": 2401},
    ]
    with pytest.raises(ValueError, match="Insufficient clean 2000 ms rest triggers"):
        extract_ds003478_rest_epochs(events, n_samples=5000, points=points, per_eye_condition=per_eye)


def test_extract_attlapse_nogo_trials_filters_overlapping_and_truncated_targets() -> None:
    """ATTLAPSE extractor retains clean stimulus_no_go epochs and logs truncated/crowded targets."""
    points = 768
    n_samples = 5000
    rows = [
        {"trial_type": "stimulus_go", "value": "1", "sample": "100", "onset": "0.195"},
        # Valid No-Go #1: [1100, 1868] strictly before next Go at 2100
        {"trial_type": "stimulus_no_go", "value": "2", "sample": "1100", "onset": "2.148"},
        {"trial_type": "stimulus_go", "value": "1", "sample": "2100", "onset": "4.101"},
        # Crowded No-Go #2: [3000, 3768] overlaps next Go at 3500 -> dropped
        {"trial_type": "stimulus_no_go", "value": "2", "sample": "3000", "onset": "5.859"},
        {"trial_type": "stimulus_go", "value": "1", "sample": "3500", "onset": "6.836"},
        # Valid No-Go #3: [3800, 4568] <= n_samples
        {"trial_type": "stimulus_no_go", "value": "2", "sample": "3800", "onset": "7.422"},
        # Truncated No-Go #4: [4600, 5368] > n_samples -> dropped
        {"trial_type": "stimulus_no_go", "value": "2", "sample": "4600", "onset": "8.984"},
    ]
    extracted, dropped = extract_attlapse_nogo_trials(rows, n_samples=n_samples, points=points)
    expected_retained = 2
    expected_dropped = 2
    assert len(extracted) == expected_retained
    assert [e["start_sample"] for e in extracted] == [1100, 3800]
    assert all(e["end_sample"] - e["start_sample"] == points for e in extracted)
    assert len(dropped) == expected_dropped
    assert {d["reason"] for d in dropped} == {
        "overlaps_subsequent_stimulus_onset",
        "exceeds_recording_bounds",
    }
