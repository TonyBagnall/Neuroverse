"""Unit tests for `TaskStress` (`SAM40`) preparation helpers."""
from __future__ import annotations

import numpy as np
import pytest

from tools.prepare_sam40 import (
    SAM40_CANONICAL_32,
    SAM40_POINTS,
    SAM40_TRIAL_SAMPLES,
    SAM40_WINDOWS_PER_TRIAL,
    extract_sam40_trial_windows,
    parse_sam40_locs,
    parse_sam40_raw_filename,
)


def test_parse_sam40_locs_preserves_canonical_order_and_polar_coordinates():
    """`Coordinates.locs` lines map 1-to-1 onto the 32-channel array order and polar angles."""
    lines = [
        f'{idx + 1}\t{-10.0 * idx:.2f}\t{0.25 + 0.01 * idx:.5f}\t{name}'
        for idx, name in enumerate(SAM40_CANONICAL_32)
    ]
    parsed = parse_sam40_locs('\n'.join(lines) + '\n')
    assert len(parsed) == len(SAM40_CANONICAL_32)
    assert [entry['name'] for entry in parsed] == SAM40_CANONICAL_32
    assert parsed[0]['theta_degrees'] == pytest.approx(0.0)
    assert parsed[2]['name'] == 'Fp1'
    assert parsed[-1]['name'] == 'Fp2'

    swapped = list(lines)
    swapped[0], swapped[1] = swapped[1], swapped[0]
    with pytest.raises(ValueError, match='Non-contiguous'):
        parse_sam40_locs('\n'.join(swapped))


@pytest.mark.parametrize(
    ('filename', 'expected_pid', 'expected_label', 'expected_source_label', 'expected_trial'),
    [
        ('Relax_sub_1_trial1.mat', 'sub-01', '1', 'relax', 1),
        ('Stroop_sub_9_trial2.mat', 'sub-09', '2', 'stroop', 2),
        ('Arithmetic_sub_30_trial3.mat', 'sub-30', '3', 'arithmetic', 3),
        ('Mirror_image_sub_40_trial1.mat', 'sub-40', '4', 'mirror_image', 1),
    ],
)
def test_parse_sam40_raw_filename_encodes_tasks_and_zero_pads_subjects(
    filename: str,
    expected_pid: str,
    expected_label: str,
    expected_source_label: str,
    expected_trial: int,
):
    """Raw MAT filenames map deterministically to zero-padded subject IDs and encoded labels."""
    parsed = parse_sam40_raw_filename(filename)
    assert parsed['participant_id'] == expected_pid
    assert parsed['label'] == expected_label
    assert parsed['source_label'] == expected_source_label
    assert parsed['trial_number'] == expected_trial


def test_parse_sam40_raw_filename_rejects_invalid_task_or_subject():
    """Unrecognised task prefixes and out-of-range subject indices raise ValueError."""
    with pytest.raises(ValueError, match='Unrecognised'):
        parse_sam40_raw_filename('NBack_sub_1_trial1.mat')
    with pytest.raises(ValueError, match='Out-of-range subject'):
        parse_sam40_raw_filename('Relax_sub_41_trial1.mat')


def test_extract_sam40_trial_windows_slices_non_overlapping_segments():
    """A clean `(32, 3200)` trial yields 5 exact, non-overlapping `(32, 640)` windows."""
    n_channels = len(SAM40_CANONICAL_32)
    rng = np.random.default_rng(42)
    signal = rng.normal(loc=15.0, scale=20.0, size=(n_channels, SAM40_TRIAL_SAMPLES))
    seen: set[str] = set()

    wins, starts, dropped = extract_sam40_trial_windows(signal, seen_hashes=seen)
    expected_starts = [idx * SAM40_POINTS for idx in range(SAM40_WINDOWS_PER_TRIAL)]

    assert dropped == []
    assert starts == expected_starts
    assert len(wins) == SAM40_WINDOWS_PER_TRIAL
    assert len(seen) == SAM40_WINDOWS_PER_TRIAL
    for w_idx, win in enumerate(wins):
        s0 = w_idx * SAM40_POINTS
        assert win.shape == (n_channels, SAM40_POINTS)
        np.testing.assert_array_equal(win, signal[:, s0 : s0 + SAM40_POINTS])
