"""BrainVision decoding and event rules from the archive preparations."""

import configparser
from pathlib import Path

import numpy as np

ARITHMETIC_LABELS = {
    '0.6-1.5': ('1', '0.6_to_1.5'),
    '1.5-2.4': ('2', '1.5_to_2.4'),
    '2.4-3.3': ('3', '2.4_to_3.3'),
    '3.3-4.2': ('4', '3.3_to_4.2'),
    '4.2-5.1': ('5', '4.2_to_5.1'),
    '5.1-6.0': ('6', '5.1_to_6.0'),
    '6.0-6.9': ('7', '6.0_to_6.9'),
}
NBACK_LABELS = {
    '1-back': ('1', '1_back'),
    '2-back': ('2', '2_back'),
    '3-back': ('3', '3_back'),
    '4-back': ('4', '4_back'),
}


def decode_brainvision(vhdr_path: Path) -> tuple[np.ndarray, dict]:
    """Decode BrainVision .vhdr/.eeg (MULTIPLEXED or VECTORIZED) in float64 microvolts."""
    text = Path(vhdr_path).read_text(encoding='utf-8-sig')
    ini_body = text[text.index('[Common Infos]') :].split('\n[Comment]')[0]
    config = configparser.ConfigParser(interpolation=None)
    config.optionxform = str
    config.read_string(ini_body)
    common = config['Common Infos']
    binary = config['Binary Infos']
    if common.get('DataFormat') != 'BINARY' or binary.get('UseBigEndianOrder', 'NO') != 'NO':
        raise ValueError(f'Unreviewed BrainVision DataFormat or endianness in {vhdr_path}')
    orientation = common.get('DataOrientation', '')
    if orientation not in {'MULTIPLEXED', 'VECTORIZED'}:
        raise ValueError(f'Unreviewed BrainVision DataOrientation {orientation} in {vhdr_path}')
    bfmt = binary.get('BinaryFormat', '')
    if bfmt == 'IEEE_FLOAT_32':
        dtype = '<f4'
        itemsize = 4
    elif bfmt == 'INT_16':
        dtype = '<i2'
        itemsize = 2
    else:
        raise ValueError(f'Unreviewed BrainVision BinaryFormat {bfmt} in {vhdr_path}')
    n_channels = int(common['NumberOfChannels'])
    hz = 1e6 / float(common['SamplingInterval'])
    names = []
    resolutions = []
    units = []
    for i in range(n_channels):
        fields = config['Channel Infos'][f'Ch{i + 1}'].split(',')
        names.append(fields[0])
        res = fields[2].strip() if len(fields) > 2 else ''
        unit = fields[3].strip() if len(fields) > 3 else ''
        resolutions.append(float(res) if res else 1.0)
        units.append(unit)
    data_file = Path(vhdr_path).parent / common['DataFile']
    if data_file.resolve().parent != Path(vhdr_path).parent.resolve():
        raise ValueError(f'Unsafe BrainVision DataFile pointer in {vhdr_path}')
    total_bytes = data_file.stat().st_size
    if total_bytes % (n_channels * itemsize) != 0:
        raise ValueError(f'BrainVision byte size not divisible by channel frame in {data_file}')
    n_samples = total_bytes // (n_channels * itemsize)
    if 'DataPoints' in common and int(common['DataPoints']) != n_samples:
        raise ValueError(f'BrainVision DataPoints mismatch in {vhdr_path}')
    mm = np.memmap(data_file, dtype=dtype, mode='r')
    if orientation == 'MULTIPLEXED':
        arr = np.asarray(mm.reshape(n_samples, n_channels).T, dtype='<f8')
    else:
        arr = np.asarray(mm.reshape(n_channels, n_samples), dtype='<f8')
    del mm
    scale = np.asarray(resolutions, dtype='<f8')[:, None]
    return arr * scale, dict(
        native_channel_names=names,
        native_resolutions=resolutions,
        native_declared_units=units,
        native_sampling_frequency_hz=hz,
        native_samples=n_samples,
        native_channels=n_channels,
        native_orientation=orientation,
        native_binary_format=bfmt,
        native_data_file=data_file.name,
    )


def arithmetic_trials(events: list[dict], hz: float, points: int, n_samples: int) -> list[dict]:
    """Extract 6.0 s stimulus-locked non-tutorial arithmetic epochs from ds007262."""
    task_events = [r for r in events if r.get('marker_stream') == 'arithmetic-Markers']
    retained = []
    for idx, row in enumerate(task_events):
        diff = row.get('difficulty_range', 'n/a')
        if diff == 'n/a' or row.get('istutorial', '').strip().lower() != 'false':
            continue
        if diff not in ARITHMETIC_LABELS:
            raise ValueError(f'Unrecognised arithmetic difficulty range: {diff}')
        if idx == 0:
            raise ValueError('Outcome arithmetic marker lacks preceding stimulus marker')
        stim_row = task_events[idx - 1]
        if stim_row.get('marker', '').strip() != diff:
            raise ValueError(f'Stimulus/outcome marker mismatch: {stim_row} vs {row}')
        onset_stim = float(stim_row['onset'])
        onset_resp = float(row['onset'])
        if onset_resp < onset_stim:
            raise ValueError('Negative response latency in arithmetic events')
        if idx + 1 < len(task_events) and task_events[idx + 1].get('trial_type') != 'finished_arithmetic':
            next_onset = float(task_events[idx + 1]['onset'])
            if onset_stim + points / hz > next_onset + 1e-6:
                raise ValueError('Arithmetic 6.0 s epoch overlaps next trial stimulus')
        start = int(round(onset_stim * hz))
        end = start + points
        if start < 0 or end > n_samples:
            raise ValueError('Arithmetic epoch out of continuous recording bounds')
        code, desc = ARITHMETIC_LABELS[diff]
        retained.append(
            dict(
                start_sample=start,
                end_sample=end,
                onset_stim=onset_stim,
                onset_resp=onset_resp,
                response_time=onset_resp - onset_stim,
                difficulty_range=diff,
                outcome=row.get('outcome', ''),
                response_accuracy=row.get('response_accuracy', ''),
                label=code,
                label_name=desc,
            )
        )
    if not retained:
        raise ValueError('No valid non-tutorial arithmetic epochs extracted')
    return retained


def nback_trials(events: list[dict], hz: float, points: int, n_samples: int) -> list[dict]:
    """Extract 1.5 s non-tutorial post-stimulus n-back epochs from ds007169."""
    trials = [
        r
        for r in events
        if r.get('marker_stream') == 'n-backMarkers'
        and r.get('istutorial', '').strip().lower() == 'false'
        and r.get('trial_type') in NBACK_LABELS
    ]
    if not trials:
        raise ValueError('No non-tutorial n-back trials found')
    retained = []
    prev_end = -1
    for row in trials:
        onset = float(row['onset'])
        start = int(round(onset * hz))
        end = start + points
        if start < prev_end:
            raise ValueError(f'Overlapping n-back epochs: {start} < {prev_end}')
        if start < 0 or end > n_samples:
            raise ValueError('N-back epoch exceeds recording bounds')
        prev_end = end
        ttype = row['trial_type']
        code, desc = NBACK_LABELS[ttype]
        retained.append(
            dict(
                start_sample=start,
                end_sample=end,
                onset=onset,
                trial_type=ttype,
                nback_level=row.get('nback_level', ''),
                matched=row.get('matched', ''),
                key_press=row.get('key_press', ''),
                outcome=row.get('outcome', ''),
                response_accuracy=row.get('response_accuracy', ''),
                label=code,
                label_name=desc,
            )
        )
    return retained
