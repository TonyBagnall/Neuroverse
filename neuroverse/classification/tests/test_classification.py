"""Tests for neuroverse.classification.

Fast checks run anywhere. The parity check against published results files runs only
where the results are available (``NEUROVERSE_RESULTS_PATH``); the torch classifiers
need braindecode.
"""

import os
from importlib.util import find_spec
from pathlib import Path

import numpy as np
import pytest

from neuroverse.classification import (
    PAPER_CLASSIFIERS,
    eeg_info,
    get_classifier,
    resolve_name,
)

HAS_BRAINDECODE = find_spec("braindecode") is not None
TORCH_FAMILIES = ("deep_learning", "foundation_models")


def test_sixteen_classifiers_four_per_family():
    families = [f for f, _ in PAPER_CLASSIFIERS.values()]
    assert len(families) == 16
    assert {f: families.count(f) for f in set(families)} == {
        "time_series": 4, "feature_based": 4, "deep_learning": 4, "foundation_models": 4,
    }


@pytest.mark.parametrize("alias,name", [
    ("TSLR-NB", "TS-LR"), ("HC2-noTDE-500-pc", "HC2"), ("LaBraM-FT-mid16", "LaBraM"),
    ("reve", "REVE"), ("mrhydra", "MR-Hydra"),
])
def test_resolve_name(alias, name):
    assert resolve_name(alias) == name


def test_eeg_info():
    info = eeg_info("ImaginedAnkleRest")
    assert info.sfreq == 250 and isinstance(info.sfreq, int)
    assert info.input_units == "uV" and info.duration == 4.0
    assert eeg_info("Alzheimers").input_units == "V"
    assert eeg_info("Alzheimers").duration > 16


@pytest.mark.parametrize("name", [n for n, (f, _) in PAPER_CLASSIFIERS.items()
                                  if f not in TORCH_FAMILIES])
def test_build_and_fit_cpu_classifiers(name):
    if name in ("TS-LR", "xDAWN-TS-LR", "CoSpectra-LR"):
        pytest.importorskip("mne")
        pytest.importorskip("pyriemann")
    rng = np.random.default_rng(0)
    X = rng.standard_normal((24, 4, 256))
    y = np.repeat(["a", "b"], 12)
    X[y == "b", 0] += np.sin(np.linspace(0, 40 * np.pi, 256))
    small = {
        "HC2": {"arsenal_params": {"n_kernels": 20, "n_estimators": 2},
                "drcif_params": {"n_estimators": 2, "n_intervals": 2, "att_subsample_size": 2},
                "stc_params": {"n_shapelet_samples": 20, "max_shapelets": 5, "batch_size": 10}},
        "Arsenal": {"n_kernels": 20, "n_estimators": 2},
        "STC": {"n_shapelet_samples": 20, "batch_size": 10, "max_shapelets": 5},
    }.get(name, {})
    clf = get_classifier(name, "ImaginedAnkleRest", **small)
    clf.fit(X, y)
    proba = clf.predict_proba(X)
    assert proba.shape == (24, 2)
    assert np.allclose(proba.sum(axis=1), 1)


@pytest.mark.skipif(not HAS_BRAINDECODE, reason="braindecode not installed")
@pytest.mark.parametrize("name", ["EEGNeX", "GCNsNet"])
def test_build_and_fit_deep(name):
    rng = np.random.default_rng(0)
    X = rng.standard_normal((16, 4, 500))
    y = np.repeat(["a", "b"], 8)
    clf = get_classifier(name, "ImaginedAnkleRest", n_epochs=1, batch_size=4,
                         train_groups=list(np.repeat(np.arange(8), 2)), device="cpu")
    clf.fit(X, y)
    assert clf.predict_proba(X).shape == (16, 2)


RESULTS = os.environ.get("NEUROVERSE_RESULTS_PATH")


@pytest.mark.skipif(RESULTS is None, reason="set NEUROVERSE_RESULTS_PATH to the published results")
@pytest.mark.parametrize("name", [n for n, (f, _) in PAPER_CLASSIFIERS.items()
                                  if n != "HC2" and (HAS_BRAINDECODE or f not in TORCH_FAMILIES)])
def test_parameters_match_published(name):
    """get_params of each classifier equals line 2 of the published results file."""
    from neuroverse.experiments.reproduce import _diff_params, _published_dir, _read_result, split_params

    problems = ["ImaginedAnkleRest", "Alzheimers", "FaceStimuli", "ChildhoodSeizures"]
    for problem in problems:
        ref = _published_dir(Path(RESULTS), name, problem)
        if ref is None:
            continue
        kwargs = {"weights_dir": os.environ.get("NEUROVERSE_WEIGHTS")} if name in ("REVE", "LUNA") else {}
        est = get_classifier(name, problem, **kwargs)
        assert not _diff_params(_read_result(ref)[0], split_params(str(est.get_params()))), (name, problem)
