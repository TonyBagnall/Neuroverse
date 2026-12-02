"""Source locking, case order and classifier integration."""

import os
from io import BytesIO

import numpy as np
import pytest
from aeon.datasets import load_from_ts_file

from neuroverse.classification import eeg_info, get_classifier
from neuroverse.loading import available_problems, load_problem, verify_archive
from neuroverse.loading import _zenodo


def test_source_download_checks_cached_and_new_bytes(tmp_path, monkeypatch):
    from hashlib import sha256

    contents = b"pinned recording"
    entry = {
        "name": "source.mat",
        "url": "https://example.test/source.mat",
        "bytes": len(contents),
        "sha256": sha256(contents).hexdigest(),
    }
    monkeypatch.setattr(_zenodo, "urlopen", lambda *args, **kwargs: BytesIO(contents))
    original = _zenodo._verified_file(tmp_path, entry, download=True)
    assert _zenodo._verified_file(tmp_path, entry, download=False) == original
    original.write_bytes(b"x" * len(contents))
    with pytest.raises(ValueError, match="checksum"):
        _zenodo._verified_file(tmp_path, entry, download=False)
    monkeypatch.setattr(_zenodo, "urlopen", lambda *args, **kwargs: BytesIO(b"truncated"))
    with pytest.raises(ValueError, match="checksum"):
        _zenodo._verified_file(tmp_path, entry, download=True)
    assert list(tmp_path.iterdir()) == [original]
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
    monkeypatch.setattr(_zenodo, "_verified_file", lambda cache, entry, **kw: requested.append(entry))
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


def test_rebuild_rodrigues_from_source(tmp_path):
    cache = os.environ.get("NEUROVERSE_SOURCE_CACHE")
    if cache is None:
        pytest.skip("Set NEUROVERSE_SOURCE_CACHE to a verified Rodrigues2017 source cache")
    problem = load_problem("RestingEyeState", cache_dir=cache, download=False)
    assert verify_archive(problem.name, problem.save(tmp_path)) == {}
