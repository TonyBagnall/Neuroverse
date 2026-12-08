"""Reproduce the paper's TS-LR subject covariance adaptation experiment."""

from pathlib import Path
from tempfile import NamedTemporaryFile

import numpy as np
import pandas as pd
from scipy.stats import wilcoxon
from sklearn.metrics import balanced_accuracy_score, log_loss
from sklearn.pipeline import make_pipeline
from sklearn.utils import check_random_state

from neuroverse.datasets import by_type, load_eeg_classification, metadata
from neuroverse.experiments.paper_report import _load_test
from neuroverse.experiments.reproduce import _published_dir


def _centre(covariances, groups, *, riemannian=True):
    from pyriemann.utils.base import invsqrtm
    from pyriemann.utils.mean import mean_riemann

    centred = np.empty_like(covariances)
    for subject in np.unique(groups):
        selected = groups == subject
        covariance = covariances[selected]
        mean = mean_riemann(covariance) if riemannian else covariance.mean(axis=0)
        whitening = invsqrtm(mean)
        centred[selected] = whitening @ covariance @ whitening
    return centred


def run_recentring(problem, data_root, output):
    """Fit both variants with the archived split and write the original NPZ schema."""
    from neuroverse.classification import get_classifier
    from neuroverse.classification.feature_based._preprocessing import (
        NeuralBenchPreprocessor,
    )

    train, y_train, test, y_test = load_eeg_classification(problem, data_root)
    folder = data_root / problem
    train_groups, test_groups = [
        np.array(
            (folder / f"{problem}_id_{part}.txt").read_text(encoding="utf-8").split()
        )
        for part in ("TRAIN", "TEST")
    ]
    estimator = get_classifier("TS-LR", problem)
    preprocessor = NeuralBenchPreprocessor(sfreq=estimator.sfreq, clamp=None)
    train = preprocessor.fit_transform(train)
    test = preprocessor.transform(test)
    keep = train.reshape(len(train), -1).var(axis=1) > estimator.min_trial_variance
    classes = np.unique(y_train)
    y = np.searchsorted(classes, y_train[keep])
    pipeline = estimator._build_pipeline("riemann")
    covariances = make_pipeline(*[step for _, step in pipeline.steps[:2]])
    cov_train = covariances.fit_transform(train[keep])
    cov_test = covariances.fit_transform(test)

    def classify(training, testing):
        for metric in ("riemann", "logeuclid", "euclid"):
            steps = estimator._build_pipeline(metric).steps[2:]
            features = make_pipeline(*[step for _, step in steps[:-1]])
            head = steps[-1][1]
            try:
                head.fit(features.fit_transform(training), y)
                x = np.nan_to_num(
                    features.transform(testing), nan=0.0, posinf=0.0, neginf=0.0
                )
                probabilities = np.zeros((len(x), len(classes)))
                probabilities[:, head.classes_] = head.predict_proba(x)
                return probabilities, metric
            except ValueError as error:
                if "positive definite" not in str(error) or metric == "euclid":
                    raise

    plain, metric_plain = classify(cov_train, cov_test)
    try:
        recentred, metric_rc = classify(
            _centre(cov_train, train_groups[keep]), _centre(cov_test, test_groups)
        )
    except ValueError:
        recentred, metric_rc = classify(
            _centre(cov_train, train_groups[keep], riemannian=False),
            _centre(cov_test, test_groups, riemannian=False),
        )
        metric_rc = "euclid-mean+" + metric_rc

    output.mkdir(parents=True, exist_ok=True)
    target = output / f"{problem}.npz"
    with NamedTemporaryFile(dir=output, suffix=".npz", delete=False) as file:
        temporary = Path(file.name)
        try:
            np.savez_compressed(
                file,
                y_test=np.asarray(y_test, dtype=str),
                classes=classes.astype(str),
                proba_plain=plain,
                proba_rc=recentred,
                metric_plain=metric_plain,
                metric_rc=metric_rc,
                n_dropped=int((~keep).sum()),
            )
            file.close()
            temporary.replace(target)
        finally:
            file.close()
            temporary.unlink(missing_ok=True)


def _scores(y, probabilities, classes):
    rng = check_random_state(0)
    predictions = classes[
        [rng.choice(np.flatnonzero(row == row.max())) for row in probabilities]
    ]
    loss = log_loss(
        np.searchsorted(classes, y),
        np.clip(probabilities, 1e-15, 1),
        labels=np.arange(len(classes)),
    )
    return balanced_accuracy_score(y, predictions), loss


def write_recentring_report(main, recentre, out):
    """Compare the paired TS-LR variants and report HC2 and REVE as references."""
    rows = []
    info = metadata()
    for problem in by_type("Core90"):
        with np.load(recentre / f"{problem}.npz", allow_pickle=False) as result:
            y, classes = result["y_test"], result["classes"]
            plain = _scores(y, result["proba_plain"], classes)
            adapted = _scores(y, result["proba_rc"], classes)
        reference = []
        for name in ("HC2", "REVE"):
            path = _published_dir(main, name, problem)
            if path is None:
                raise FileNotFoundError(
                    f"{problem}/{name}: main-study result is missing"
                )
            reference.append(_load_test(path).balanced_accuracy)
        rows.append(
            (problem, info.loc[problem, "family"], *plain, *adapted, *reference)
        )
    frame = pd.DataFrame(
        rows,
        columns=[
            "problem",
            "family",
            "plain_balacc",
            "plain_logloss",
            "recentred_balacc",
            "recentred_logloss",
            "hc2_balacc",
            "reve_balacc",
        ],
    )
    lines = [
        r"% Generated by neuroverse.experiments.reproduce recentre-report.",
        r"\begin{table}[!htbp]",
        r"\centering",
        r"\caption{TS-LR with and without subject covariance re-centring, with HC2 and REVE for reference.}",
        r"\label{tab:recentre}",
        r"\begin{tabular}{lcccccccc}",
        r"\toprule",
        r"Problems & Plain & Re-centred & Plain & Re-centred & Up/down & $p$ & HC2 & REVE \\",
        r"\midrule",
    ]
    for family, label in [
        ("BCI", "Motor imagery"),
        ("Clinical", "Clinical"),
        ("Cognitive", "Cognitive"),
        (None, "All"),
    ]:
        section = frame if family is None else frame[frame["family"] == family]
        mean = section.drop(columns=["problem", "family"]).mean()
        delta = section["recentred_balacc"] - section["plain_balacc"]
        p_value = wilcoxon(delta).pvalue if delta.ne(0).any() else 1.0
        p = "$<0.001$" if p_value < 0.001 else f"{p_value:.3f}"
        lines.append(
            f"{label} ({len(section)}) & {mean['plain_balacc']:.3f} & {mean['recentred_balacc']:.3f} "
            f"& {mean['plain_logloss']:.3f} & {mean['recentred_logloss']:.3f} "
            f"& {delta.gt(0).sum()}/{delta.lt(0).sum()} & {p} & {mean['hc2_balacc']:.3f} "
            rf"& {mean['reve_balacc']:.3f} \\"
        )
    lines.extend([r"\bottomrule", r"\end{tabular}", r"\end{table}", ""])
    tables = out / "sections" / "tables"
    tables.mkdir(parents=True, exist_ok=True)
    frame.to_csv(out / "recentre-scores.csv", index=False)
    (tables / "t_recentre.tex").write_text("\n".join(lines), encoding="utf-8")
