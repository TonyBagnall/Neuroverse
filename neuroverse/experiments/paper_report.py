"""Regenerate the main JNE comparison from tsml-eval prediction files."""

import warnings
from pathlib import Path

import numpy as np
import pandas as pd
from sklearn.metrics import balanced_accuracy_score, log_loss

from neuroverse.classification import PAPER_CLASSIFIERS
from neuroverse.datasets import by_type, metadata
from neuroverse.estimators import HEADLINE_ESTIMATORS
from neuroverse.experiments.ingest import RAW_TO_EXPORT_ESTIMATOR
from neuroverse.experiments.reproduce import HC2_COMPONENTS, _published_dir

METRICS = {
    "accuracy": "Acc",
    "balacc": "BalAcc",
    "logloss": "LogLoss",
    "auroc": "AUROC",
}
PAPER_NAMES = {"TMSANet": "TMSA-Net", "GCNsNet": "GCNs-Net"}
GROUPS = {
    "time_series": "General time series",
    "feature_based": "EEG feature-based",
    "deep_learning": "Deep learning",
    "foundation_models": "Foundation models",
}
TIME_UNIT = {
    "SECONDS": 1,
    "MILLISECONDS": 1e-3,
    "MICROSECONDS": 1e-6,
    "NANOSECONDS": 1e-9,
}


def _load_scores(root):
    from tsml_eval.evaluation.storage import load_classifier_results

    problems = by_type("Core90")
    paths = {
        (d, c): _published_dir(root, c, d) for d in problems for c in PAPER_CLASSIFIERS
    }
    missing = [f"{d}/{c}" for (d, c), path in paths.items() if path is None]
    for d in problems:
        test = paths[d, "Arsenal"]
        if test is not None and not test.with_name("trainResample0.csv").is_file():
            missing.append(f"{d}/Arsenal/train")
    if missing:
        raise ValueError(
            f"Missing paper prediction files ({len(missing)}): {', '.join(missing)}"
        )

    rows, timings = [], []
    info = metadata()
    for problem in problems:
        arsenal = paths[problem, "Arsenal"]
        train = load_classifier_results(
            arsenal.with_name("trainResample0.csv"),
            calculate_stats=False,
            verify_values=False,
        )
        test = _load_test(arsenal)
        train_labels = np.asarray(train.class_labels, dtype=int)
        y = np.asarray(test.class_labels, dtype=int)
        n_train, n_test, n_classes = info.loc[
            problem, ["train_size", "test_size", "classes"]
        ]
        if (len(train_labels), len(y), test.n_classes) != (n_train, n_test, n_classes):
            raise ValueError(
                f"{problem}: Arsenal result dimensions differ from the paper archive"
            )
        prior = np.bincount(train_labels, minlength=n_classes) / len(train_labels)
        predictions = np.full(len(y), prior.argmax())
        probabilities = np.broadcast_to(np.clip(prior, 1e-15, 1), (len(y), n_classes))
        rows.append(
            (
                problem,
                "Majority",
                np.mean(predictions == y),
                balanced_accuracy_score(y, predictions),
                log_loss(y, probabilities, labels=np.arange(n_classes)),
                0.5,
            )
        )
        for name in PAPER_CLASSIFIERS:
            result = test if name == "Arsenal" else _load_test(paths[problem, name])
            if result.n_classes != n_classes or not np.array_equal(
                y, result.class_labels
            ):
                raise ValueError(f"{problem}/{name}: test labels differ from Arsenal")
            rows.append(
                (
                    problem,
                    name,
                    result.accuracy,
                    result.balanced_accuracy,
                    result.log_loss,
                    result.auroc_score,
                )
            )
            if name == "HC2":
                component_files = [
                    root / component / "Predictions" / problem / "testResample0.csv"
                    for component in HC2_COMPONENTS
                ]
                if all(path.is_file() for path in component_files):
                    components = [
                        load_classifier_results(
                            path, calculate_stats=False, verify_values=False
                        )
                        for path in component_files
                    ]
                    fit, predict = np.sum(
                        [_time(record) for record in components], axis=0
                    )
                else:
                    fit, predict = _time(result)
            else:
                fit, predict = _time(result)
            timings.append((problem, name, fit, predict / n_test))
    frame = pd.DataFrame(rows, columns=["problem", "classifier", *METRICS])
    if not np.isfinite(frame[list(METRICS)]).all().all():
        raise ValueError("Some Core90 prediction files did not produce finite metrics")
    return frame, pd.DataFrame(
        timings, columns=["problem", "classifier", "fit_s", "predict_s_per_case"]
    )


def _load_test(path):
    from tsml_eval.evaluation.storage import load_classifier_results

    with warnings.catch_warnings():
        warnings.filterwarnings("ignore", message="The y_prob values do not sum to one")
        return load_classifier_results(path, calculate_stats=True, verify_values=False)


def _time(result):
    unit = TIME_UNIT[result.time_unit.upper()]
    fit = result.fit_time if result.fit_time > 0 else result.fit_and_estimate_time
    return fit * unit if fit > 0 else np.nan, (
        result.predict_time * unit if result.predict_time > 0 else np.nan
    )


def _league(frame):
    names = [*PAPER_CLASSIFIERS, "Majority"]
    columns = {}
    for metric in METRICS:
        values = frame.pivot(index="problem", columns="classifier", values=metric)[
            names
        ]
        columns[f"mean_{metric}"] = values.mean()
        columns[f"rank_{metric}"] = values.rank(
            axis=1, ascending=metric == "logloss"
        ).mean()
    return pd.DataFrame(columns).rename_axis("classifier")


def _write_table(league, subset, scope, out):
    means = [f"mean_{m}" for m in METRICS]
    ranks = [f"rank_{m}" for m in METRICS]
    best = {
        key: league[key].min()
        if key in ranks or key == "mean_logloss"
        else league[key].max()
        for key in means + ranks
    }
    lines = [
        r"% Generated by neuroverse.experiments.reproduce report.",
        r"\begin{table*}",
        r"\centering",
        rf"\caption{{Mean scores and average ranks on the {scope}.}}",
        rf"\label{{tab:{subset}_league}}",
        r"\begin{tabular}{lrrrrrrrr}",
        r"\toprule",
        r" & \multicolumn{4}{c}{Mean} & \multicolumn{4}{c}{Average rank} \\",
        "Classifier & " + " & ".join(list(METRICS.values()) * 2) + r" \\",
    ]
    last_family = None
    for name, row in league.iterrows():
        family = PAPER_CLASSIFIERS[name][0] if name in PAPER_CLASSIFIERS else "baseline"
        if family != last_family:
            heading = GROUPS.get(family, "Baseline")
            lines.extend(
                [r"\midrule", rf"\multicolumn{{9}}{{l}}{{\textit{{{heading}}}}} \\"]
            )
            last_family = family
        fields = []
        for key in means + ranks:
            value = f"{row[key]:.2f}" if key in ranks else f"{row[key]:.3f}"
            fields.append(rf"\textbf{{{value}}}" if row[key] == best[key] else value)
        lines.append(" & ".join([PAPER_NAMES.get(name, name), *fields]) + r" \\")
    lines.extend([r"\bottomrule", r"\end{tabular}", r"\end{table*}", ""])
    (out / f"t_{subset}_league.tex").write_text("\n".join(lines), encoding="utf-8")


def _write_diagrams(frame, subsets, ranked, out):
    import matplotlib

    matplotlib.use("Agg")
    from aeon.visualisation import plot_critical_difference
    from matplotlib import pyplot as plt

    selected = {
        name
        for family in GROUPS
        for name in sorted(
            (n for n, (f, _) in PAPER_CLASSIFIERS.items() if f == family),
            key=ranked["rank_accuracy"].loc.__getitem__,
        )[:2]
    }
    order = [
        "HC2",
        "MR-Hydra",
        "STC",
        "Arsenal",
        "CoSpectra-LR",
        "xDAWN-TS-LR",
        "TS-LR",
        "DE-LR",
        "EEGNeX",
        "TMSANet",
        "TCFormer",
        "GCNsNet",
        "LaBraM",
        "CBraMod",
        "REVE",
        "LUNA",
    ]
    names = [name for name in order if name in selected]
    for subset, (problems, _) in subsets.items():
        scores = frame[frame["problem"].isin(problems)]
        stem = "all" if subset == "main" else subset
        for metric in METRICS:
            values = scores.pivot(index="problem", columns="classifier", values=metric)[
                names
            ]
            fig, _ = plot_critical_difference(
                values.to_numpy(),
                [PAPER_NAMES.get(n, n) for n in names],
                lower_better=metric == "logloss",
                alpha=0.05,
            )
            fig.savefig(out / f"cd_{stem}8_{metric}.pdf", bbox_inches="tight")
            plt.close(fig)


def _write_comparison_plots(gains, timings, ranked, out):
    from matplotlib import pyplot as plt

    families = {
        "BCI": "Motor imagery",
        "Clinical": "Clinical",
        "Cognitive": "Cognitive",
    }
    columns = ["accuracy_gain_pp", "balacc_gain_pp"]
    scores = gains[columns].to_numpy()
    bins = np.arange(
        5 * np.floor(scores.min() / 5), 5 * np.ceil(scores.max() / 5) + 5, 5
    )
    figure, axes = plt.subplots(
        1, 2, figsize=(7, 3), sharex=True, sharey=True, layout="constrained"
    )
    for column, axis, title in zip(columns, axes, ["Accuracy", "Balanced accuracy"]):
        axis.hist(
            [gains.loc[gains["family"] == key, column] for key in families],
            bins=bins,
            stacked=True,
            label=list(families.values()),
            edgecolor="white",
        )
        axis.axvline(0, color="grey", linestyle="--")
        axis.set_title(title)
    axes[0].set_ylabel("Number of problems")
    axes[0].legend(frameon=False, fontsize="small")
    figure.supxlabel("Improvement over majority (percentage points)")
    figure.savefig(out / "best_vs_majority.pdf")
    plt.close(figure)

    figure, axes = plt.subplots(1, 2, figsize=(8, 4), sharey=True, layout="constrained")
    for metric, axis, title in zip(
        ("fit_s", "predict_s_per_case"),
        axes,
        ("Median fit time (s)", "Median prediction time per case (s)"),
    ):
        for family, group in GROUPS.items():
            names = [
                name
                for name, (method, _) in PAPER_CLASSIFIERS.items()
                if method == family
            ]
            points = timings.loc[names, metric]
            points = points[points.notna() & points.gt(0)]
            axis.scatter(
                points, ranked.loc[points.index, "mean_balacc"], label=group, s=14
            )
            for name, time in points.items():
                y = ranked.loc[name, "mean_balacc"]
                axis.annotate(
                    PAPER_NAMES.get(name, name),
                    (time, y),
                    xytext=(2, 3),
                    textcoords="offset points",
                    fontsize=6,
                )
        axis.set_xscale("log")
        axis.set_xlabel(title)
    axes[0].set_ylabel("Mean balanced accuracy")
    axes[1].legend(fontsize="x-small", frameon=False)
    figure.savefig(out / "accuracy_cost.pdf")
    plt.close(figure)


def write_paper_report(root: Path, out: Path, *, plots=False):
    """Generate Core90 league tables, per-problem scores, and optional CD diagrams."""
    frame, timings = _load_scores(root)
    problems = by_type("Core90")
    info = metadata().loc[problems]
    subsets = {
        "main": (problems, "90 problems"),
        "mi": (info.index[info["family"] == "BCI"], "30 motor imagery problems"),
        "clinical": (info.index[info["family"] == "Clinical"], "30 clinical problems"),
        "cognitive": (
            info.index[info["family"] == "Cognitive"],
            "30 cognitive problems",
        ),
    }
    tables = out / "sections" / "tables"
    tables.mkdir(parents=True, exist_ok=True)
    frame.to_csv(out / "paper-scores.csv", index=False)
    timings.to_csv(out / "paper-timings.csv", index=False)
    timing_summary = timings.groupby("classifier")[["fit_s", "predict_s_per_case"]].agg(
        ["median", "max"]
    )
    timing_summary.to_csv(out / "paper-timing-summary.csv")
    majority = frame[frame["classifier"] == "Majority"].set_index("problem")
    best = (
        frame[frame["classifier"] != "Majority"]
        .groupby("problem")[["accuracy", "balacc"]]
        .max()
    )
    gains = 100 * (best - majority[best.columns])
    gains = gains.rename(
        columns={metric: f"{metric}_gain_pp" for metric in gains.columns}
    )
    gains["family"] = info["family"]
    gains.to_csv(out / "best-vs-majority.csv")
    for subset, (selected, scope) in subsets.items():
        league = _league(frame[frame["problem"].isin(selected)])
        league.to_csv(out / f"paper-{subset}-league.csv", float_format="%.12g")
        _write_table(league, subset, scope, tables)
        if subset == "main":
            archived = league.copy()
            ids = {
                name: RAW_TO_EXPORT_ESTIMATOR.get(label, label)
                for name, (_, label) in PAPER_CLASSIFIERS.items()
            }
            ids["Majority"] = "Default"
            archived.insert(0, "neuroverse_id", archived.index.map(ids))
            archived.insert(1, "problems", len(selected))
            archive_order = [*HEADLINE_ESTIMATORS, "Default"]
            archived = archived.sort_values(
                "neuroverse_id", key=lambda index: index.map(archive_order.index)
            )
            archived.to_csv(out / "paper-core90.csv", float_format="%.12g")
    if plots:
        figures = out / "figures"
        figures.mkdir(exist_ok=True)
        league = _league(frame)
        _write_diagrams(frame, subsets, league, figures)
        _write_comparison_plots(
            gains,
            timings.groupby("classifier").median(numeric_only=True),
            league,
            figures,
        )
