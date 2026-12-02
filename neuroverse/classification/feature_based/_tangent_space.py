"""Tangent space logistic regression: NeuralBench CovTsLR and XdawnTsLR."""

# Copied verbatim from aeon-neuro snapshot aeon-neuro-fm-20261118 aeon_neuro/classification/experimental/_neuralbench.py, sha256 bddbd5aa8b88f179
# (identical up to line endings to aeon-neuro 2b13d5c, branch ajb/eeg-baselines, used on Hali); only this header and the imports differ.
# Reproduces the configuration used for the Neuroverse bake-off results.

from __future__ import annotations

__all__ = ["NeuralBenchTSLRClassifier", "NeuralBenchXdawnTSLRClassifier"]

import numpy as np
from aeon.classification import BaseClassifier
from aeon.utils.validation import check_n_jobs
from sklearn.utils import check_random_state

from neuroverse.classification.feature_based._preprocessing import (
    _LR_CS,
    NeuralBenchPreprocessor,
)


class NeuralBenchTSLRClassifier(BaseClassifier):
    """Tangent space logistic regression, as NeuralBench's CovTsLR baseline.

    The pipeline is ``Covariances(oas) -> Shrinkage(0.1) -> TangentSpace(riemann)
    -> StandardScaler -> LogisticRegressionCV``, fit on preprocessed data
    (``NeuralBenchPreprocessor`` without clamping). It follows NeuralBench's
    ``CovTsLR`` (``neuralbench/baselines.py``), which mirrors MOABB's
    ``TSLR.yml``. See the module docstring for why this set-up is used and how
    the preprocessing differs from NeuralBench.

    As in NeuralBench:

    - clamping is skipped, because clipped trials can give rank-deficient
      covariance matrices;
    - training cases with variance at most ``min_trial_variance`` are dropped;
    - if the Riemannian mean fails because covariances are not positive
      definite, the fit is retried with the log-Euclidean and then Euclidean
      metric;
    - test cases whose tangent space features are not finite get zero
      features, so they receive the training-mean prediction.

    Unlike NeuralBench, all training cases are used. NeuralBench subsamples
    to at most 20,000, stratified by class, to limit memory and because the
    iterative Riemannian mean failed on one very large task; the metric
    fallback above covers that failure.

    Parameters
    ----------
    sfreq : float
        Sampling frequency of the input in Hz. Required when ``preprocess`` is
        True.
    preprocess : bool, default=True
        If True, apply ``NeuralBenchPreprocessor`` (without clamping) first.
    cov_estimator : str, default="oas"
        Covariance estimator for ``pyriemann.estimation.Covariances``.
    shrinkage : float, default=0.1
        Shrinkage for ``pyriemann.estimation.Shrinkage``.
    metric : str, default="riemann"
        First metric tried for ``pyriemann.tangentspace.TangentSpace``.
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

    _tags = {
        "X_inner_type": "numpy3D",
        "capability:multivariate": True,
        "capability:multithreading": True,
        "algorithm_type": "feature",
    }

    def __init__(
        self,
        sfreq: float | None = None,
        preprocess: bool = True,
        cov_estimator: str = "oas",
        shrinkage: float = 0.1,
        metric: str = "riemann",
        Cs: tuple = _LR_CS,
        cv: int = 5,
        min_trial_variance: float = 1e-8,
        n_jobs: int = 1,
        random_state: int | None = None,
    ):
        self.sfreq = sfreq
        self.preprocess = preprocess
        self.cov_estimator = cov_estimator
        self.shrinkage = shrinkage
        self.metric = metric
        self.Cs = Cs
        self.cv = cv
        self.min_trial_variance = min_trial_variance
        self.n_jobs = n_jobs
        self.random_state = random_state
        super().__init__()

    def _fit(self, X, y):
        if self.preprocess:
            self.preprocessor_ = NeuralBenchPreprocessor(sfreq=self.sfreq, clamp=None)
            X = self.preprocessor_.fit_transform(X)

        variance = X.reshape(X.shape[0], -1).var(axis=1)
        keep = variance > self.min_trial_variance
        X, y = X[keep], y[keep]
        self.n_dropped_ = int((~keep).sum())

        error = None
        for metric in dict.fromkeys([self.metric, "logeuclid", "euclid"]):
            try:
                self.pipeline_ = self._build_pipeline(metric).fit(X, y)
                self.metric_ = metric
                return self
            except ValueError as err:
                if "positive definite" not in str(err):
                    raise
                error = err
        raise error

    def _predict_proba(self, X):
        if self.preprocess:
            X = self.preprocessor_.transform(X)
        features = X
        for _, step in self.pipeline_.steps[:-1]:
            features = step.transform(features)
        features = np.nan_to_num(features, nan=0.0, posinf=0.0, neginf=0.0)
        final = self.pipeline_.steps[-1][1]
        # final.classes_ are the labels seen in fit, in the same sorted order
        # as self.classes_ unless dropping flat cases removed a class
        proba = np.zeros((len(X), self.n_classes_))
        columns = [self._class_dictionary[c] for c in final.classes_]
        proba[:, columns] = final.predict_proba(features)
        return proba

    def _predict(self, X):
        proba = self._predict_proba(X)
        rng = check_random_state(self.random_state)
        return np.array(
            [
                self.classes_[int(rng.choice(np.flatnonzero(p == p.max())))]
                for p in proba
            ]
        )

    def _build_pipeline(self, metric):
        from pyriemann.estimation import Covariances, Shrinkage
        from pyriemann.tangentspace import TangentSpace
        from sklearn.pipeline import make_pipeline
        from sklearn.preprocessing import StandardScaler

        return make_pipeline(
            Covariances(estimator=self.cov_estimator),
            Shrinkage(shrinkage=self.shrinkage),
            TangentSpace(metric=metric),
            StandardScaler(),
            self._lr_head(),
        )

    def _lr_head(self):
        from sklearn.linear_model import LogisticRegressionCV

        return LogisticRegressionCV(
            Cs=list(self.Cs),
            cv=self.cv,
            max_iter=1000,
            class_weight="balanced",
            scoring="accuracy",
            n_jobs=check_n_jobs(self.n_jobs),
        )

    @classmethod
    def _get_test_params(cls, parameter_set="default"):
        return [
            {"sfreq": 100.0, "Cs": (0.1, 1.0), "cv": 2, "random_state": 0},
            {"preprocess": False, "Cs": (1.0,), "cv": 2, "random_state": 0},
        ]


class NeuralBenchXdawnTSLRClassifier(NeuralBenchTSLRClassifier):
    """Xdawn covariances and tangent space LR, as NeuralBench's XdawnTsLR.

    The pipeline is ``XdawnCovariances(lwf, nfilter=4) -> Shrinkage(0.1) ->
    TangentSpace(riemann) -> StandardScaler -> LogisticRegressionCV``, on data
    preprocessed as for ``NeuralBenchTSLRClassifier``. It follows NeuralBench's
    ``XdawnTsLR`` (``neuralbench/baselines.py``), its standard ERP baseline.
    The Xdawn filters are computed for one target class, by default the
    smallest class, which in ERP problems is usually the class that evokes the
    response (for example the target flashes of a P300 speller).

    Fitting, flat-case dropping, the metric fallback and prediction are as in
    ``NeuralBenchTSLRClassifier``.

    Parameters
    ----------
    sfreq : float
        Sampling frequency of the input in Hz. Required when ``preprocess`` is
        True.
    preprocess : bool, default=True
        If True, apply ``NeuralBenchPreprocessor`` (without clamping) first.
    nfilter : int, default=4
        Number of Xdawn spatial filters.
    target_class : label or None, default=None
        Class for which the Xdawn filters are computed. If None, the smallest
        class in the training data (the first in sorted order on a tie).
    cov_estimator : str, default="lwf"
        Covariance estimator for ``XdawnCovariances``.
    shrinkage : float, default=0.1
        Shrinkage for ``pyriemann.estimation.Shrinkage``.
    metric : str, default="riemann"
        First metric tried for ``pyriemann.tangentspace.TangentSpace``.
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

    Attributes
    ----------
    target_class_ : label
        The class the Xdawn filters were computed for.
    """

    # pyriemann's Xdawn needs at least two channels
    _tags = {"capability:univariate": False}

    def __init__(
        self,
        sfreq: float | None = None,
        preprocess: bool = True,
        nfilter: int = 4,
        target_class=None,
        cov_estimator: str = "lwf",
        shrinkage: float = 0.1,
        metric: str = "riemann",
        Cs: tuple = _LR_CS,
        cv: int = 5,
        min_trial_variance: float = 1e-8,
        n_jobs: int = 1,
        random_state: int | None = None,
    ):
        self.nfilter = nfilter
        self.target_class = target_class
        super().__init__(
            sfreq=sfreq,
            preprocess=preprocess,
            cov_estimator=cov_estimator,
            shrinkage=shrinkage,
            metric=metric,
            Cs=Cs,
            cv=cv,
            min_trial_variance=min_trial_variance,
            n_jobs=n_jobs,
            random_state=random_state,
        )

    def _fit(self, X, y):
        if self.target_class is None:
            labels, counts = np.unique(y, return_counts=True)
            self.target_class_ = labels[int(np.argmin(counts))]
        elif self.target_class in self.classes_:
            self.target_class_ = self.target_class
        else:
            raise ValueError(f"target_class {self.target_class!r} is not a class in y.")
        return super()._fit(X, y)

    def _build_pipeline(self, metric):
        from pyriemann.estimation import Shrinkage, XdawnCovariances
        from pyriemann.tangentspace import TangentSpace
        from sklearn.pipeline import make_pipeline
        from sklearn.preprocessing import StandardScaler

        return make_pipeline(
            XdawnCovariances(
                nfilter=self.nfilter,
                classes=[self.target_class_],
                estimator=self.cov_estimator,
            ),
            Shrinkage(shrinkage=self.shrinkage),
            TangentSpace(metric=metric),
            StandardScaler(),
            self._lr_head(),
        )

    @classmethod
    def _get_test_params(cls, parameter_set="default"):
        return [
            {"sfreq": 100.0, "nfilter": 1, "Cs": (0.1, 1.0), "cv": 2},
            {"preprocess": False, "nfilter": 1, "Cs": (1.0,), "cv": 2},
        ]
