"""Braindecode networks trained from scratch with NeuralBench's recipe."""

from neuroverse.classification.deep_learning._braindecode import BraindecodeClassifier
from neuroverse.classification.deep_learning._neuralbench import (
    NEURALBENCH_MIN_TIMEPOINTS,
    NeuralBenchDeepClassifier,
)

__all__ = ["BraindecodeClassifier", "NEURALBENCH_MIN_TIMEPOINTS", "NeuralBenchDeepClassifier"]
