"""General-purpose time series classifiers.

Arsenal, STC and MR-Hydra are aeon's classifiers. HC2 is HIVE-COTE 2 without TDE
(Arsenal, DrCIF with 500 trees and STC, weighted by train accuracy to the power 4,
with prior correction 0.5), which aeon does not provide: aeon's HIVECOTEV2 always
includes TDE. The published HC2 results were assembled from the component results
files by tsml-eval's build_hivecote_from_results; ``HC2`` is the equivalent
in-memory classifier.
"""

from aeon.classification.convolution_based import Arsenal, MultiRocketHydraClassifier
from aeon.classification.shapelet_based import ShapeletTransformClassifier

from neuroverse.classification.time_series._hivecote import HIVECOTEV2NoTDE

HC2 = HIVECOTEV2NoTDE
STC = ShapeletTransformClassifier
MRHydra = MultiRocketHydraClassifier

__all__ = [
    "HC2",
    "HIVECOTEV2NoTDE",
    "Arsenal",
    "STC",
    "ShapeletTransformClassifier",
    "MRHydra",
    "MultiRocketHydraClassifier",
]
