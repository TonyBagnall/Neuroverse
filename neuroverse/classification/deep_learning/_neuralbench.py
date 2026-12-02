"""Braindecode networks trained from scratch with NeuralBench's recipe."""

# Copied verbatim from aeon-neuro snapshot aeon-neuro-fm-20261118 aeon_neuro/classification/experimental/_neuralbench.py, sha256 bddbd5aa8b88f179
# (identical up to line endings to aeon-neuro 2b13d5c, branch ajb/eeg-baselines, used on Hali); only this header and the imports differ.
# Reproduces the configuration used for the Neuroverse bake-off results.

from __future__ import annotations

__all__ = ["NEURALBENCH_MIN_TIMEPOINTS", "NeuralBenchDeepClassifier"]

import numpy as np
from aeon.classification import BaseClassifier

from neuroverse.classification.feature_based._preprocessing import (
    NeuralBenchPreprocessor,
)


# Minimum series length at 120 Hz of the braindecode models NeuralBench trains
# from scratch, with braindecode's default settings. Shorter cases are padded.
NEURALBENCH_MIN_TIMEPOINTS = {
    "CTNet": 64,
    "Deep4Net": 8,
    "EEGConformer": 99,
    "EEGNet": 27,
    "ShallowFBCSPNet": 99,
}


class NeuralBenchDeepClassifier(BaseClassifier):
    """A braindecode model trained from scratch with NeuralBench's recipe.

    The data is preprocessed with ``NeuralBenchPreprocessor`` (120 Hz, robust
    scaling, clamping at 20), then the braindecode model named by ``model`` is
    built with braindecode's default settings, as NeuralBench does, and trained
    through ``BraindecodeClassifier`` with NeuralBench's settings:

    - AdamW, learning rate 1e-4, weight decay 0.05;
    - one-cycle schedule with 10% warmup and cosine annealing, stepped per
      batch;
    - gradient norm clipping at 1.0 and batch size 64;
    - up to 40 epochs, with early stopping on validation balanced accuracy
      (patience 5), keeping the best epoch;
    - cross-entropy with balanced class weights and label smoothing 0.1.

    NeuralBench trains eight task-specific models this way. The five in
    braindecode are ``"CTNet"``, ``"Deep4Net"`` (aeon-neuro's
    ``DeepConvNetClassifier``), ``"EEGConformer"``, ``"EEGNet"`` and
    ``"ShallowFBCSPNet"``. Cases shorter than these models' minimum length
    (``NEURALBENCH_MIN_TIMEPOINTS``) are zero padded at the end after scaling.

    See the module docstring for why this set-up is used and how it differs from
    NeuralBench. Pass subject IDs as ``train_groups`` so the validation split
    is by subject, as in NeuralBench; without them it is by case.

    Parameters
    ----------
    model : str, default="CTNet"
        Name of a braindecode model.
    sfreq : float
        Sampling frequency of the input in Hz. Required.
    n_epochs : int, default=40
        Maximum number of epochs.
    early_stopping_patience : int, default=5
        Epochs without improvement in validation balanced accuracy before
        stopping.
    validation_size : float, default=0.25
        Fraction of training subjects (or, without ``train_groups``, training
        cases) held out for early stopping.
    train_groups : array-like or None, default=None
        Subject ID of each training case, in the order passed to ``fit``. If
        given, whole subjects are held out for validation. If None, or if
        there is only one subject, cases are held out at random. Set it for
        each training set; it is not used in predict.
    batch_size : int, default=64
        Mini-batch size.
    lr : float, default=1e-4
        Peak learning rate.
    weight_decay : float, default=0.05
        AdamW weight decay.
    model_params : dict or None, default=None
        Extra keyword arguments for the braindecode model.
    device : str or None, default=None
        Torch device. If None, uses CUDA when available.
    verbose : bool, default=False
        If True, print training progress.
    random_state : int or None, default=None
        Random seed.
    """

    _tags = {
        "X_inner_type": "numpy3D",
        "capability:multivariate": True,
        "algorithm_type": "deeplearning",
        "non_deterministic": True,
        "python_dependencies": ["braindecode", "torch"],
    }

    def __init__(
        self,
        model: str = "CTNet",
        sfreq: float | None = None,
        n_epochs: int = 40,
        early_stopping_patience: int = 5,
        validation_size: float = 0.25,
        train_groups=None,
        batch_size: int = 64,
        lr: float = 1e-4,
        weight_decay: float = 0.05,
        model_params: dict | None = None,
        device: str | None = None,
        verbose: bool = False,
        random_state: int | None = None,
    ):
        self.model = model
        self.sfreq = sfreq
        self.n_epochs = n_epochs
        self.early_stopping_patience = early_stopping_patience
        self.validation_size = validation_size
        self.train_groups = train_groups
        self.batch_size = batch_size
        self.lr = lr
        self.weight_decay = weight_decay
        self.model_params = model_params
        self.device = device
        self.verbose = verbose
        self.random_state = random_state
        super().__init__()

    def _fit(self, X, y):
        from neuroverse.classification.deep_learning._braindecode import (
            BraindecodeClassifier,
        )

        self.preprocessor_ = NeuralBenchPreprocessor(sfreq=self.sfreq)
        X = self._pad(self.preprocessor_.fit_transform(X))
        self.classifier_ = BraindecodeClassifier(
            model=self.model,
            model_params=self.model_params,
            sfreq=self.preprocessor_.output_sfreq,
            batch_size=self.batch_size,
            n_epochs=self.n_epochs,
            lr=self.lr,
            optimizer="adamw",
            weight_decay=self.weight_decay,
            device=self.device,
            verbose=self.verbose,
            random_state=self.random_state,
            lr_scheduler="onecycle",
            gradient_clip=1.0,
            class_weight="balanced",
            label_smoothing=0.1,
            validation_size=self.validation_size,
            early_stopping_patience=self.early_stopping_patience,
            train_groups=self.train_groups,
        )
        self.classifier_.fit(X, y)
        return self

    def _predict_proba(self, X):
        X = self._pad(self.preprocessor_.transform(X))
        return self.classifier_.predict_proba(X)

    def _predict(self, X):
        X = self._pad(self.preprocessor_.transform(X))
        return self.classifier_.predict(X)

    def _pad(self, X):
        """Zero pad cases shorter than the model's minimum length at the end."""
        short = NEURALBENCH_MIN_TIMEPOINTS.get(self.model, 0) - X.shape[2]
        if short > 0:
            X = np.pad(X, ((0, 0), (0, 0), (0, short)))
        return X

    @classmethod
    def _get_test_params(cls, parameter_set="default"):
        small = {
            "sfreq": 100.0,
            "n_epochs": 2,
            "early_stopping_patience": 1,
            "validation_size": 0.3,
            "batch_size": 4,
            "random_state": 0,
        }
        return [
            {
                "model": "EEGNet",
                "model_params": {"F1": 4, "D": 1, "kernel_length": 8},
                **small,
            },
            {
                "model": "ShallowFBCSPNet",
                "model_params": {"n_filters_time": 4, "n_filters_spat": 4},
                **small,
            },
        ]
