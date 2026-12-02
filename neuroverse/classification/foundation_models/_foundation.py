"""Fine-tuned EEG foundation models with NeuralBench's training recipe.

The following preprocessing and 200-dimensional geometry describe the original
CBraMod and LaBraM adapters. REVE and LUNA use the model-specific geometry,
window normalisation and offline loading documented on their public classes.

``CBraModClassifier`` and ``LabramClassifier`` use the pretrained encoders as
frozen feature extractors (linear probing). The classifiers here fine-tune all
the weights instead, as NeuralBench (Banville et al., 2026, arXiv:2605.08495)
does in its full fine-tuning set-up (the ``finetune_mean`` preset in
``neuralbench/defaults/downstream_wrappers.yaml``, version 0.4.0):

- the pretrained encoder from Braindecode, without its own task head;
- the encoder's output tokens averaged over channels and time patches, then a
  single linear layer from the 200-dimensional embedding to the classes;
- every weight trained, with the recipe of ``NeuralBenchDeepClassifier``:
  AdamW (learning rate 1e-4, weight decay 0.05), one-cycle schedule with 10%
  warmup and cosine annealing stepped per batch, gradient norm clipping at 1.0,
  batch size 64, up to 40 epochs, early stopping on validation balanced
  accuracy (patience 5, keeping the best epoch), and cross-entropy with
  balanced class weights and label smoothing 0.1.

The input is preprocessed as in NeuralBench's model configs
(``neuralbench/models/cbramod.yaml`` and ``labram.yaml``), adapted to pre-cut
cases in the same way as ``NeuralBenchPreprocessor``:

- each channel's mean is removed in each case (in place of the high-pass at
  0.3 Hz for CBraMod and 0.1 Hz for LaBraM);
- a notch at 60 Hz (CBraMod) or 50 Hz (LaBraM) and its harmonics below the
  Nyquist frequency, and a low-pass at 75 Hz;
- resampling to 200 Hz;
- scaling to units of 0.1 mV (100 microvolts), the units both models were
  pretrained in, with no further scaling or clamping;
- zero padding at the end to a whole number of 200-sample (1 s) patches.

Setting ``pretrained=False`` gives the random-weight control: the same
architecture, head, preprocessing and training, from random initial weights.

The original papers fine-tune differently, and those settings are not used, so
that all deep learners are trained alike:

- CBraMod (Wang et al., 2025): AdamW, learning rate 1e-4, weight decay 0.05,
  cosine annealing, 50 epochs, label smoothing 0.1, and a head that flattens
  all patch embeddings into a multi-layer perceptron with dropout 0.1.
- LaBraM (Jiang et al., 2024): AdamW, learning rate 5e-4, weight decay 0.05,
  cosine schedule with 5 warmup epochs, 50 epochs, batch size 512, layer-wise
  learning rate decay 0.65, drop path 0.1, label smoothing 0.1, and mean
  pooling of the patch tokens into a linear head.
"""

# Copied verbatim from aeon-neuro snapshot aeon-neuro-fm-20261118 aeon_neuro/classification/experimental/_foundation.py, sha256 f01e1e6ea5d7613e; only this header and the imports differ.
# Reproduces the configuration used for the Neuroverse bake-off results.

from __future__ import annotations

__all__ = [
    "CBraModFineTuneClassifier",
    "LabramFineTuneClassifier",
    "LabramMiddleCropFineTuneClassifier",
    "REVEFineTuneClassifier",
    "LUNAFineTuneClassifier",
]

import json
import os
import tempfile
from contextlib import contextmanager
from threading import RLock

import numpy as np

from neuroverse.classification.deep_learning._braindecode import (
    _BaseBraindecodeClassifier,
)

# LaBraM's pretrained checkpoint has 16 temporal embedding slots
_LABRAM_MAX_PATCHES = 16
# multiplier from each unit to the 0.1 mV (100 microvolt) pretraining units
_UNIT_SCALE = {"V": 1e4, "mV": 10.0, "uV": 1e-2}


def _mean_token_head(encoder, forward, n_classes, embed_dim):
    """Return encoder -> mean over tokens -> linear layer, as a torch module."""
    from torch import nn

    class _MeanTokenClassifier(nn.Module):
        def __init__(self):
            super().__init__()
            self.encoder = encoder
            self.head = nn.Linear(embed_dim, n_classes)

        def forward(self, x):
            tokens = forward(self.encoder, x)
            # average every token axis between batch and embedding
            return self.head(tokens.flatten(1, -2).mean(dim=1))

    return _MeanTokenClassifier()


class _FoundationFineTuneClassifier(_BaseBraindecodeClassifier):
    """Shared code for fine-tuning a pretrained Braindecode encoder.

    Subclasses set ``_NOTCH``, ``_HF_NAME`` and implement ``_build_encoder``
    and ``_encode``.
    """

    _NOTCH: float = 60.0
    _HF_NAME: str = ""
    _TARGET_SFREQ = 200.0
    _PATCH = 200
    _EMBED_DIM = 200

    _tags = {
        "X_inner_type": "numpy3D",
        "capability:multivariate": True,
        "capability:unequal_length": False,
        "algorithm_type": "deeplearning",
        "non_deterministic": True,
        "python_dependencies": ["braindecode", "torch", "mne"],
    }

    def __init__(
        self,
        sfreq: float | None = None,
        input_units: str | float = "uV",
        pretrained: bool = True,
        weights_path: str | None = None,
        n_epochs: int = 40,
        early_stopping_patience: int = 5,
        validation_size: float = 0.25,
        train_groups=None,
        batch_size: int = 64,
        lr: float = 1e-4,
        weight_decay: float = 0.05,
        device: str | None = None,
        verbose: bool = False,
        random_state: int | None = None,
    ):
        self.sfreq = sfreq
        self.input_units = input_units
        self.pretrained = pretrained
        self.weights_path = weights_path
        super().__init__(
            batch_size=batch_size,
            n_epochs=n_epochs,
            lr=lr,
            optimizer="adamw",
            weight_decay=weight_decay,
            device=device,
            verbose=verbose,
            random_state=random_state,
            lr_scheduler="onecycle",
            gradient_clip=1.0,
            class_weight="balanced",
            label_smoothing=0.1,
            validation_size=validation_size,
            early_stopping_patience=early_stopping_patience,
            train_groups=train_groups,
        )

    # preprocessing

    def _fit(self, X, y):
        from neuroverse.classification.feature_based._preprocessing import (
            NeuralBenchPreprocessor,
        )

        self.unit_scale_ = self._unit_scale()
        self.preprocessor_ = NeuralBenchPreprocessor(
            sfreq=self.sfreq,
            target_sfreq=self._TARGET_SFREQ,
            demean=True,
            notch_freqs=(self._NOTCH,),
            h_freq=75.0,
            scaling=None,
            clamp=None,
        )
        X = self.preprocessor_.fit_transform(X)
        self.n_times_ = X.shape[2] + (-X.shape[2] % self._PATCH)
        return super()._fit(self._scale_and_pad(X), y)

    def _predict_proba(self, X):
        X = self._scale_and_pad(self.preprocessor_.transform(X))
        return super()._predict_proba(X)

    def _balanced_accuracy(self, X, y_int):
        """Return balanced accuracy on already preprocessed validation cases."""
        from sklearn.metrics import balanced_accuracy_score

        probs = super()._predict_proba(X)
        return balanced_accuracy_score(y_int, probs.argmax(axis=1))

    def _scale_and_pad(self, X):
        """Scale to 0.1 mV units and zero pad to ``n_times_`` samples."""
        X = np.asarray(X * self.unit_scale_, dtype=np.float32)
        n_pad = self.n_times_ - X.shape[2]
        if n_pad:
            X = np.pad(X, ((0, 0), (0, 0), (0, n_pad)))
        return np.ascontiguousarray(X)

    def _unit_scale(self):
        units = self.input_units
        if isinstance(units, str):
            if units not in _UNIT_SCALE:
                raise ValueError(
                    f"input_units must be one of {sorted(_UNIT_SCALE)} or a "
                    f"positive number, got {units!r}."
                )
            return _UNIT_SCALE[units]
        if isinstance(units, bool) or not isinstance(
            units, (int, float, np.integer, np.floating)
        ):
            raise ValueError(
                f"input_units must be one of {sorted(_UNIT_SCALE)} or a positive "
                f"number, got {units!r}."
            )
        if not units > 0:
            raise ValueError(f"input_units must be positive, got {units!r}.")
        return float(units)

    # network

    def _build_network(self, n_channels, n_timepoints, load_weights=True):
        """Build the encoder plus linear head for preprocessed input.

        The base class passes the shape of the preprocessed data, which is
        200 Hz and padded to whole patches.
        """
        encoder = self._build_encoder(n_channels, n_timepoints)
        if self.pretrained and load_weights:
            self._load_weights(encoder)
        return _mean_token_head(encoder, self._encode, self.n_classes_, self._EMBED_DIM)

    def _load_weights(self, encoder):
        """Load the pretrained encoder weights into ``encoder``.

        From ``weights_path`` if given (a directory with ``model.safetensors``
        or ``pytorch_model.bin``, as downloaded from the Hugging Face Hub), else
        from the Hugging Face cache (``HF_HOME``), which needs
        ``huggingface_hub`` and, unless ``HF_HUB_OFFLINE=1``, network access the
        first time.
        """
        import torch

        if self.weights_path is not None:
            state = _read_state_dict(self.weights_path)
        else:
            from huggingface_hub import hf_hub_download

            try:
                path = hf_hub_download(self._HF_NAME, "model.safetensors")
            except Exception:  # noqa: BLE001, older uploads have only .bin
                path = hf_hub_download(self._HF_NAME, "pytorch_model.bin")
            state = _read_state_dict(os.path.dirname(path))
        state = {k: v.to(torch.float32) for k, v in state.items()}
        missing, unexpected = encoder.load_state_dict(state, strict=False)
        # the encoders are built without a task head; anything else must match
        missing = [k for k in missing if not k.startswith("final_layer.")]
        unexpected = [k for k in unexpected if not k.startswith("final_layer.")]
        if missing or unexpected:
            raise ValueError(
                f"The pretrained weights do not match {type(encoder).__name__}: "
                f"missing {missing}, unexpected {unexpected}."
            )

    def _build_encoder(self, n_channels, n_timepoints):
        raise NotImplementedError

    @staticmethod
    def _encode(encoder, x):
        raise NotImplementedError

    def __setstate__(self, state):
        """Rebuild the network from its pickled weights, without reloading."""
        network_state = state.pop("_network_state", None)
        self.__dict__.update(state)
        if network_state is not None:
            import torch

            if self.device_.type == "cuda" and not torch.cuda.is_available():
                self.device_ = torch.device("cpu")
            self.network_ = self._build_network(
                self.metadata_["n_channels"], self.n_times_, load_weights=False
            )
            self.network_.load_state_dict(network_state)
            self.network_.to(self.device_).eval()

    @classmethod
    def _get_test_params(cls, parameter_set="default"):
        return {
            "sfreq": 100.0,
            "pretrained": False,
            "n_epochs": 1,
            "early_stopping_patience": 1,
            "validation_size": 0.3,
            "batch_size": 4,
            "random_state": 0,
        }


def _read_state_dict(directory):
    """Read ``model.safetensors`` (preferred) or ``pytorch_model.bin``."""
    import torch

    safetensors_path = os.path.join(directory, "model.safetensors")
    bin_path = os.path.join(directory, "pytorch_model.bin")
    if os.path.exists(safetensors_path):
        try:
            from safetensors.torch import load_file
        except ImportError:
            load_file = None
        if load_file is not None:
            return load_file(safetensors_path)
    if os.path.exists(bin_path):
        return torch.load(bin_path, map_location="cpu", weights_only=True)
    if os.path.exists(safetensors_path):
        raise ImportError(
            f"{directory} has only model.safetensors, which needs the "
            "safetensors package."
        )
    raise FileNotFoundError(
        f"No model.safetensors or pytorch_model.bin in weights_path {directory!r}."
    )


_REVE_BANK_LOCK = RLock()


@contextmanager
def _offline_reve_bank(positions):
    """Supply REVE's compulsory bank locally, restoring the environment on exit.

    Explicit positions in forward do not bypass Braindecode 2.0's constructor
    download. A valid temporary bank prevents even an attempted download. No
    user cache or persistent MNE configuration is read or written here.
    """
    with _REVE_BANK_LOCK, tempfile.TemporaryDirectory(prefix="aeon-reve-") as path:
        with open(os.path.join(path, "reve_positions.json"), "w") as stream:
            json.dump({str(i): p.tolist() for i, p in enumerate(positions)}, stream)
        previous = os.environ.get("REVE_POSITIONS_PATH")
        os.environ["REVE_POSITIONS_PATH"] = path
        try:
            yield
        finally:
            if previous is None:
                os.environ.pop("REVE_POSITIONS_PATH", None)
            else:
                os.environ["REVE_POSITIONS_PATH"] = previous


def _channel_positions(ch_names, n_channels, positions_path=None):
    """Resolve explicit electrode names in head-frame metres, without guessing."""
    import mne

    if isinstance(ch_names, str) or len(ch_names) != n_channels:
        raise ValueError(f"ch_names must contain {n_channels} channel names.")
    aliases = {
        "T3": "T7",
        "T4": "T8",
        "T5": "P7",
        "T6": "P8",
        "M1": "TP9",
        "A1": "TP9",
        "M2": "TP10",
        "A2": "TP10",
        "CB1": "POO7",
        "CB2": "POO8",
        "T1": "FT9",
        "T2": "FT10",
        "O9": "I1",
        "O10": "I2",
    }
    for prefix, targets in (
        (
            "CFC",
            ("FCC1h", "FCC2h", "FCC3h", "FCC4h", "FCC5h", "FCC6h", "FTT7h", "FTT8h"),
        ),
        (
            "CCP",
            ("CCP1h", "CCP2h", "CCP3h", "CCP4h", "CCP5h", "CCP6h", "TPP7h", "TPP8h"),
        ),
    ):
        aliases.update({f"{prefix}{i}": target for i, target in enumerate(targets, 1)})

    montage = mne.channels.make_standard_montage("standard_1005")
    montage.apply_trans(mne.channels.compute_native_head_t(montage))
    standard = {
        name.upper(): pos for name, pos in montage.get_positions()["ch_pos"].items()
    }
    bank = {}
    if positions_path is not None:
        directory = os.fspath(positions_path)
        if os.path.isfile(directory) and directory.endswith(".json"):
            bank_path = directory
        else:
            if os.path.isfile(directory):
                directory = os.path.dirname(directory)
            bank_path = os.path.join(directory, "reve_positions.json")
        if os.path.isfile(bank_path):
            with open(bank_path) as stream:
                bank = {name.upper(): pos for name, pos in json.load(stream).items()}
    names, positions = [], []
    for name in ch_names:
        if not isinstance(name, str) or not name.strip():
            raise ValueError("ch_names must contain nonempty electrode names.")
        key = name.strip().upper()
        canonical = aliases.get(key, key).upper()
        pos = bank.get(key, bank.get(canonical, standard.get(canonical)))
        if pos is None:
            raise ValueError(
                f"Unknown electrode {name!r} in ch_names; supply a verified mapping."
            )
        pos = np.asarray(pos, dtype=np.float32)
        if pos.shape != (3,) or not np.isfinite(pos).all():
            raise ValueError(f"Invalid 3D position for electrode {name!r}.")
        names.append(canonical)
        positions.append(pos)
    return names, np.stack(positions)


class _SpatialFoundationFineTuneClassifier(_FoundationFineTuneClassifier):
    """Shared window normalisation and local loading for REVE and LUNA."""

    _NOTCHES = ()
    _LOWPASS = 99.5
    _CLIP = 15.0
    _FILENAME = "model.safetensors"
    _REQUIRE_NAMES = False
    _USE_POSITION_BANK = False

    def __init__(
        self,
        ch_names=None,
        sfreq=None,
        input_units="uV",
        pretrained=True,
        weights_path=None,
        n_epochs=40,
        early_stopping_patience=5,
        validation_size=0.25,
        train_groups=None,
        batch_size=64,
        lr=1e-4,
        weight_decay=0.05,
        device=None,
        verbose=False,
        random_state=None,
    ):
        self.ch_names = ch_names
        super().__init__(
            sfreq=sfreq,
            input_units=input_units,
            pretrained=pretrained,
            weights_path=weights_path,
            n_epochs=n_epochs,
            early_stopping_patience=early_stopping_patience,
            validation_size=validation_size,
            train_groups=train_groups,
            batch_size=batch_size,
            lr=lr,
            weight_decay=weight_decay,
            device=device,
            verbose=verbose,
            random_state=random_state,
        )

    def _fit(self, X, y):
        from neuroverse.classification.feature_based._preprocessing import (
            NeuralBenchPreprocessor,
        )

        # Validate units, but window standardisation removes any positive scale.
        self.unit_scale_ = self._unit_scale()
        if not np.isfinite(self.unit_scale_):
            raise ValueError("input_units must be finite and positive.")
        if self.ch_names is None:
            if self.pretrained and self._REQUIRE_NAMES:
                raise ValueError("ch_names is required when pretrained=True")
            self.ch_names_ = None
            self.channel_positions_ = None
            self.position_source_ = "linear fallback"
        else:
            self.ch_names_, self.channel_positions_ = _channel_positions(
                self.ch_names,
                X.shape[1],
                self._position_directory() if self._USE_POSITION_BANK else None,
            )
            self.position_source_ = "resolved electrode coordinates"
        if (
            isinstance(self.sfreq, bool)
            or not isinstance(self.sfreq, (int, float, np.integer, np.floating))
            or (not np.isfinite(self.sfreq) or self.sfreq <= 0)
        ):
            raise ValueError("sfreq must be a finite positive sampling frequency.")
        self.preprocessor_ = NeuralBenchPreprocessor(
            sfreq=self.sfreq,
            target_sfreq=self._TARGET_SFREQ,
            demean=True,
            notch_freqs=self._NOTCHES,
            h_freq=self._LOWPASS,
            scaling=None,
            clamp=None,
        )
        X = self.preprocessor_.fit_transform(X)
        self.n_times_ = X.shape[2]
        # Padding is done by the native tokenizer, after window normalisation.
        return _BaseBraindecodeClassifier._fit(self, self._scale_and_pad(X), y)

    def _scale_and_pad(self, X):
        """Standardise each channel in each window before native patch padding.

        Sample standard deviation matches NeuralBench's torch StandardScaler.
        No statistics are shared across cases or partitions. Constant channels
        become zero. No input array is modified.
        """
        X = np.asarray(X, dtype=np.float32)
        if X.shape[-1] < 2:
            raise ValueError("At least two samples are required after resampling.")
        X = X - X.mean(axis=-1, keepdims=True)
        scale = X.std(axis=-1, keepdims=True, ddof=1)
        scale[scale == 0] = 1.0
        X = X / scale
        if self._CLIP is not None:
            X = np.clip(X, -self._CLIP, self._CLIP)
        return np.ascontiguousarray(X)

    def _load_weights(self, encoder):
        """Load only from an explicit local checkpoint or directory.

        A missing path fails before any Hub/network operation. Discard only
        task heads and pretraining-only tensors, checking every encoder key.
        """
        import hashlib

        import torch

        if self.weights_path is None:
            raise ValueError(
                "weights_path is required when pretrained=True (local checkpoint)."
            )
        path = os.fspath(self.weights_path)
        if os.path.isdir(path):
            candidates = (
                self._FILENAME,
                self._FILENAME.replace(".safetensors", ".bin"),
                "model.safetensors",
                "pytorch_model.bin",
            )
            # Pure-PyTorch offline execution must not require safetensors.
            from importlib.util import find_spec

            if find_spec("safetensors") is None:
                candidates = tuple(name for name in candidates if name.endswith(".bin"))
            path = next(
                (
                    os.path.join(path, name)
                    for name in candidates
                    if os.path.isfile(os.path.join(path, name))
                ),
                os.path.join(path, self._FILENAME),
            )
        if not os.path.isfile(path):
            raise FileNotFoundError(f"No local checkpoint at weights_path {path!r}.")
        if path.endswith(".safetensors"):
            from safetensors.torch import load_file

            state = load_file(path, device="cpu")
        else:
            state = torch.load(path, map_location="cpu", weights_only=True)
        if not isinstance(state, dict) or not all(
            isinstance(key, str) and isinstance(value, torch.Tensor)
            for key, value in state.items()
        ):
            raise ValueError("Checkpoint must be a flat tensor state dictionary.")
        mapping = getattr(encoder, "mapping", None) or {}
        clean = {}
        for key, value in state.items():
            key = self._checkpoint_key(key)
            key = mapping.get(key, key)
            if self._ignored_weight(key):
                continue
            if key in clean:
                raise ValueError(f"Checkpoint has duplicate mapped key {key!r}.")
            clean[key] = value.to(torch.float32)
        expected = {
            k: v for k, v in encoder.state_dict().items() if not self._ignored_weight(k)
        }
        missing = sorted(expected.keys() - clean.keys())
        unexpected = sorted(clean.keys() - expected.keys())
        mismatched = [
            k
            for k in expected.keys() & clean.keys()
            if expected[k].shape != clean[k].shape
        ]
        if missing or unexpected or mismatched:
            raise ValueError(
                f"Checkpoint does not match {type(encoder).__name__}: missing "
                f"{missing}, unexpected {unexpected}, incompatible shapes {mismatched}."
            )
        encoder.load_state_dict(clean, strict=False)
        # Compare the resulting tensors, not merely load_state_dict's return code.
        actual = encoder.state_dict()
        if any(not torch.equal(actual[k].cpu(), v.cpu()) for k, v in clean.items()):
            raise ValueError("Checkpoint encoder weights did not load exactly.")
        digest = hashlib.sha256()
        with open(path, "rb") as stream:
            for chunk in iter(lambda: stream.read(1024 * 1024), b""):
                digest.update(chunk)
        self.checkpoint_path_ = os.path.abspath(path)
        self.checkpoint_sha256_ = digest.hexdigest()
        self.loaded_encoder_keys_ = tuple(sorted(clean))

    @staticmethod
    def _ignored_weight(key):
        return key.startswith("final_layer.")

    @staticmethod
    def _checkpoint_key(key):
        return key

    def _build_network(self, n_channels, n_timepoints, load_weights=True):
        network = super()._build_network(n_channels, n_timepoints, load_weights)
        self.n_parameters_ = sum(p.numel() for p in network.parameters())
        self.n_encoder_parameters_ = sum(
            p.numel() for p in network.encoder.parameters()
        )
        return network


class CBraModFineTuneClassifier(_FoundationFineTuneClassifier):
    """CBraMod fine-tuned end to end with NeuralBench's recipe.

    The pretrained CBraMod encoder [1]_ from Braindecode, with its output
    tokens averaged over channels and patches and a linear layer to the
    classes; all weights are trained. See the module docstring of
    ``neuroverse.classification.foundation_models._foundation`` for the head,
    training recipe and preprocessing, and how they differ from the paper.
    ``CBraModClassifier`` is the frozen-encoder (linear probe) version.

    CBraMod needs no channel names and accepts any number of channels.

    Parameters
    ----------
    sfreq : float
        Sampling frequency of the input in Hz. Required; the data is resampled
        to 200 Hz.
    input_units : {"uV", "mV", "V"} or float, default="uV"
        Units of the input, used to scale it to the 0.1 mV units of
        pretraining. A number is used as the multiplier directly.
    pretrained : bool, default=True
        If True, start from the pretrained weights. If False, start from
        random weights (the random-weight control).
    weights_path : str or None, default=None
        Directory holding the pretrained weights (``model.safetensors`` or
        ``pytorch_model.bin``, as in ``braindecode/cbramod-pretrained`` on the
        Hugging Face Hub). Needs no network. If None, the weights are taken
        from the Hugging Face cache (``HF_HOME``) through ``huggingface_hub``.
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
        given, whole subjects are held out for validation.
    batch_size : int, default=64
        Mini-batch size.
    lr : float, default=1e-4
        Peak learning rate.
    weight_decay : float, default=0.05
        AdamW weight decay.
    device : str or None, default=None
        Torch device. If None, uses CUDA when available.
    verbose : bool, default=False
        If True, print training progress.
    random_state : int or None, default=None
        Random seed.

    Attributes
    ----------
    network_ : torch.nn.Module
        The fine-tuned network: ``network_.encoder`` and ``network_.head``.
    preprocessor_ : NeuralBenchPreprocessor
        The fitted preprocessing, before unit scaling and padding.
    n_times_ : int
        Length of the network input, in samples at 200 Hz.
    best_epoch_ : int or None
        Zero-based epoch whose weights were kept.

    References
    ----------
    .. [1] Wang, J., Zhao, S., Luo, Z., Zhou, Y., Jiang, H., Li, S., Li, T., and
       Pan, G. (2025). CBraMod: A Criss-Cross Brain Foundation Model for EEG
       Decoding. International Conference on Learning Representations (ICLR).
    """

    _NOTCH = 60.0
    _HF_NAME = "braindecode/cbramod-pretrained"

    def _build_encoder(self, n_channels, n_timepoints):
        from braindecode.models import CBraMod

        return CBraMod(
            n_outputs=self.n_classes_,
            n_chans=n_channels,
            n_times=n_timepoints,
            return_encoder_output=True,
        )

    @staticmethod
    def _encode(encoder, x):
        # (batch, n_channels, n_patches, 200)
        return encoder(x)


class LabramFineTuneClassifier(_FoundationFineTuneClassifier):
    """LaBraM fine-tuned end to end with NeuralBench's recipe.

    The pretrained LaBraM encoder [1]_ from Braindecode, with its output
    tokens averaged and a linear layer to the classes; all weights are
    trained. See the module docstring of
    ``neuroverse.classification.foundation_models._foundation`` for the head,
    training recipe and preprocessing, and how they differ from the paper.
    ``LabramClassifier`` is the frozen-encoder (linear probe) version.

    LaBraM learns one embedding per electrode, so ``ch_names`` must give the
    standard 10-20 name of each channel, from LaBraM's 128-electrode list
    (e.g. ``"FP1"``, ``"CZ"``, ``"O2"``; case-insensitive). Cases of at most
    16 s (16 patches after resampling and padding) are supported.

    Parameters
    ----------
    ch_names : list of str or None, default=None
        Electrode name of each channel, in order. Required when
        ``pretrained=True``. If None and ``pretrained=False``, the first
        ``n_channels`` names of LaBraM's electrode list are used.
    sfreq : float
        Sampling frequency of the input in Hz. Required; the data is resampled
        to 200 Hz.
    input_units : {"uV", "mV", "V"} or float, default="uV"
        Units of the input, used to scale it to the 0.1 mV units of
        pretraining. A number is used as the multiplier directly.
    pretrained : bool, default=True
        If True, start from the pretrained weights. If False, start from
        random weights (the random-weight control).
    weights_path : str or None, default=None
        Directory holding the pretrained weights (``model.safetensors`` or
        ``pytorch_model.bin``, as in ``braindecode/labram-pretrained`` on the
        Hugging Face Hub). Needs no network. If None, the weights are taken
        from the Hugging Face cache (``HF_HOME``) through ``huggingface_hub``.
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
        given, whole subjects are held out for validation.
    batch_size : int, default=64
        Mini-batch size.
    lr : float, default=1e-4
        Peak learning rate.
    weight_decay : float, default=0.05
        AdamW weight decay.
    device : str or None, default=None
        Torch device. If None, uses CUDA when available.
    verbose : bool, default=False
        If True, print training progress.
    random_state : int or None, default=None
        Random seed.

    Attributes
    ----------
    network_ : torch.nn.Module
        The fine-tuned network: ``network_.encoder`` and ``network_.head``.
    preprocessor_ : NeuralBenchPreprocessor
        The fitted preprocessing, before unit scaling and padding.
    n_times_ : int
        Length of the network input, in samples at 200 Hz.
    ch_names_ : list of str
        The channel names used.
    best_epoch_ : int or None
        Zero-based epoch whose weights were kept.

    References
    ----------
    .. [1] Jiang, W.-B., Zhao, L.-M., and Lu, B.-L. (2024). Large Brain Model for
       Learning Generic Representations with Tremendous EEG Data in BCI.
       International Conference on Learning Representations (ICLR).
    """

    _NOTCH = 50.0
    _HF_NAME = "braindecode/labram-pretrained"

    _tags = {
        # braindecode's Labram cannot be pickled (lambda inside its MLP blocks)
        "cant_pickle": True,
    }

    def __init__(
        self,
        ch_names: list[str] | None = None,
        sfreq: float | None = None,
        input_units: str | float = "uV",
        pretrained: bool = True,
        weights_path: str | None = None,
        n_epochs: int = 40,
        early_stopping_patience: int = 5,
        validation_size: float = 0.25,
        train_groups=None,
        batch_size: int = 64,
        lr: float = 1e-4,
        weight_decay: float = 0.05,
        device: str | None = None,
        verbose: bool = False,
        random_state: int | None = None,
    ):
        self.ch_names = ch_names
        super().__init__(
            sfreq=sfreq,
            input_units=input_units,
            pretrained=pretrained,
            weights_path=weights_path,
            n_epochs=n_epochs,
            early_stopping_patience=early_stopping_patience,
            validation_size=validation_size,
            train_groups=train_groups,
            batch_size=batch_size,
            lr=lr,
            weight_decay=weight_decay,
            device=device,
            verbose=verbose,
            random_state=random_state,
        )

    def _fit(self, X, y):
        from braindecode.models.labram import LABRAM_CHANNEL_ORDER

        n_channels = X.shape[1]
        if self.ch_names is not None:
            if len(self.ch_names) != n_channels:
                raise ValueError(
                    f"ch_names has {len(self.ch_names)} names but X has "
                    f"{n_channels} channels."
                )
            known = {name.upper() for name in LABRAM_CHANNEL_ORDER}
            unknown = [n for n in self.ch_names if str(n).upper() not in known]
            if unknown:
                raise ValueError(
                    f"ch_names {unknown} are not in LaBraM's electrode list "
                    "(braindecode.models.labram.LABRAM_CHANNEL_ORDER)."
                )
            self.ch_names_ = [str(n).upper() for n in self.ch_names]
        elif self.pretrained:
            raise ValueError("ch_names is required when pretrained=True.")
        else:
            self.ch_names_ = list(LABRAM_CHANNEL_ORDER[:n_channels])
        return super()._fit(X, y)

    def _build_encoder(self, n_channels, n_timepoints):
        """Build LaBraM with the pretrained checkpoint's geometry.

        Setting ``patch_embed[0].n_patchs`` makes braindecode use the first
        ``n_patches`` temporal embeddings, as in the original LaBraM code.
        """
        from braindecode.models import Labram
        from braindecode.models.labram import LABRAM_CHANNEL_ORDER

        n_patches = n_timepoints // self._PATCH
        if n_patches > _LABRAM_MAX_PATCHES:
            raise ValueError(
                f"LabramFineTuneClassifier supports at most {_LABRAM_MAX_PATCHES} "
                f"patches of 200 samples (16 s at 200 Hz), got {n_patches}."
            )
        encoder = Labram(
            n_times=3000,
            n_outputs=0,
            chs_info=[{"ch_name": name} for name in LABRAM_CHANNEL_ORDER],
        )
        encoder.patch_embed[0].n_patchs = n_patches
        # a plain attribute, so _encode (a static method) can read it
        encoder.aeon_ch_names = list(self.ch_names_)
        return encoder

    @staticmethod
    def _encode(encoder, x):
        # (batch, 1 + n_channels * n_patches, 200), the class token first, as
        # NeuralBench's LaBraM wrapper returns
        return encoder(x, ch_names=encoder.aeon_ch_names, return_all_tokens=True)

    @classmethod
    def _get_test_params(cls, parameter_set="default"):
        return {
            "sfreq": 100.0,
            "pretrained": False,
            "n_epochs": 1,
            "early_stopping_patience": 1,
            "validation_size": 0.3,
            "batch_size": 4,
            "random_state": 0,
        }


class REVEFineTuneClassifier(_SpatialFoundationFineTuneClassifier):
    """Fine-tune REVE Base with a mean-token linear head.

    Uses Braindecode's REVE encoder (512 features, 22 layers, 8 attention heads).
    Input collections have shape (n_cases, n_channels, n_timepoints). Cases are
    demeaned, low-pass filtered at 99.5 Hz when below both Nyquist frequencies,
    resampled to 200 Hz, standardised per window/channel and clipped at 15
    standard deviations. Demeaning replaces the continuous-recording 0.5 Hz
    high-pass in NeuralBench; no notch or re-referencing is applied. Native
    200-sample patches overlap by 20 samples and right-pad the final patch.
    All channel/patch tokens are averaged before a single trainable linear
    head. All active encoder weights train with the shared NeuralBench recipe.

    Coordinates are resolved offline from a local ``reve_positions.json`` or
    MNE standard_1005, in head-frame metres. Unknown names raise; channels are
    never dropped, relabelled by proximity or reordered. Legacy aliases are
    explicit. No network access is made, including during construction.

    Parameters
    ----------
    ch_names : list of str or None, default=None
        Electrode names in input order. Required for pretrained weights.
        Without names, the random control uses deterministic synthetic sphere
        positions for testing, not measured electrodes.
    sfreq : float or None, default=None
        Required input sampling frequency in Hz.
    input_units : {"uV", "mV", "V"} or float, default="uV"
        Input units or a positive multiplier. Validated; positive amplitude
        scaling cancels under window standardisation.
    pretrained : bool, default=True
        Load the local encoder checkpoint; False never loads weights.
    weights_path : str or None, default=None
        Local checkpoint file or directory containing model.safetensors or
        pytorch_model.bin. Required when pretrained=True. Downloads are the
        caller's responsibility. Optional reve_positions.json sits alongside.
    positions_path : str, pathlib.Path or None, default=None
        Explicit local position JSON or its directory. Takes precedence over a
        bank alongside weights_path and is also used by the random control.
        Missing electrodes fall back to standard_1005, never to nearest sites.
    n_epochs : int, default=40
        Maximum epochs.
    early_stopping_patience : int or None, default=5
        Epochs without improved validation balanced accuracy before stopping.
    validation_size : float or None, default=0.25
        Fraction held out for validation, by subject when train_groups is given.
    train_groups : array-like or None, default=None
        Subject label of each training case, in input order.
    batch_size : int, default=64
        Training and prediction mini-batch size.
    lr : float, default=1e-4
        Peak OneCycleLR learning rate for AdamW.
    weight_decay : float, default=0.05
        AdamW weight decay.
    device : str or None, default=None
        Torch device; None selects CUDA if available, otherwise CPU.
    verbose : bool, default=False
        Print epoch progress.
    random_state : int or None, default=None
        Random seed for initialisation, splitting and training.

    Notes
    -----
    Equal-length cases are supported, including short and non-divisible windows.
    Prediction lengths must match training, following aeon's collection API.
    Padding is included in the last token as in the native implementation;
    neither cropping nor an invented attention mask is used. Signals on disk
    and the caller's arrays are not modified.

    Fitted attributes include ``network_``, ``channel_positions_``,
    ``position_source_``, ``n_parameters_``, ``n_encoder_parameters_`` and, for
    loaded checkpoints, ``checkpoint_path_``, ``checkpoint_sha256_`` and
    ``loaded_encoder_keys_``. Checkpoint revision must be recorded by the
    caller; a hash identifies the actual local file without guessing provenance.

    Weights: brain-bzh/reve-base, REVE Responsible Use License v1.0. See
    https://huggingface.co/brain-bzh/reve-base for the model card and terms.
    """

    _EMBED_DIM = 512
    _HF_NAME = "brain-bzh/reve-base"
    _REQUIRE_NAMES = True
    _USE_POSITION_BANK = True

    def __init__(
        self,
        ch_names=None,
        sfreq=None,
        input_units="uV",
        pretrained=True,
        weights_path=None,
        positions_path=None,
        n_epochs=40,
        early_stopping_patience=5,
        validation_size=0.25,
        train_groups=None,
        batch_size=64,
        lr=1e-4,
        weight_decay=0.05,
        device=None,
        verbose=False,
        random_state=None,
    ):
        self.positions_path = positions_path
        super().__init__(
            ch_names=ch_names,
            sfreq=sfreq,
            input_units=input_units,
            pretrained=pretrained,
            weights_path=weights_path,
            n_epochs=n_epochs,
            early_stopping_patience=early_stopping_patience,
            validation_size=validation_size,
            train_groups=train_groups,
            batch_size=batch_size,
            lr=lr,
            weight_decay=weight_decay,
            device=device,
            verbose=verbose,
            random_state=random_state,
        )

    def _position_directory(self):
        if self.positions_path is not None:
            path = os.fspath(self.positions_path)
            filename = (
                os.path.join(path, "reve_positions.json")
                if os.path.isdir(path)
                else path
            )
            if not os.path.isfile(filename):
                raise FileNotFoundError(f"No local REVE position bank at {filename!r}.")
            return filename
        return self.weights_path

    def _build_encoder(self, n_channels, n_timepoints):
        import torch
        from braindecode.models import REVE
        from torch import nn

        positions = self.channel_positions_
        if positions is None:
            # A Fibonacci sphere is deterministic and consumes no RNG draws.
            i = np.arange(n_channels, dtype=np.float64)
            z = 1 - 2 * (i + 0.5) / n_channels
            phi = i * np.pi * (3 - np.sqrt(5))
            radius = np.sqrt(1 - z * z)
            positions = np.column_stack((radius * np.cos(phi), radius * np.sin(phi), z))
            positions = positions.astype(np.float32)
            self.channel_positions_ = positions
            self.position_source_ = "synthetic sphere (random control only)"
        with _offline_reve_bank(positions):
            encoder = REVE(
                n_outputs=1,
                n_chans=n_channels,
                n_times=n_timepoints,
                sfreq=self._TARGET_SFREQ,
                embed_dim=self._EMBED_DIM,
                depth=22,
                heads=8,
                head_dim=64,
                patch_size=self._PATCH,
                patch_overlap=20,
                on_non_divisible="pad",
                on_missing="nearest",
            )
        encoder.final_layer = nn.Identity()
        encoder.register_buffer(
            "aeon_positions", torch.from_numpy(positions.copy()), persistent=False
        )
        self.model_variant_ = "REVE Base"
        return encoder

    @staticmethod
    def _encode(encoder, x):
        pos = encoder.aeon_positions.unsqueeze(0).expand(x.shape[0], -1, -1)
        return encoder(x, pos=pos, return_features=True)["features"]

    @staticmethod
    def _ignored_weight(key):
        return key == "cls_query_token" or key.startswith("final_layer.")


def _luna_normalised_mlp(mlp):
    """Restore the active timm MLP norm omitted by Braindecode 2.0.

    BioFoundation uses GELU -> dropout -> LayerNorm(hidden) -> fc2. Keeping
    those tensors is necessary for faithful encoder checkpoint transfer.
    Reuse existing linear layers and consume no random draws for the norm.
    """
    from torch import nn

    class _NormalisedMlp(nn.Module):
        def __init__(self):
            super().__init__()
            self.fc1, self.fc2 = mlp.fc1, mlp.fc2
            self.act, self.drop = mlp.act, mlp.drop
            self.norm = nn.LayerNorm(mlp.fc1.out_features)

        def forward(self, x):
            return self.drop(self.fc2(self.norm(self.drop(self.act(self.fc1(x))))))

    return _NormalisedMlp()


_LUNA_VARIANTS = {
    "base": (64, 4, 8),
    "large": (96, 6, 10),
    "huge": (128, 8, 24),
}


class LUNAFineTuneClassifier(_SpatialFoundationFineTuneClassifier):
    """Fine-tune LUNA with a mean-token linear head and native 40-sample patches.

    Uses Braindecode's LUNA implementation of BioFoundation. Cases are demeaned,
    notch filtered at 50/60 Hz and harmonics below both Nyquist frequencies,
    low-pass filtered at 75 Hz when possible, resampled to 256 Hz, then
    standardised per channel/window. Demeaning replaces the continuous 0.1 Hz
    high-pass in NeuralBench. No clipping, amplitude multiplier or automatic
    re-referencing is applied. Right zero-padding is performed by the native
    tokenizer after standardisation. The normalised latent patch tokens are
    averaged into a linear head; the active encoder is trained end to end.

    Parameters
    ----------
    variant : {"base", "large", "huge"}, default="base"
        Published model size. Base has embedding 64, 4 queries, 8 layers and
        256 latent features; Large has 96, 6, 10 and 576; Huge has 128, 8, 24
        and 1024. NeuralBench uses Large; Base is the practical default here.
        All variants use drop_path=0.1 as in the authors' configurations.
    ch_names : list of str or None, default=None
        Electrode names in input order, resolved through MNE standard_1005.
        Required when pretrained=True. For the random control, None explicitly
        enables Braindecode's linear x-axis testing fallback. Unknown supplied
        names raise rather than silently activating that fallback.
    sfreq : float or None, default=None
        Required input sampling frequency in Hz.
    input_units : {"uV", "mV", "V"} or float, default="uV"
        Validated input units or positive multiplier; positive amplitude scaling
        cancels under window standardisation.
    pretrained : bool, default=True
        Load local pretrained encoder weights. False never loads weights.
    weights_path : str or None, default=None
        Required local checkpoint file or directory when pretrained=True.
        Supports LUNA_base.safetensors (or the selected variant),
        model.safetensors and pytorch_model.bin. No downloads are attempted.
    n_epochs : int, default=40
        Maximum epochs.
    early_stopping_patience : int or None, default=5
        Epochs without improved validation balanced accuracy before stopping.
    validation_size : float or None, default=0.25
        Fraction held out, by subject when train_groups is given.
    train_groups : array-like or None, default=None
        Subject label of each training case, in input order.
    batch_size : int, default=64
        Training and prediction mini-batch size.
    lr : float, default=1e-4
        Peak OneCycleLR learning rate for AdamW.
    weight_decay : float, default=0.05
        AdamW weight decay.
    device : str or None, default=None
        Torch device; None selects CUDA if available, otherwise CPU.
    verbose : bool, default=False
        Print epoch progress.
    random_state : int or None, default=None
        Random seed for initialisation, splitting and training.

    Notes
    -----
    Collections must contain equal-length cases and prediction lengths must
    match training. Short/final partial patches are zero-padded and
    included in the mean, matching native LUNA; there is no padding mask.
    Arrays and source files are not modified. See REVEFineTuneClassifier for
    shared fitted provenance and parameter-count attributes.

    Checkpoints are from PulpBio/LUNA. Code is Apache-2.0; released weights are
    CC BY-ND 4.0. The model card allows internal fine-tuning and publication of
    code/results, but prohibits redistribution of modified weights:
    https://huggingface.co/PulpBio/LUNA.
    """

    _TARGET_SFREQ = 256.0
    _PATCH = 40
    _NOTCHES = (50.0, 60.0)
    _LOWPASS = 75.0
    _CLIP = None
    _HF_NAME = "PulpBio/LUNA"
    _REQUIRE_NAMES = True

    def __init__(
        self,
        variant="base",
        ch_names=None,
        sfreq=None,
        input_units="uV",
        pretrained=True,
        weights_path=None,
        n_epochs=40,
        early_stopping_patience=5,
        validation_size=0.25,
        train_groups=None,
        batch_size=64,
        lr=1e-4,
        weight_decay=0.05,
        device=None,
        verbose=False,
        random_state=None,
    ):
        self.variant = variant
        super().__init__(
            ch_names=ch_names,
            sfreq=sfreq,
            input_units=input_units,
            pretrained=pretrained,
            weights_path=weights_path,
            n_epochs=n_epochs,
            early_stopping_patience=early_stopping_patience,
            validation_size=validation_size,
            train_groups=train_groups,
            batch_size=batch_size,
            lr=lr,
            weight_decay=weight_decay,
            device=device,
            verbose=verbose,
            random_state=random_state,
        )

    def _variant_config(self):
        if not isinstance(self.variant, str) or self.variant not in _LUNA_VARIANTS:
            raise ValueError("variant must be one of 'base', 'large', 'huge'.")
        return _LUNA_VARIANTS[self.variant]

    @property
    def _EMBED_DIM(self):
        embed_dim, queries, _ = self._variant_config()
        return embed_dim * queries

    @property
    def _FILENAME(self):
        self._variant_config()
        return f"LUNA_{self.variant}.safetensors"

    def _fit(self, X, y):
        self._variant_config()
        return super()._fit(X, y)

    def _build_encoder(self, n_channels, n_timepoints):
        from braindecode.models import LUNA
        from torch import nn

        embed_dim, queries, depth = self._variant_config()
        chs_info = None
        if self.channel_positions_ is not None:
            chs_info = []
            for name, pos in zip(self.ch_names_, self.channel_positions_):
                loc = np.zeros(12)
                loc[:3] = pos
                chs_info.append({"ch_name": name, "loc": loc})
        encoder = LUNA(
            n_outputs=1,
            n_chans=n_channels,
            n_times=n_timepoints,
            sfreq=self._TARGET_SFREQ,
            chs_info=chs_info,
            patch_size=self._PATCH,
            num_queries=queries,
            embed_dim=embed_dim,
            depth=depth,
            drop_path=0.1,
            on_non_divisible="pad",
        )
        # The authors' checkpoints include learned hidden-layer norms. Do not
        # discard these active weights as if they were reconstruction heads.
        encoder.channel_location_embedder = _luna_normalised_mlp(
            encoder.channel_location_embedder
        )
        encoder.cross_attn.ffn = _luna_normalised_mlp(encoder.cross_attn.ffn)
        # Native forward now returns the latent tokens immediately after norm.
        encoder.final_layer = nn.Identity()
        self.model_variant_ = f"LUNA {self.variant.title()}"
        return encoder

    @staticmethod
    def _encode(encoder, x):
        return encoder(x)

    @staticmethod
    def _ignored_weight(key):
        return key == "mask_token" or key.startswith(
            ("final_layer.", "decoder_head.", "channel_emb.")
        )

    @staticmethod
    def _checkpoint_key(key):
        return key.removeprefix("net.")


class LabramMiddleCropFineTuneClassifier(LabramFineTuneClassifier):
    """LaBraM fine-tuned on the centred ``crop_seconds`` of each case.

    LaBraM's pretrained checkpoint has 16 temporal embeddings (1 s patches at
    200 Hz), so longer cases cannot be passed whole. Cases longer than
    ``crop_seconds`` at ``sfreq`` are cropped to the centred ``crop_seconds``
    before preprocessing, in fit and predict; shorter cases are unchanged. In the
    bake-off this was used for the three core problems longer than 16 s
    (Alzheimers, DementiaPhotic and ImaginedHandMusicTempo), with results in
    ``LaBraM-FT-mid16``. Ported from tsml-eval's ``_labram_middle_crop(16.0)``,
    with ``crop_seconds`` made a parameter (default 16).

    Parameters
    ----------
    crop_seconds : float, default=16.0
        Length in seconds of the centred window kept.
    **kwargs
        Parameters of ``LabramFineTuneClassifier``.
    """

    def __init__(
        self,
        ch_names=None,
        sfreq=None,
        input_units="uV",
        pretrained=True,
        weights_path=None,
        n_epochs=40,
        early_stopping_patience=5,
        validation_size=0.25,
        train_groups=None,
        batch_size=64,
        lr=1e-4,
        weight_decay=0.05,
        device=None,
        verbose=False,
        random_state=None,
        crop_seconds=16.0,
    ):
        self.crop_seconds = crop_seconds
        super().__init__(
            ch_names=ch_names,
            sfreq=sfreq,
            input_units=input_units,
            pretrained=pretrained,
            weights_path=weights_path,
            n_epochs=n_epochs,
            early_stopping_patience=early_stopping_patience,
            validation_size=validation_size,
            train_groups=train_groups,
            batch_size=batch_size,
            lr=lr,
            weight_decay=weight_decay,
            device=device,
            verbose=verbose,
            random_state=random_state,
        )

    def _middle(self, X):
        if self.sfreq is None:
            raise ValueError("LabramMiddleCropFineTuneClassifier needs sfreq.")
        n_keep = int(round(self.crop_seconds * self.sfreq))
        start = (X.shape[2] - n_keep) // 2
        return X[:, :, start : start + n_keep] if start > 0 else X

    def _fit(self, X, y):
        return super()._fit(self._middle(X), y)

    def _predict_proba(self, X):
        return super()._predict_proba(self._middle(X))
