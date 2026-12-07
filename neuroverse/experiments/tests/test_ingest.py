"""Checks for the published Core90 scoring conventions."""

import numpy as np
import pandas as pd
import pytest
from sklearn.metrics import log_loss, roc_auc_score

from neuroverse.experiments.ingest import _score_prediction_csv, compute_default_from_predictions
from neuroverse.estimators import HEADLINE_ESTIMATORS
from neuroverse.results import load_results


def test_scores_use_weighted_ovr_and_sklearn_log_loss(tmp_path):
    y = [0, 0, 0, 1, 2]
    probabilities = [[0, 0.9, 0.1], [0.7, 0.2, 0.1], [0.4, 0.1, 0.5],
                     [0.2, 0.7, 0.1], [0.25, 0.6, 0.15]]
    path = tmp_path / "testResample0.csv"
    with path.open("w", encoding="utf-8") as handle:
        handle.write("Dataset,Classifier,TEST\nparameters\n0,0,0,0,0,3\n")
        for label, row in zip(y, probabilities, strict=True):
            handle.write(f"{label},{np.argmax(row)},," + ",".join(map(str, row)) + ",,5\n")

    _, _, loss, auroc = _score_prediction_csv(path)
    assert loss == pytest.approx(log_loss(y, probabilities))
    assert auroc == pytest.approx(
        roc_auc_score(y, probabilities, multi_class="ovr", average="weighted")
    )


def test_default_predicts_training_majority(tmp_path):
    name = "RestingEyeState"
    directory = tmp_path / "raw" / "ConvolutionBased" / "Arsenal" / "Predictions" / name
    directory.mkdir(parents=True)
    train = [0] * 100 + [1] * 40
    test = [0] * 10 + [1] * 40
    for partition, labels in (("train", train), ("test", test)):
        (directory / f"{partition}Resample0.csv").write_text(
            "metadata\nparameters\nsummary\n" + "".join(f"{label},0\n" for label in labels),
            encoding="utf-8",
        )
    out = tmp_path / "results"

    assert compute_default_from_predictions(tmp_path / "raw", out, [name]) == [name]
    acc = pd.read_csv(out / "Default" / "Default_accuracy.csv", index_col=0)
    loss = pd.read_csv(out / "Default" / "Default_logloss.csv", index_col=0)
    assert acc.loc[name, "0"] == 0.2
    assert loss.loc[name, "0"] == pytest.approx(
        log_loss(test, np.tile([100 / 140, 40 / 140], (50, 1)))
    )


@pytest.mark.parametrize("metric", ["accuracy", "balacc", "logloss", "auroc"])
def test_public_headline_covers_all_core90_problems(metric):
    frame = load_results(metric=metric, split="core90", estimators="headline", include_default=True)
    assert set(frame.columns) == {*HEADLINE_ESTIMATORS, "Default"}
    assert frame.shape == (90, 17)
    assert frame.notna().all().all()
