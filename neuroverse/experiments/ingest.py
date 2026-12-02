"""Turn raw tsml-eval prediction files into the result files used here.

Two result layouts are supported across the repository:

1. **Wide summary layout** (default in ``results/neuroverse`` for the 115-problem,
   86-classifier study, storing all 118 registered configurations)::

       results/neuroverse/accuracy.csv
       results/neuroverse/balacc.csv
       results/neuroverse/auroc.csv
       results/neuroverse/logloss.csv
       results/neuroverse/classifiers.csv
       results/neuroverse/datasets.csv

   Each metric file holds one row per dataset and one column per classifier.

2. **Multiverse per-estimator layout** (used in ``results/neuroverse_paper_2026``
   and ``aeon-toolkit/multiverse``)::

       results/<archive>/<classifier>/<classifier>_<metric>.csv

   Each file holds one row per dataset and one column per resample, labelled
   ``Resamples:``.

:func:`export_wide_snapshot` builds the wide summary directly from a
``tsml-eval`` category directory tree (``<family>/<classifier>/Predictions/<dataset>/testResample0.csv``),
and :func:`wide_to_multiverse` / :func:`multiverse_to_wide` convert losslessly
between the two layouts.
"""

from __future__ import annotations

__all__ = [
    "ingest",
    "ingest_default",
    "export_wide_snapshot",
    "compute_default_from_predictions",
    "write_paper_core90_summary",
    "wide_to_multiverse",
    "multiverse_to_wide",
]

import argparse
import re
import shutil
import warnings
from pathlib import Path

import numpy as np
import pandas as pd

from neuroverse.datasets import (
    DATASET_RECORDING_METADATA,
    LEGACY_DATASET_NAMES,
    SHARED_COHORTS,
    STUDY_TAXONOMY,
    metadata,
    neuroverse,
    neuroverse_90,
    neuroverse_114,
)
from neuroverse.estimators import BAKEOFF_ESTIMATORS, HEADLINE_ESTIMATORS

# metric name used in the file name -> attribute on a tsml-eval results object
metrics = {
    "accuracy": "accuracy",
    "balacc": "balanced_accuracy",
    "auroc": "auroc_score",
    "f1": "f1_score",
    "logloss": "log_loss",
    "sensitivity": "sensitivity",
    "specificity": "specificity",
}

WIDE_METRICS = ("accuracy", "balacc", "logloss", "auroc")

# Timings are written beside the metrics in Multiverse layout but kept out of
# the leaderboard: the deep learners ran on GPU and the rest on CPU, so they do
# not compare. Both are in milliseconds, as tsml-eval records them.
timings = {
    "fittime": "fit_time",
    "predicttime": "predict_time",
}

# name used here -> directory name in the 2026 paper raw results, where different
SOURCE_CLASSIFIERS = {
    "ROCKET": "rocket",
    "MiniROCKET": "minirocket",
    "QUANT": "quant",
    "FreshPRINCE": "freshprince",
    "RandomForest": "randomforest",
    "LogisticRegression": "logisticregression",
}
SOURCE_DATASETS = {
    "EpilepticSeizures": "Epilepsy",
    "ImaginedDominantHandRest": "LowCost",
    "ImaginedSitStand": "SitStand",
    "ParkinsonsShortInterval": "ShortIntervalTask",
    "DementiaPhotic": "PhotoStimulation",
}

DEFAULT_SKIP_ESTIMATORS = frozenset({"STC"})
DEFAULT_KEEP_HYBRID = frozenset({"HC2-500-pc", "HC2-noTDE-500-pc"})
RAW_TO_EXPORT_ESTIMATOR = {
    "HC2-noTDE-500-pc": "HC2",
    "DrCIF-500": "DrCIF",
    "DrCIF": "DrCIF-200",
    "STC-aeon": "STC",
    "IT": "InceptionTime",
    "LaBraM-FT-mid16": "LaBraM-FT",
}
FALLBACK_SOURCE_ESTIMATORS = frozenset({"LaBraM-FT-mid16"})
DROPPED_FROM_REGISTRY = frozenset(
    {"TRCSP-LDA-MOABB", "SSTDPN-NB", "FBLightConvNet-NB", "SleepStagerChambon2018-NB"}
)

results_path = Path(__file__).resolve().parents[2] / "results" / "neuroverse"


def _prediction_file(classifier, predictions_path, dataset, resample):
    """Locate one raw prediction file, allowing for the names the runs used."""
    return (
        Path(predictions_path)
        / SOURCE_CLASSIFIERS.get(classifier, classifier)
        / "Predictions"
        / SOURCE_DATASETS.get(dataset, dataset)
        / f"testResample{resample}.csv"
    )


def _write(classifier, datasets, scores, resample, out_root=None):
    """Write one file per column of scores, each with a row per dataset."""
    out = (results_path if out_root is None else Path(out_root)) / classifier
    out.mkdir(parents=True, exist_ok=True)
    for name, values in scores.items():
        series = pd.Series(values, index=datasets)
        series.index.name = "Resamples:"
        series.name = str(resample)
        series.to_csv(out / f"{classifier}_{name}.csv", float_format="%.6f")


def _score_prediction_csv(path: Path) -> tuple[float, float, float, float]:
    """Compute ``(accuracy, balacc, logloss, auroc)`` from a tsml-eval CSV."""
    from sklearn.metrics import log_loss, roc_auc_score

    lines = path.read_text(encoding="utf-8", errors="ignore").splitlines()
    match = re.search(r"Encoder dictionary: \{(.*?)\}", lines[0]) if lines else None
    rows = [line.split(",") for line in lines[3:] if line.strip()]
    if not rows:
        raise ValueError(f"empty prediction rows in {path}")

    y_true = np.array([row[0] for row in rows])
    y_pred = np.array([row[1] for row in rows])
    acc = float(np.mean(y_true == y_pred))
    bal = float(np.mean([np.mean(y_pred[y_true == cls] == cls) for cls in np.unique(y_true)]))
    loss = float("nan")
    auroc = float("nan")

    try:
        n_classes = int(lines[2].split(",")[5])
        probs = np.array([[float(x) for x in row[3 : 3 + n_classes]] for row in rows])
        enc = (
            {
                key: int(val)
                for key, val in re.findall(
                    r"(?:np\.str_\()?'([^']*)'\)?:\s*(\d+)", match.group(1)
                )
            }
            if match
            else {}
        )
        if all(label.isdecimal() and int(label) < n_classes for label in y_true):
            idx = y_true.astype(int)
        else:
            if not all(label in enc for label in y_true):
                enc = {
                    label: idx
                    for idx, label in enumerate(sorted(set(y_true) | set(y_pred)))
                }
            idx = np.array([enc[label] for label in y_true])
        # Match the rounding tolerance of the paper's tsml-eval result reader.
        probs[(probs > 1) & (probs <= 1 + 1e-9)] = 1
        probs[(probs < 0) & (probs >= -1e-9)] = 0
        with warnings.catch_warnings():
            # The paper's tsml-eval reader allows rounding in stored probabilities.
            warnings.filterwarnings("ignore", message="The y_prob values do not sum to one")
            loss = float(log_loss(idx, probs, labels=np.arange(n_classes)))
        present, counts = np.unique(idx, return_counts=True)
        if len(present) == 2 and n_classes == 2:
            auroc = float(roc_auc_score(idx, probs[:, 1]))
        elif len(present) == n_classes and n_classes > 2:
            auroc = float(roc_auc_score(idx, probs, multi_class="ovr", average="weighted"))
        elif len(present) > 1:
            auroc = float(np.average(
                [roc_auc_score(idx == cls, probs[:, cls]) for cls in present], weights=counts
            ))
    except (IndexError, KeyError, ValueError):
        pass

    return acc, bal, loss, auroc


def export_wide_snapshot(
    raw_results_dir: Path | str,
    output_dir: Path | str = results_path,
    datasets: list[str] | None = None,
    skip_estimators=DEFAULT_SKIP_ESTIMATORS,
    keep_hybrid=DEFAULT_KEEP_HYBRID,
    rename_estimators=RAW_TO_EXPORT_ESTIMATOR,
    resample: int = 0,
    include_default: bool = True,
) -> pd.DataFrame:
    """Export wide ``dataset x classifier`` CSVs from a ``tsml-eval`` results root.

    Parameters
    ----------
    raw_results_dir : Path or str
        Root directory organised as
        ``<family>/<classifier>/Predictions/<dataset>/testResample<id>.csv``.
    output_dir : Path or str
        Target directory for ``accuracy.csv``, ``balacc.csv``, ``logloss.csv``,
        ``auroc.csv``, ``classifiers.csv``, and ``datasets.csv``.
    datasets : list of str or None
        Problems to export. Defaults to :data:`neuroverse.datasets.neuroverse_114`
        so both the primary 90-problem ``30/30/30`` benchmark and the extended
        114-problem scalp EEG tabs are stored in the wide CSVs.
    skip_estimators : collection of str
        Superseded raw estimator directory names to ignore before renaming.
    keep_hybrid : collection of str
        Allowed raw directory names inside ``Hybrid``.
    rename_estimators : mapping of str -> str
        Mapping from raw ``tsml-eval`` directory names to exported Neuroverse
        classifier names (e.g. ``HC2-noTDE-500-pc -> HC2``, ``DrCIF-500 -> DrCIF``,
        ``STC-aeon -> STC``, ``IT -> InceptionTime``).
    resample : int, default=0
        Resample index to read.
    include_default : bool, default=True
        Whether to also compute ``Default/Default_<metric>.csv`` from training
        class proportions and the corresponding held-out labels.

    Returns
    -------
    pd.DataFrame
        Long-form table of exported scores.
    """
    raw_root = Path(raw_results_dir)
    out = Path(output_dir)
    selected = list(neuroverse_114 if datasets is None else datasets)
    selected_set = set(selected)
    skip_set = set(skip_estimators)
    hybrid_set = set(keep_hybrid)
    rename_map = dict(rename_estimators or {})

    records = []
    pattern = f"*/*/Predictions/*/testResample{resample}.csv"
    for pred_file in raw_root.glob(pattern):
        category, raw_estimator, _, raw_dataset = pred_file.parts[-5:-1]
        dataset = LEGACY_DATASET_NAMES.get(raw_dataset, raw_dataset)
        if (
            category.startswith("_")
            or category == "NBack"
            or dataset not in selected_set
            or raw_estimator in skip_set
        ):
            continue
        if category == "Hybrid" and raw_estimator not in hybrid_set:
            continue
        exported_estimator = rename_map.get(raw_estimator, raw_estimator)
        acc, bal, ll, auc = _score_prediction_csv(pred_file)
        is_primary_source = raw_estimator not in FALLBACK_SOURCE_ESTIMATORS
        is_canonical_dir = raw_dataset == dataset
        records.append(
            (
                category,
                exported_estimator,
                raw_estimator,
                dataset,
                is_primary_source,
                is_canonical_dir,
                acc,
                bal,
                ll,
                auc,
            )
        )

    frame = pd.DataFrame(
        records,
        columns=[
            "family",
            "classifier",
            "source_classifier",
            "dataset",
            "_primary_source",
            "_canonical_dir",
            "accuracy",
            "balacc",
            "logloss",
            "auroc",
        ],
    )
    if not frame.empty:
        frame = (
            frame.sort_values(["_primary_source", "_canonical_dir"], ascending=False)
            .drop_duplicates(subset=["classifier", "source_classifier", "dataset"], keep="first")
        )
        # Drop fallback source rows only where the primary source already covers the dataset
        is_fallback = ~frame["_primary_source"]
        if is_fallback.any():
            primary_pairs = set(
                zip(
                    frame.loc[~is_fallback, "classifier"],
                    frame.loc[~is_fallback, "dataset"],
                )
            )
            keep_mask = [
                bool(prim) or (clf, ds) not in primary_pairs
                for prim, clf, ds in zip(
                    frame["_primary_source"], frame["classifier"], frame["dataset"]
                )
            ]
            frame = frame.loc[keep_mask]
        frame = frame.drop(columns=["_primary_source", "_canonical_dir"])
    else:
        frame = frame.drop(columns=["_primary_source", "_canonical_dir"])
    if frame.duplicated(["classifier", "dataset"]).any():
        dups = frame[frame.duplicated(["classifier", "dataset"], keep=False)]
        raise ValueError(
            f"duplicate classifier/dataset entries found: {dups[['family', 'classifier', 'source_classifier', 'dataset']].to_dict('records')[:5]}"
        )

    out.mkdir(parents=True, exist_ok=True)
    for metric in WIDE_METRICS:
        wide = frame.pivot(index="dataset", columns="classifier", values=metric).reindex(selected)
        all_cols = sorted(set(wide.columns) | set(BAKEOFF_ESTIMATORS), key=str.lower)
        wide = wide.reindex(columns=all_cols)
        wide.to_csv(out / f"{metric}.csv", float_format="%.6f")

    (
        frame.loc[
            ~frame["source_classifier"].isin(DROPPED_FROM_REGISTRY | FALLBACK_SOURCE_ESTIMATORS),
            ["classifier", "family", "source_classifier"],
        ]
        .drop_duplicates()
        .sort_values("classifier", key=lambda s: s.str.lower())
        .to_csv(out / "classifiers.csv", index=False)
    )

    core_set = set(neuroverse_90)
    ds_rows = [
        {
            "dataset": ds,
            "family": STUDY_TAXONOMY.get(ds, ("", ""))[0],
            "bci_type": STUDY_TAXONOMY.get(ds, ("", ""))[1],
            "core_90": ds in core_set,
            "recording_type": DATASET_RECORDING_METADATA.get(ds, ("other", None))[0],
            "eyes_condition": DATASET_RECORDING_METADATA.get(ds, ("other", None))[1] or "",
            "shared_cohort": SHARED_COHORTS.get(ds, ""),
        }
        for ds in selected
    ]
    pd.DataFrame(ds_rows).to_csv(out / "datasets.csv", index=False)

    if include_default:
        compute_default_from_predictions(raw_root, out, datasets=selected, resample=resample)

    return frame


def compute_default_from_predictions(
    raw_results_dir: Path | str,
    output_dir: Path | str = results_path,
    datasets: list[str] | None = None,
    resample: int = 0,
) -> list[str]:
    """Score the paper's training-majority baseline on held-out cases.

    The Arsenal files are the paper's reference for label order and class
    encoding. Other classifiers with complete train and test results can
    supply labels for extended problems that do not have that reference. The
    local archive's case tables supply labels when prediction sidecars are absent.
    """
    from sklearn.metrics import balanced_accuracy_score, log_loss

    root = Path(raw_results_dir)
    selected = neuroverse_114 if datasets is None else datasets
    expected = metadata()
    references = {}
    for test in sorted(root.glob(f"*/*/Predictions/*/testResample{resample}.csv")):
        category, classifier, _, raw_dataset = test.parts[-5:-1]
        train = test.with_name(f"trainResample{resample}.csv")
        if category.startswith("_") or category == "NBack" or not train.is_file():
            continue
        dataset = LEGACY_DATASET_NAMES.get(raw_dataset, raw_dataset)
        references.setdefault(dataset, []).append(
            (classifier != "Arsenal", raw_dataset != dataset, train, test)
        )

    scores = {metric: [] for metric in WIDE_METRICS}
    found = []
    for dataset in selected:
        n_train, n_test, n_classes = expected.loc[
            dataset, ["train_size", "test_size", "classes"]
        ]
        pairs = [(train, test) for _, _, train, test in sorted(references.get(dataset, ()))]
        pairs.extend(
            (data_root / dataset / "cases_train.tsv", data_root / dataset / "cases_test.tsv")
            for data_root in (Path("D:/Data/EEG"), Path("C:/Data/EEG"))
        )
        for train, test in pairs:
            labels = _baseline_label_pair(train, test, n_classes)
            if labels is None:
                continue
            y_train, y_test = labels
            if (len(y_train), len(y_test)) != (n_train, n_test):
                continue
            if any(y.min() < 0 or y.max() >= n_classes for y in (y_train, y_test)):
                continue
            prior = np.bincount(y_train, minlength=n_classes) / len(y_train)
            predictions = np.full(len(y_test), prior.argmax())
            probabilities = np.tile(np.clip(prior, 1e-15, 1), (len(y_test), 1))
            scores["accuracy"].append(float(np.mean(predictions == y_test)))
            scores["balacc"].append(float(balanced_accuracy_score(y_test, predictions)))
            scores["logloss"].append(
                float(log_loss(y_test, probabilities, labels=np.arange(n_classes)))
            )
            scores["auroc"].append(0.5)
            found.append(dataset)
            break

    out = Path(output_dir) / "Default"
    out.mkdir(parents=True, exist_ok=True)
    for metric, values in scores.items():
        pd.Series(values, index=found, name=str(resample)).rename_axis("Resamples:").to_csv(
            out / f"Default_{metric}.csv"
        )
    return found


def _baseline_label_pair(train: Path, test: Path, n_classes: int):
    if not (train.is_file() and test.is_file()):
        return None
    if train.suffix == ".tsv":
        column = [
            pd.read_csv(path, sep="\t", dtype=str).get("label") for path in (train, test)
        ]
        if any(labels is None or labels.isna().any() for labels in column):
            return None
        combined = pd.concat(column, ignore_index=True)
        codes, labels = pd.factorize(combined, sort=True)
        if len(labels) != n_classes:
            return None
        return codes[: len(column[0])], codes[len(column[0]) :]
    try:
        return tuple(
            np.asarray([
                int(row.split(",", 1)[0])
                for row in path.read_text(encoding="utf-8").splitlines()[3:]
                if row.strip()
            ])
            for path in (train, test)
        )
    except ValueError:
        return None


def write_paper_core90_summary(frame: pd.DataFrame, output_dir: Path | str) -> Path:
    """Write the 90-problem means and ranks over the paper's 16 classifiers and baseline."""
    from neuroverse.classification import PAPER_CLASSIFIERS

    out = Path(output_dir)
    display_names = {
        RAW_TO_EXPORT_ESTIMATOR.get(run, run): name
        for name, (_, run) in PAPER_CLASSIFIERS.items()
    }
    if set(display_names) != set(HEADLINE_ESTIMATORS):
        raise ValueError("The classifier factory and headline registry disagree")

    columns = [*HEADLINE_ESTIMATORS, "Default"]
    summary = pd.DataFrame({
        "classifier": [*(display_names[name] for name in HEADLINE_ESTIMATORS), "Majority"],
        "neuroverse_id": columns,
        "problems": len(neuroverse_90),
    })
    for metric in WIDE_METRICS:
        values = frame.pivot(index="dataset", columns="classifier", values=metric).reindex(
            index=neuroverse_90, columns=HEADLINE_ESTIMATORS
        )
        baseline = pd.read_csv(
            out / "Default" / f"Default_{metric}.csv", index_col=0, float_precision="round_trip"
        )
        values["Default"] = baseline.iloc[:, 0]
        missing = values.isna().stack()
        if missing.any():
            raise ValueError(f"Incomplete Core90 {metric} scores: {missing[missing].index.tolist()}")
        summary[f"mean_{metric}"] = values.mean().to_numpy()
        summary[f"rank_{metric}"] = (
            values.rank(axis=1, ascending=metric == "logloss").mean().to_numpy()
        )

    target = out / "paper-core90.csv"
    summary.to_csv(target, index=False, float_format="%.12g")
    return target


def wide_to_multiverse(
    wide_dir: Path | str,
    output_dir: Path | str,
    metrics_list: tuple[str, ...] = WIDE_METRICS,
    resample: int = 0,
) -> list[str]:
    """Convert wide ``<metric>.csv`` tables to Multiverse per-estimator directories."""
    src = Path(wide_dir)
    dst = Path(output_dir)
    written: set[str] = set()

    for metric in metrics_list:
        csv_path = src / f"{metric}.csv"
        if not csv_path.is_file():
            continue
        wide = pd.read_csv(csv_path, index_col=0)
        for estimator in wide.columns:
            series = wide[estimator].dropna()
            if series.empty:
                continue
            est_dir = dst / str(estimator)
            est_dir.mkdir(parents=True, exist_ok=True)
            series.index.name = "Resamples:"
            series.name = str(resample)
            series.to_csv(est_dir / f"{estimator}_{metric}.csv", float_format="%.6f")
            written.add(str(estimator))

    return sorted(written, key=str.lower)


def multiverse_to_wide(
    multiverse_dir: Path | str,
    output_dir: Path | str,
    metrics_list: tuple[str, ...] = WIDE_METRICS,
    datasets: list[str] | None = None,
    exclude: tuple[str, ...] = ("Default",),
) -> list[str]:
    """Convert Multiverse per-estimator directories into wide ``<metric>.csv`` tables."""
    src = Path(multiverse_dir)
    dst = Path(output_dir)
    dst.mkdir(parents=True, exist_ok=True)
    excluded = set(exclude)

    estimators = sorted(
        (p.name for p in src.iterdir() if p.is_dir() and p.name not in excluded),
        key=str.lower,
    )
    written_metrics: list[str] = []
    for metric in metrics_list:
        cols: dict[str, pd.Series] = {}
        for estimator in estimators:
            path = src / estimator / f"{estimator}_{metric}.csv"
            if path.is_file():
                frame = pd.read_csv(path, index_col=0)
                cols[estimator] = frame.mean(axis=1)
        if not cols:
            continue
        wide = pd.DataFrame(cols)
        if datasets is not None:
            wide = wide.reindex(datasets)
        wide.index.name = "dataset"
        wide.to_csv(dst / f"{metric}.csv", float_format="%.6f")
        written_metrics.append(metric)

    return written_metrics


def ingest(classifier, predictions_path, datasets=None, resample=0):
    """Write one file per metric for a classifier, and return the datasets used.

    Datasets with no prediction file are left out rather than filled with a
    placeholder, so a classifier that failed on a problem is missing it, which
    is what the leaderboard reports.
    """
    from tsml_eval.evaluation.storage import load_classifier_results

    datasets = sorted(neuroverse) if datasets is None else sorted(datasets)
    found = [
        d
        for d in datasets
        if _prediction_file(classifier, predictions_path, d, resample).is_file()
    ]

    columns = {**metrics, **timings}
    scores = {name: [] for name in columns}
    for dataset in found:
        results = load_classifier_results(
            str(_prediction_file(classifier, predictions_path, dataset, resample))
        )
        results.calculate_statistics()
        for name, attribute in columns.items():
            scores[name].append(getattr(results, attribute))

    _write(classifier, found, scores, resample)
    return found


def ingest_default(reference, predictions_path, datasets=None, resample=0):
    """Write the legacy test-majority baseline for the Multiverse archive."""
    from tsml_eval.evaluation.storage import ClassifierResults, load_classifier_results

    datasets = sorted(neuroverse) if datasets is None else sorted(datasets)
    found = [
        d
        for d in datasets
        if _prediction_file(reference, predictions_path, d, resample).is_file()
    ]

    scores = {name: [] for name in metrics}
    for dataset in found:
        labels = load_classifier_results(
            str(_prediction_file(reference, predictions_path, dataset, resample))
        ).class_labels
        counts = np.bincount(labels.astype(int))
        results = ClassifierResults(
            dataset_name=dataset,
            classifier_name="Default",
            n_classes=len(counts),
            class_labels=labels,
            predictions=np.full(len(labels), counts.argmax()),
            probabilities=np.tile(counts / counts.sum(), (len(labels), 1)),
        )
        results.calculate_statistics()
        for name, attribute in metrics.items():
            scores[name].append(getattr(results, attribute))

    _write("Default", found, scores, resample)
    return found


def sync_snapshot(snapshot_dir: Path | str, target_dir: Path | str = results_path) -> None:
    """Copy a prepared wide-CSV snapshot directory into ``results/neuroverse``."""
    src = Path(snapshot_dir)
    dst = Path(target_dir)
    dst.mkdir(parents=True, exist_ok=True)
    filenames = [
        *(f"{metric}.csv" for metric in WIDE_METRICS),
        "classifiers.csv",
        "datasets.csv",
        "paper-core90.csv",
        *(f"Default/Default_{metric}.csv" for metric in WIDE_METRICS),
    ]
    for filename in filenames:
        candidate = src / filename
        if candidate.is_file():
            target = dst / filename
            target.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(candidate, target)


def main(argv: list[str] | None = None) -> None:
    parser = argparse.ArgumentParser(description="Ingest or sync Neuroverse result tables.")
    parser.add_argument(
        "--wide-from",
        type=Path,
        help="Export wide summary CSVs from a tsml-eval category directory (e.g. D:/Results/EEG).",
    )
    parser.add_argument(
        "--sync-from",
        type=Path,
        help="Sync wide CSVs from an existing snapshot folder (e.g. results/tsml-eval-20261111).",
    )
    parser.add_argument(
        "--out",
        type=Path,
        default=results_path,
        help="Output results directory (default: results/neuroverse).",
    )
    parser.add_argument(
        "--to-multiverse",
        type=Path,
        help="Convert wide CSVs in --out into Multiverse per-estimator directories at this path.",
    )
    parser.add_argument(
        "--paper-summary",
        action="store_true",
        help="Also export the complete Core90 manuscript table, including majority baseline.",
    )
    args = parser.parse_args(argv)
    if args.paper_summary and args.wide_from is None:
        parser.error("--paper-summary requires --wide-from")

    if args.sync_from is not None:
        sync_snapshot(args.sync_from, args.out)
        print(f"Synced wide snapshot from {args.sync_from} -> {args.out}")
    elif args.wide_from is not None:
        frame = export_wide_snapshot(args.wide_from, args.out)
        if args.paper_summary:
            print(f"Wrote {write_paper_core90_summary(frame, args.out)}")
        print(
            f"Exported {len(frame)} results ({frame['classifier'].nunique()} classifiers, "
            f"{frame['dataset'].nunique()} datasets) -> {args.out}"
        )
    if args.to_multiverse is not None:
        written = wide_to_multiverse(args.out, args.to_multiverse)
        print(f"Wrote Multiverse directories for {len(written)} estimators -> {args.to_multiverse}")

    if args.sync_from is None and args.wide_from is None and args.to_multiverse is None:
        raw = Path("D:/Results/EEG")
        if raw.is_dir():
            frame = export_wide_snapshot(raw, args.out)
            print(
                f"Exported {len(frame)} results ({frame['classifier'].nunique()} classifiers, "
                f"{frame['dataset'].nunique()} datasets) -> {args.out}"
            )
        else:
            parser.print_help()


if __name__ == "__main__":
    main()
