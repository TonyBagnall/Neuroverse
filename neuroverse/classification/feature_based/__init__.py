"""Conventional EEG feature-based classifiers and NeuralBench preprocessing."""

from neuroverse.classification.feature_based._cospectra import (
    NeuralBenchCoSpectraLRClassifier,
)
from neuroverse.classification.feature_based._differential_entropy import (
    DifferentialEntropy,
    DifferentialEntropyClassifier,
)
from neuroverse.classification.feature_based._preprocessing import (
    NeuralBenchPreprocessor,
)
from neuroverse.classification.feature_based._tangent_space import (
    NeuralBenchTSLRClassifier,
    NeuralBenchXdawnTSLRClassifier,
)

__all__ = [
    "DifferentialEntropy",
    "DifferentialEntropyClassifier",
    "NeuralBenchCoSpectraLRClassifier",
    "NeuralBenchPreprocessor",
    "NeuralBenchTSLRClassifier",
    "NeuralBenchXdawnTSLRClassifier",
]
