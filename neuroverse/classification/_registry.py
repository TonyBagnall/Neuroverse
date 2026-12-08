"""The 16 bake-off classifiers, configured as in the experiments.

``get_classifier(name, problem)`` returns an unfitted classifier with the settings
used to produce the Neuroverse results for ``problem``: the fixed settings of the
paper configuration, plus the problem's sampling rate, amplitude units, channel
names and training subject IDs where the classifier needs them. Settings recorded
in the results files (line 2 of each ``testResample0.csv``) can be compared with
the reproduction CLI. Historical HC2 results are assembled from component
files, while the estimator returned here fits the components in memory.

Pretrained foundation-model weights are not distributed with Neuroverse. Pass
``weights_dir`` (or set ``NEUROVERSE_WEIGHTS``) to a directory holding the
Hugging Face snapshots used in the experiments:

==============================  ==========================================  ============
folder                          Hugging Face repository                     revision
==============================  ==========================================  ============
braindecode--labram-pretrained  braindecode/labram-pretrained               c644177b77f7
braindecode--cbramod-pretrained braindecode/cbramod-pretrained              20102c9bf86f
brain-bzh--reve-base            brain-bzh/reve-base (+ reve_positions.json) 33841986f6cc
PulpBio--LUNA                   PulpBio/LUNA (LUNA_base.bin)                999c1af0fd6f
==============================  ==========================================  ============

Without ``weights_dir``, LaBraM and CBraMod download from the Hugging Face Hub;
REVE and LUNA need local files.
"""

from __future__ import annotations

__all__ = ["PAPER_CLASSIFIERS", "RESULTS_NAMES", "get_classifier", "resolve_name"]

import os
from pathlib import Path

from neuroverse.classification._eeg_info import EEGInfo, eeg_info, train_groups
from neuroverse.loading import SourceProblem

#: name -> (sub-package, results directory name in tsml-eval / Neuroverse results)
PAPER_CLASSIFIERS: dict[str, tuple[str, str]] = {
    "HC2": ("time_series", "HC2-noTDE-500-pc"),
    "Arsenal": ("time_series", "Arsenal"),
    "STC": ("time_series", "STC-aeon"),
    "MR-Hydra": ("time_series", "MRHydra"),
    "CoSpectra-LR": ("feature_based", "CoSpectraLR-NB"),
    "TS-LR": ("feature_based", "TSLR-NB"),
    "xDAWN-TS-LR": ("feature_based", "XdawnTSLR-NB"),
    "DE-LR": ("feature_based", "DE-LR"),
    "EEGNeX": ("deep_learning", "EEGNeX-NB"),
    "TMSANet": ("deep_learning", "TMSANet-NB"),
    "TCFormer": ("deep_learning", "TCFormer-NB"),
    "GCNsNet": ("deep_learning", "GCNsNet-NB"),
    "LaBraM": ("foundation_models", "LaBraM-FT"),
    "CBraMod": ("foundation_models", "CBraMod-FT"),
    "REVE": ("foundation_models", "REVE-FT"),
    "LUNA": ("foundation_models", "LUNA-FT"),
}
#: results directory name -> paper name
RESULTS_NAMES = {v[1]: k for k, v in PAPER_CLASSIFIERS.items()}
RESULTS_NAMES["LaBraM-FT-mid16"] = "LaBraM"
RESULTS_NAMES["HC2-noTDE-500-pc"] = "HC2"

_WEIGHTS = {
    "LaBraM": "braindecode--labram-pretrained",
    "CBraMod": "braindecode--cbramod-pretrained",
    "REVE": "brain-bzh--reve-base/pytorch_model.bin",
    "LUNA": "PulpBio--LUNA/LUNA_base.bin",
}
_LABRAM_MAX_SECONDS = 16.0


def resolve_name(name: str) -> str:
    """Return the paper name for a paper name or a results directory name."""
    if name in PAPER_CLASSIFIERS:
        return name
    if name in RESULTS_NAMES:
        return RESULTS_NAMES[name]
    folded = {k.casefold().replace("-", ""): k for k in PAPER_CLASSIFIERS}
    key = name.casefold().replace("-", "")
    if key in folded:
        return folded[key]
    raise ValueError(f"Unknown classifier {name!r}; one of {sorted(PAPER_CLASSIFIERS)}.")


def _weights(name, weights_dir):
    root = weights_dir or os.environ.get("NEUROVERSE_WEIGHTS")
    if root is None:
        if name in ("REVE", "LUNA"):
            raise ValueError(f"{name} needs local weights: pass weights_dir or set NEUROVERSE_WEIGHTS.")
        return None
    path = Path(root).expanduser() / _WEIGHTS[name]
    if not path.exists():
        raise FileNotFoundError(f"No {name} weights at {path}.")
    return str(path)


def get_classifier(
    name: str,
    problem: str | SourceProblem | None = None,
    data_path: str | os.PathLike | None = None,
    weights_dir: str | os.PathLike | None = None,
    random_state: int | None = 0,
    n_jobs: int = 1,
    device: str | None = None,
    **overrides,
):
    """Return an unfitted bake-off classifier configured for ``problem``.

    Parameters
    ----------
    name : str
        A key of ``PAPER_CLASSIFIERS`` (e.g. ``"TS-LR"``) or its results directory
        name (e.g. ``"TSLR-NB"``).
    problem : str, SourceProblem or None
        Neuroverse problem name or a problem built by ``load_problem``. EEG
        classifiers require problem metadata. A SourceProblem supplies the
        sampling rate, channel names, units and subject IDs from conversion.
    data_path : path or None
        Directory holding the problems, for the ``_id_TRAIN.txt`` subject IDs.
        Defaults to ``$NEUROVERSE_DATA_PATH`` or ``D:/Data/EEG``.
    weights_dir : path or None
        Directory of pretrained foundation-model weights (see module docstring).
    random_state : int or None, default=0
        Seed. The results used 0.
    n_jobs : int, default=1
        Threads, for the classifiers that take ``n_jobs``.
    device : str or None
        Torch device for the networks; None uses CUDA when available.
    **overrides
        Any other constructor parameter, applied last.
    """
    name = resolve_name(name)
    family = PAPER_CLASSIFIERS[name][0]
    info = None
    if family != "time_series":
        if isinstance(problem, SourceProblem):
            info = EEGInfo(
                problem.name, problem.sfreq, problem.input_units,
                problem.ch_names, problem.n_timepoints,
            )
        elif problem is None:
            raise ValueError(f"{name} needs the problem name for its EEG metadata.")
        else:
            info = eeg_info(problem)

    if family == "time_series":
        from neuroverse.classification import time_series as ts

        kwargs = {"random_state": random_state, "n_jobs": n_jobs}
        if name == "HC2":
            est = ts.HC2
        elif name == "Arsenal":
            est, kwargs = ts.Arsenal, {
                **kwargs, "n_kernels": 2000, "n_estimators": 25, "time_limit_in_minutes": 0,
            }
        elif name == "STC":
            problem_name = problem.name if isinstance(problem, SourceProblem) else problem
            est, kwargs = ts.STC, {
                **kwargs,
                "n_shapelet_samples": 10000,
                "batch_size": 100,
                "time_limit_in_minutes": 2100 if problem_name == "ImaginedHandMusicTempo" else 0,
            }
        else:
            est, kwargs = ts.MRHydra, {**kwargs, "n_kernels": 8, "n_groups": 64}
        return est(**{**kwargs, **overrides})

    if family == "feature_based":
        from neuroverse.classification import feature_based as fb

        if name == "DE-LR":
            return fb.DifferentialEntropyClassifier(
                **{"sfreq": info.sfreq, "random_state": random_state, **overrides}
            )
        est = {
            "CoSpectra-LR": fb.NeuralBenchCoSpectraLRClassifier,
            "TS-LR": fb.NeuralBenchTSLRClassifier,
            "xDAWN-TS-LR": fb.NeuralBenchXdawnTSLRClassifier,
        }[name]
        return est(**{"sfreq": info.sfreq, "random_state": random_state, "n_jobs": n_jobs, **overrides})

    groups = (
        list(problem.train.subject_ids)
        if isinstance(problem, SourceProblem)
        else train_groups(problem, data_path)
    )
    if family == "deep_learning":
        from neuroverse.classification.deep_learning import NeuralBenchDeepClassifier

        return NeuralBenchDeepClassifier(
            **{
                "model": name,
                "sfreq": info.sfreq,
                "train_groups": groups,
                "device": device,
                "random_state": random_state,
                **overrides,
            }
        )

    from neuroverse.classification import foundation_models as fm

    pretrained = overrides.get("pretrained", True)
    kwargs = {
        "sfreq": info.sfreq,
        "input_units": info.input_units,
        "train_groups": groups,
        "weights_path": _weights(name, weights_dir) if pretrained else None,
        "device": device,
        "random_state": random_state,
    }
    if name == "CBraMod":
        return fm.CBraModFineTuneClassifier(**{**kwargs, **overrides})
    kwargs["ch_names"] = list(info.ch_names) if info.ch_names else None
    if name == "LaBraM":
        long = info.duration is not None and info.duration > _LABRAM_MAX_SECONDS
        est = fm.LabramMiddleCropFineTuneClassifier if long else fm.LabramFineTuneClassifier
        return est(**{**kwargs, **overrides})
    if name == "REVE":
        positions_root = weights_dir or os.environ.get("NEUROVERSE_WEIGHTS")
        positions = (
            Path(positions_root).expanduser() / "brain-bzh--reve-base" / "reve_positions.json"
            if positions_root else None
        )
        return fm.REVEFineTuneClassifier(
            **{**kwargs, "batch_size": 8, "positions_path": str(positions) if positions else None,
               **overrides}
        )
    return fm.LUNAFineTuneClassifier(**{**kwargs, "variant": "base", **overrides})
