"""Test the paper's path, split and result conventions."""

from pathlib import Path

from neuroverse.datasets import metadata
from neuroverse.experiments._paper_data import SUFFIXES
from neuroverse.experiments.reproduce import _run_location, main
from neuroverse.loading._problem import _sha256


def test_paper_run_names():
    assert _run_location("HC2", "ImaginedGripForce") == ("Hybrid", "HC2-noTDE-500-pc")
    assert _run_location("LaBraM", "Alzheimers") == ("DeepLearning", "LaBraM-FT-mid16")
    assert _run_location("LaBraM-random", "Alzheimers") == (
        "DeepLearning",
        "LaBraM-FT-mid16-random",
    )


def test_preflight_checks_subject_order_hash_across_roots(tmp_path):
    problem = "ImaginedGripForce"
    archive = tmp_path / "archive"
    folder = archive / problem
    folder.mkdir(parents=True)
    sizes = metadata().loc[problem, ["train_size", "test_size"]]
    data = (
        "test file",
        "train file",
        "a\nb\n" * (sizes.iloc[0] // 2),
        "c\n" * sizes.iloc[1],
    )
    hashes = []
    for suffix, content in zip(SUFFIXES, data, strict=True):
        path = folder / (problem + suffix)
        path.write_text(content, encoding="utf-8")
        hashes.append(_sha256(path))
    lock = tmp_path / "lock.csv"
    lock.write_text(
        f"problem,{','.join(SUFFIXES)}\n{problem},{','.join(hashes)}\n",
        encoding="utf-8",
    )
    args = [
        "preflight",
        "--problems",
        problem,
        "--data-path",
        str(tmp_path / "missing"),
        "--data-path",
        str(archive),
        "--verify-hashes",
        "--data-lock",
        str(lock),
    ]
    assert main(args) == 0
    (folder / f"{problem}_id_TRAIN.txt").write_text(
        "b\na\n" * (sizes.iloc[0] // 2), encoding="utf-8"
    )
    assert main(args) == 1


def _prediction_file(root):
    path = (
        Path(root)
        / "FeatureBased/DE-LR/Predictions/ImaginedGripForce/testResample0.csv"
    )
    path.parent.mkdir(parents=True, exist_ok=True)
    return path


def test_compare_fails_on_missing_results_and_probability_changes(tmp_path):
    reference, new = tmp_path / "reference", tmp_path / "new"
    expected = (
        "ImaginedGripForce,DE-LR,TEST,0,MILLISECONDS\n"
        "{'random_state': 0}\n"
        "1,0,0,-1,-1,2,,,-1\n"
        "0,0,,0.75,0.25\n"
        "1,1,,0.25,0.75\n"
    )
    _prediction_file(reference).write_text(expected, encoding="utf-8")
    args = [
        "compare",
        "--classifiers",
        "DE-LR",
        "--problems",
        "ImaginedGripForce",
        "--reference",
        str(reference),
        "--new",
        str(new),
    ]
    assert main(args) == 1
    _prediction_file(new).write_text(expected, encoding="utf-8")
    assert main(args) == 0
    _prediction_file(new).write_text(
        expected.replace("0.75,0.25", "0.8,0.2"), encoding="utf-8"
    )
    assert main(args) == 1
    assert main([*args, "--atol", "0.06"]) == 0


def test_stc_recreates_music_tempo_contract():
    from neuroverse.classification import get_classifier

    assert get_classifier("STC", "ImaginedHandMusicTempo").time_limit_in_minutes == 2100
    assert get_classifier("STC", "ImaginedGripForce").time_limit_in_minutes == 0
