"""EEG foundation models fine-tuned end to end with NeuralBench's recipe."""

from neuroverse.classification.foundation_models._foundation import (
    CBraModFineTuneClassifier,
    LabramFineTuneClassifier,
    LabramMiddleCropFineTuneClassifier,
    LUNAFineTuneClassifier,
    REVEFineTuneClassifier,
)

__all__ = [
    "CBraModFineTuneClassifier",
    "LabramFineTuneClassifier",
    "LabramMiddleCropFineTuneClassifier",
    "LUNAFineTuneClassifier",
    "REVEFineTuneClassifier",
]
