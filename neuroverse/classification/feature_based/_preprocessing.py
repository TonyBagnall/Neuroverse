"""NeuralBench preprocessing adapted to pre-cut EEG cases.

Shared by the NeuralBench feature pipelines and the deep learners. See the
class docstring for each step and how it differs from NeuralBench 0.4.0.
"""

# Copied verbatim from aeon-neuro snapshot aeon-neuro-fm-20261118 aeon_neuro/classification/experimental/_neuralbench.py, sha256 bddbd5aa8b88f179
# (identical up to line endings to aeon-neuro 2b13d5c, branch ajb/eeg-baselines, used on Hali); only this header and the imports differ.
# Reproduces the configuration used for the Neuroverse bake-off results.

from __future__ import annotations

__all__ = ["NeuralBenchPreprocessor"]

import numpy as np
from aeon.transformations.collection import BaseCollectionTransformer

# NeuralBench's EEG extractor settings (defaults/eeg/config.yaml).
_TARGET_SFREQ = 120.0
_NOTCH_FREQS = (50.0, 60.0)
_H_FREQ = 75.0
_CLAMP = 20.0
# NeuralBench caps notch harmonics at 300 Hz.
_MAX_NOTCH = 301.0
# NeuralBench's LogisticRegressionCV grid (baselines.py).
_LR_CS = tuple(10.0**k for k in range(-3, 4))


class NeuralBenchPreprocessor(BaseCollectionTransformer):
    """Preprocess EEG cases as NeuralBench does, adapted to pre-cut cases.

    Steps, in NeuralBench's order:

    1. remove each channel's mean in each case (in place of a 0.1 Hz high-pass);
    2. notch filter harmonics of ``notch_freqs``;
    3. low-pass at ``h_freq`` if it is below the output Nyquist frequency;
    4. resample to ``target_sfreq``;
    5. robust scale each channel (median and interquartile range);
    6. clamp to ``[-clamp, clamp]``.

    See the module docstring for why each step differs from NeuralBench.

    Parameters
    ----------
    sfreq : float
        Sampling frequency of the input in Hz. Required.
    target_sfreq : float or None, default=120.0
        Output sampling frequency. If None, the data is not resampled.
    demean : bool, default=True
        If True, remove each channel's mean in each case.
    notch_freqs : tuple of float, default=(50.0, 60.0)
        Base frequencies to notch, with their harmonics. Empty to skip.
    h_freq : float or None, default=75.0
        Low-pass cutoff in Hz, applied only below the output Nyquist frequency.
    scaling : {"train", "case", None}, default="train"
        ``"train"`` scales each channel by its median and interquartile range
        over the training cases. ``"case"`` uses each case's own statistics.
        None skips scaling.
    clamp : float or None, default=20.0
        Clamp the scaled data to this absolute value. None to skip.
    """

    _tags = {
        "X_inner_type": "numpy3D",
        "capability:multivariate": True,
        "fit_is_empty": False,
        "output_data_type": "Collection",
    }

    def __init__(
        self,
        sfreq: float | None = None,
        target_sfreq: float | None = _TARGET_SFREQ,
        demean: bool = True,
        notch_freqs: tuple = _NOTCH_FREQS,
        h_freq: float | None = _H_FREQ,
        scaling: str | None = "train",
        clamp: float | None = _CLAMP,
    ):
        self.sfreq = sfreq
        self.target_sfreq = target_sfreq
        self.demean = demean
        self.notch_freqs = notch_freqs
        self.h_freq = h_freq
        self.scaling = scaling
        self.clamp = clamp
        super().__init__()

    def _fit(self, X, y=None):
        self._fit_transform(X, y)
        return self

    def _fit_transform(self, X, y=None):
        self._check_params()
        X = self._filter_and_resample(X)
        if self.scaling == "train":
            # sklearn's RobustScaler statistics, one per channel
            pooled = np.moveaxis(X, 1, 0).reshape(X.shape[1], -1)
            q25, self.center_, q75 = np.percentile(pooled, [25, 50, 75], axis=1)
            scale = q75 - q25
            scale[scale == 0] = 1.0
            self.scale_ = scale
        return self._scale_and_clamp(X)

    def _transform(self, X, y=None):
        return self._scale_and_clamp(self._filter_and_resample(X))

    def _check_params(self):
        if self.sfreq is None or not self.sfreq > 0:
            raise ValueError(f"sfreq must be a positive number, got {self.sfreq!r}.")
        if self.target_sfreq is not None and not self.target_sfreq > 0:
            raise ValueError(
                f"target_sfreq must be positive or None, got {self.target_sfreq!r}."
            )
        if self.scaling not in ("train", "case", None):
            raise ValueError(
                f"scaling must be 'train', 'case' or None, got {self.scaling!r}."
            )

    @property
    def output_sfreq(self):
        """Sampling frequency of the transformed data."""
        return self.sfreq if self.target_sfreq is None else self.target_sfreq

    def _filter_and_resample(self, X):
        import mne
        from scipy.signal import filtfilt, iirnotch

        X = np.asarray(X, dtype=np.float64)
        if self.demean:
            X = X - X.mean(axis=2, keepdims=True)

        # frequencies above the output Nyquist frequency are removed by
        # resampling, so only notch and low-pass below it
        nyquist = min(self.sfreq, self.output_sfreq) / 2
        for base in self.notch_freqs:
            for freq in np.arange(base, min(nyquist, _MAX_NOTCH), base):
                b, a = iirnotch(freq, Q=30.0, fs=self.sfreq)
                X = filtfilt(b, a, X, axis=-1)

        if self.h_freq is not None and self.h_freq < nyquist:
            X = mne.filter.filter_data(
                X, self.sfreq, l_freq=None, h_freq=self.h_freq, verbose=False
            )

        if self.target_sfreq is not None and self.target_sfreq != self.sfreq:
            X = mne.filter.resample(
                X,
                up=float(self.target_sfreq),
                down=float(self.sfreq),
                axis=-1,
                verbose=False,
            )
        return X

    def _scale_and_clamp(self, X):
        if self.scaling == "train":
            X = (X - self.center_[None, :, None]) / self.scale_[None, :, None]
        elif self.scaling == "case":
            q25, median, q75 = np.percentile(X, [25, 50, 75], axis=2, keepdims=True)
            scale = q75 - q25
            scale[scale == 0] = 1.0
            X = (X - median) / scale
        if self.clamp is not None:
            X = np.clip(X, -self.clamp, self.clamp)
        return X

    @classmethod
    def _get_test_params(cls, parameter_set="default"):
        return [
            {"sfreq": 100.0},
            {"sfreq": 100.0, "target_sfreq": None, "scaling": "case", "clamp": None},
        ]
