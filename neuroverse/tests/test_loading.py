"""Source locking, case order and classifier integration."""

import os
from io import BytesIO
from pathlib import Path

import numpy as np
import pytest
from aeon import datasets as aeon_datasets
from aeon.datasets import load_from_ts_file

from neuroverse import load_eeg_classification, loading
from neuroverse.classification import eeg_info, get_classifier
from neuroverse.loading import (
    ProblemSplit,
    SourceProblem,
    _openneuro,
    _source,
    available_problems,
    load_problem,
    verify_archive,
)


@pytest.mark.parametrize("keep_train", [False, True])
def test_load_eeg_classification_caches_missing_splits(tmp_path, monkeypatch, keep_train):
    name = "ArithmeticDifficulty"
    root = tmp_path / "archive"
    train = ProblemSplit(np.array([[[1.0, 2.0]]]), np.array(["1"]), ("001",))
    test = ProblemSplit(np.array([[[3.0, 4.0]]]), np.array(["2"]), ("002",))
    problem = SourceProblem(
        name, train, test, 250, "uV", ("Cz",), 2, None, "", ("1", "2"), "test"
    )
    source = problem.save(tmp_path / "fixture")
    location = root
    if keep_train:
        root.mkdir()
        local_train = root / f"{name}_TRAIN.ts"
        local_train.write_bytes((source / local_train.name).read_bytes().replace(b"1.0,2.0", b"5.0,6.0"))
    calls = []
    aeon_calls = []
    aeon_load = aeon_datasets.load_classification

    def rebuild(requested, *, cache_dir):
        calls.append((requested, cache_dir))
        return problem

    def load_saved(requested, *, split, extract_path, **kwargs):
        folder = extract_path / requested
        assert (folder / f"{requested}_TRAIN.ts").is_file()
        assert (folder / f"{requested}_TEST.ts").is_file()
        aeon_calls.append(split)
        return aeon_load(requested, split=split, extract_path=extract_path, **kwargs)

    monkeypatch.setattr(loading, "load_problem", rebuild)
    monkeypatch.setattr(aeon_datasets, "load_classification", load_saved)
    for _ in range(2):
        trainx, trainy, testx, testy = load_eeg_classification(name, location)
        np.testing.assert_array_equal(trainx, [[[5.0, 6.0]]] if keep_train else train.X)
        np.testing.assert_array_equal(trainy, train.y)
        np.testing.assert_array_equal(testx, test.X)
        np.testing.assert_array_equal(testy, test.y)
    assert calls == [(name, root / ".sources")]
    assert aeon_calls == ["train", "test", "train", "test"]
    folder = root if keep_train else root / name
    assert (folder / f"{name}_id_TEST.txt").read_text().splitlines() == ["002"]


def test_load_eeg_classification_checks_local_files_before_source_registry(tmp_path, monkeypatch):
    name = "LocalOnly"
    folder = tmp_path / name
    folder.mkdir()
    contents = (
        f"@problemName {name}\n@timestamps false\n@univariate true\n"
        "@equalLength true\n@classLabel true 1\n@data\n1,2:1\n"
    )
    train = folder / f"{name}_TRAIN.ts"
    train.write_text(contents)
    with pytest.raises(FileNotFoundError, match="no source converter"):
        load_eeg_classification(name, tmp_path)
    (folder / f"{name}_TEST.ts").write_text(contents)
    monkeypatch.setenv("NEUROVERSE_DATA_PATH", str(tmp_path))
    trainx, _, testx, _ = load_eeg_classification(name, location="")
    np.testing.assert_array_equal(trainx, testx)
    assert not (tmp_path / ".sources").exists()


def test_source_download_checks_cached_and_new_bytes(tmp_path, monkeypatch):
    from hashlib import sha256

    contents = b"pinned recording"
    entry = {
        "name": "subject/eeg/source.mat",
        "url": "https://example.test/source.mat",
        "bytes": len(contents),
        "sha256": sha256(contents).hexdigest(),
    }
    monkeypatch.setattr(_source, "urlopen", lambda *args, **kwargs: BytesIO(contents))
    original = _source._verified_file(tmp_path, entry, download=True)
    assert _source._verified_file(tmp_path, entry, download=False) == original
    original.write_bytes(b"x" * len(contents))
    with pytest.raises(ValueError, match="checksum"):
        _source._verified_file(tmp_path, entry, download=False)
    monkeypatch.setattr(_source, "urlopen", lambda *args, **kwargs: BytesIO(b"truncated"))
    with pytest.raises(ValueError, match="checksum"):
        _source._verified_file(tmp_path, entry, download=True)
    assert list(original.parent.iterdir()) == [original]
    assert original.read_bytes() == b"x" * len(contents)


def test_rodrigues_conversion_and_archive_write(tmp_path, monkeypatch):
    from scipy import io

    info = eeg_info("RestingEyeState")
    channels = "Fp1 Fp2 Fc5 Fz Fc6 T7 Cz T8 P7 P3 Pz P4 P8 O1 Oz O2".split()
    header = ["Time", *channels, "EyesClosed", "EyesOpened"]
    signal = np.zeros((51200, 19))
    starts = np.arange(0, len(signal), 5120)
    signal[starts[::2], 17] = 1
    signal[starts[1::2], 18] = 1
    signal[:, 1] = np.arange(len(signal))

    def fake_loadmat(path, **kwargs):
        if path.name == "header.mat":
            return {"Header": np.asarray(header)}
        assert path.name != "subject_07.mat"
        return {"SIGNAL": signal}

    monkeypatch.setattr(io, "loadmat", fake_loadmat)
    requested = []
    monkeypatch.setattr(_source, "_verified_file", lambda cache, entry, **kw: requested.append(entry))
    assert "RestingEyeState" in available_problems()
    problem = load_problem("RestingEyeState", cache_dir=tmp_path)
    assert len(requested) == 20
    assert (problem.sfreq, problem.input_units, problem.ch_names, problem.n_timepoints) == (
        info.sfreq, info.input_units, info.ch_names, info.n_timepoints
    )
    assert problem.train.subject_ids[:11] == ("01",) * 10 + ("02",)
    assert problem.train.subject_ids[-1] == "15"
    assert problem.test.subject_ids[0] == "16"
    np.testing.assert_array_equal(problem.test.y, ["1", "2"] * 25)
    np.testing.assert_array_equal(problem.train.X[:10, 0, 0], starts)
    classifier = get_classifier("DE-LR", problem)
    assert classifier.sfreq == problem.sfreq

    folder = problem.save(tmp_path)
    X, y = load_from_ts_file(folder / "RestingEyeState_TEST.ts")
    np.testing.assert_array_equal(X, problem.test.X)
    np.testing.assert_array_equal(y, problem.test.y)
    assert (folder / "RestingEyeState_id_TEST.txt").read_text().split() == list(problem.test.subject_ids)
    differences = verify_archive(problem.name, folder)
    assert set(differences) == {"RestingEyeState_TRAIN.ts", "RestingEyeState_TEST.ts"}
    with pytest.raises(FileExistsError):
        problem.save(tmp_path)


@pytest.mark.parametrize(
    ("name", "dataset"),
    [
        ("RestingEyeState", "Rodrigues2017"),
        ("ArithmeticDifficulty", "ds007262"),
        ("NBackDifficulty", "ds007169"),
    ],
)
def test_rebuild_from_source(name, dataset, tmp_path):
    cache = os.environ.get("NEUROVERSE_SOURCE_CACHE")
    if cache is None or not (Path(cache) / dataset).is_dir():
        pytest.skip(f"Set NEUROVERSE_SOURCE_CACHE to the parent of a complete {dataset} cache")
    problem = load_problem(name, cache_dir=cache, download=False)
    assert verify_archive(problem.name, problem.save(tmp_path)) == {}


@pytest.mark.parametrize(
    ("task", "recorded_scale", "event_rows", "expected_points"),
    [
        (
            "arithmetic",
            1.0,
            "0.4\tarithmetic-Markers\t0.6-1.5\tn/a\tn/a\tn/a\n"
            "1.4\tarithmetic-Markers\tn/a\t0.6-1.5\tfalse\tn/a\n",
            1500,
        ),
        (
            "nback",
            1e6,
            "0.4\tn-backMarkers\tn/a\tn/a\tfalse\t2-back\n",
            375,
        ),
    ],
)
def test_hull_brainvision_recording(task, recorded_scale, event_rows, expected_points, tmp_path):
    stem = tmp_path / f"sub-001_task-{task}"
    names = [*(f"E{i}" for i in range(19)), "D1"]
    signal = np.arange(1600, dtype=np.float64) % 4
    recording = np.tile(signal[:, None] * recorded_scale, (1, 20)).astype("<f4")
    recording.tofile(tmp_path / f"{stem.name}_eeg.eeg")
    (tmp_path / f"{stem.name}_eeg.vhdr").write_text(
        "Brain Vision Data Exchange Header File Version 1.0\n"
        f"[Common Infos]\nDataFile={stem.name}_eeg.eeg\n"
        "DataFormat=BINARY\nDataOrientation=MULTIPLEXED\n"
        "NumberOfChannels=20\nSamplingInterval=4000\n"
        "[Binary Infos]\nBinaryFormat=IEEE_FLOAT_32\n[Channel Infos]\n"
        + "".join(f"Ch{i}={name},,1,uV\n" for i, name in enumerate(names, 1)),
        encoding="utf-8",
    )
    (tmp_path / f"{stem.name}_channels.tsv").write_text(
        "name\ttype\n" + "".join(f"{name}\tEEG\n" for name in names[:-1]) + "D1\tECG\n",
        encoding="utf-8",
    )
    (tmp_path / f"{stem.name}_events.tsv").write_text(
        "onset\tmarker_stream\tmarker\tdifficulty_range\tistutorial\ttrial_type\n" + event_rows,
        encoding="utf-8",
    )
    (tmp_path / f"{stem.name}_eeg.json").write_text('{"SamplingFrequency": 250}', encoding="utf-8")

    points, scale, trials, _ = _openneuro._TASKS[task]
    values, labels, channels = _openneuro._hull_recording(stem, points, scale, trials)

    assert values.shape == (1, 19, expected_points)
    assert channels == tuple(names[:-1])
    assert labels == (["1"] if task == "arithmetic" else ["2"])
    np.testing.assert_array_equal(values[0, 0], signal[100 : 100 + expected_points])
