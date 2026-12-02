"""Classifiers of the Neuroverse bake-off, configured as in the experiments.

Four sub-packages, one per family in the paper:

- ``time_series``: general-purpose time series classifiers (HC2 without TDE,
  Arsenal, STC, MR-Hydra).
- ``feature_based``: conventional EEG pipelines (TS-LR, xDAWN-TS-LR,
  CoSpectra-LR, DE-LR) and NeuralBench's preprocessing.
- ``deep_learning``: braindecode networks trained from scratch with NeuralBench's
  recipe (EEGNeX, TMSANet, TCFormer, GCNsNet).
- ``foundation_models``: fine-tuned LaBraM, CBraMod, REVE and LUNA.

``get_classifier(name, problem)`` returns any of the 16 with the settings used for
the published results. The EEG-specific code is copied from the exact versions that
produced the results (aeon-neuro branch ajb/eeg-baselines and the
aeon-neuro-fm-20261118 snapshot), with only imports changed; each module names its
source and the source file's sha256.
"""

from neuroverse.classification._eeg_info import EEGInfo, eeg_info, train_groups
from neuroverse.classification._registry import (
    PAPER_CLASSIFIERS,
    RESULTS_NAMES,
    get_classifier,
    resolve_name,
)

__all__ = [
    "PAPER_CLASSIFIERS",
    "RESULTS_NAMES",
    "EEGInfo",
    "eeg_info",
    "get_classifier",
    "resolve_name",
    "train_groups",
]
