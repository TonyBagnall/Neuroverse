"""Co-spectra and logistic regression: NeuralBench CoSpectraLogLR."""

# Copied verbatim from aeon-neuro snapshot aeon-neuro-fm-20261118 aeon_neuro/classification/experimental/_neuralbench.py, sha256 bddbd5aa8b88f179
# (identical up to line endings to aeon-neuro 2b13d5c, branch ajb/eeg-baselines, used on Hali); only this header and the imports differ.
# Reproduces the configuration used for the Neuroverse bake-off results.

from __future__ import annotations

__all__ = ["NeuralBenchCoSpectraLRClassifier"]

import numpy as np
from sklearn.base import BaseEstimator, TransformerMixin

from neuroverse.classification.feature_based._preprocessing import (
    _LR_CS,
    NeuralBenchPreprocessor,
)
from neuroverse.classification.feature_based._tangent_space import (
    NeuralBenchTSLRClassifier,
)


class _UpperTriLog1p(BaseEstimator, TransformerMixin):
    """Flatten (n_cases, C, C, F) co-spectra to upper triangles per frequency.

    Diagonal entries (power) get ``log1p`` after clipping at 0; off-diagonal
    entries (real cross-spectra, which can be negative) are kept as they are.
    As NeuralBench's ``_UpperTriLog1p``.
    """

    def fit(self, X, y=None):
        return self

    def transform(self, X):
        n, c, _, f = X.shape
        iu, ju = np.triu_indices(c)
        feats = X[:, iu, ju, :].astype(np.float64, copy=True)
        diag = iu == ju
        feats[:, diag, :] = np.log1p(np.clip(feats[:, diag, :], 0.0, None))
        return feats.reshape(n, -1)


class _CappedCoSpectra(BaseEstimator, TransformerMixin):
    """pyriemann ``CoSpectra`` with the window capped at the case length."""

    def __init__(self, window=128, overlap=0.75, fmin=None, fmax=None, fs=None):
        self.window = window
        self.overlap = overlap
        self.fmin = fmin
        self.fmax = fmax
        self.fs = fs

    def fit(self, X, y=None):
        n_timepoints = max(X.shape[-1], 2)
        self.window_ = int(min(self.window, 2 ** int(np.log2(n_timepoints))))
        return self

    def transform(self, X):
        from pyriemann.estimation import CoSpectra

        return CoSpectra(
            window=self.window_,
            overlap=self.overlap,
            fmin=self.fmin,
            fmax=self.fmax,
            fs=self.fs,
        ).transform(X)


class NeuralBenchCoSpectraLRClassifier(NeuralBenchTSLRClassifier):
    """Co-spectra and logistic regression, as NeuralBench's CoSpectraLogLR.

    The pipeline is ``CoSpectra(window=128, overlap=0.75, 2-40 Hz) -> upper
    triangle per frequency, log1p on the power terms -> StandardScaler ->
    LogisticRegressionCV``, on data preprocessed as for
    ``NeuralBenchTSLRClassifier`` (so at 120 Hz by default). It follows
    NeuralBench's ``CoSpectraLogLR`` (``neuralbench/baselines.py``), its
    spectral baseline for steady-state problems. There is no tangent space
    step.

    Unlike NeuralBench, the Welch window is capped at the largest power of two
    that fits in a case, because pyriemann's ``CoSpectra`` returns NaN when the
    window is longer than the case.

    Parameters
    ----------
    sfreq : float
        Sampling frequency of the input in Hz. Always required: it maps FFT
        bins to frequencies when ``preprocess`` is False.
    preprocess : bool, default=True
        If True, apply ``NeuralBenchPreprocessor`` (without clamping) first.
    window : int, default=128
        Welch window length in samples (at the preprocessed sampling rate).
    overlap : float, default=0.75
        Fractional overlap between Welch windows.
    fmin, fmax : float or None, default=2.0 and 40.0
        Frequencies outside ``[fmin, fmax]`` Hz are dropped.
    Cs : tuple of float, default=(1e-3, 1e-2, 1e-1, 1, 10, 100, 1000)
        Inverse regularisation strengths searched by ``LogisticRegressionCV``.
    cv : int, default=5
        Number of stratified folds used to choose ``C``.
    min_trial_variance : float, default=1e-8
        Training cases with variance at or below this value are dropped.
    n_jobs : int, default=1
        Number of jobs for ``LogisticRegressionCV``.
    random_state : int or None, default=None
        Seed for breaking ties between equally probable classes in predict.
    """

    def __init__(
        self,
        sfreq: float | None = None,
        preprocess: bool = True,
        window: int = 128,
        overlap: float = 0.75,
        fmin: float | None = 2.0,
        fmax: float | None = 40.0,
        Cs: tuple = _LR_CS,
        cv: int = 5,
        min_trial_variance: float = 1e-8,
        n_jobs: int = 1,
        random_state: int | None = None,
    ):
        self.window = window
        self.overlap = overlap
        self.fmin = fmin
        self.fmax = fmax
        super().__init__(
            sfreq=sfreq,
            preprocess=preprocess,
            Cs=Cs,
            cv=cv,
            min_trial_variance=min_trial_variance,
            n_jobs=n_jobs,
            random_state=random_state,
        )

    def _fit(self, X, y):
        if self.sfreq is None or not self.sfreq > 0:
            raise ValueError(f"sfreq must be a positive number, got {self.sfreq!r}.")
        if self.preprocess:
            self.fs_ = float(NeuralBenchPreprocessor(sfreq=self.sfreq).output_sfreq)
        else:
            self.fs_ = float(self.sfreq)
        return super()._fit(X, y)

    def _build_pipeline(self, metric):
        # the metric fallback in fit never applies: there is no tangent space
        from sklearn.pipeline import make_pipeline
        from sklearn.preprocessing import StandardScaler

        return make_pipeline(
            _CappedCoSpectra(
                window=self.window,
                overlap=self.overlap,
                fmin=self.fmin,
                fmax=self.fmax,
                fs=self.fs_,
            ),
            _UpperTriLog1p(),
            StandardScaler(),
            self._lr_head(),
        )

    @classmethod
    def _get_test_params(cls, parameter_set="default"):
        return [
            {"sfreq": 100.0, "window": 16, "Cs": (0.1, 1.0), "cv": 2},
            {"sfreq": 100.0, "preprocess": False, "window": 8, "Cs": (1.0,), "cv": 2},
        ]
