"""Check that neuroverse.classification reproduces the published bake-off results.

Use ``preflight`` to validate the data, ``run`` to produce predictions and
``report`` to generate the main paper tables and diagrams.

``params``
    Build each classifier with ``get_classifier`` for each problem and write its
    ``get_params()`` string, in the form tsml-eval writes on line 2 of a results
    file, to a JSON file. Cheap: nothing is fitted.

``run``
    Rerun classifiers on problems with tsml-eval's
    ``load_and_run_classification_experiment``, the function that produced the
    published results, writing ``<results_path>/<family>/<results name>/Predictions/...``.

``compare``
    Compare new results (or a ``params`` JSON) with the published results:
    parameters, test predictions, probabilities and accuracy.

Examples::

    python -m neuroverse.experiments.reproduce params --out params.json
    python -m neuroverse.experiments.reproduce run --classifiers TS-LR DE-LR \\
        --problems ImaginedAnkleRest --results-path ./repro
    python -m neuroverse.experiments.reproduce compare --reference D:/Results/EEG \\
        --new ./repro --classifiers TS-LR DE-LR --problems ImaginedAnkleRest
"""

from __future__ import annotations

import argparse
import json
import os
import re
from pathlib import Path
from tempfile import TemporaryDirectory

import numpy as np

from neuroverse.classification import PAPER_CLASSIFIERS, get_classifier, resolve_name
from neuroverse.classification._eeg_info import eeg_info
from neuroverse.experiments._paper_data import (
    DATA_LOCK,
    SUFFIXES,
    check_problem,
    data_roots,
    extend_lock,
    locate_problem,
    read_lock,
)
from neuroverse.loading._problem import _sha256

# Parameters that do not affect the fitted model or its predictions.
OPERATIONAL = {
    "n_jobs",
    "device",
    "verbose",
    "checkpoint_path",
    "checkpoint_interval",
    "weights_path",
    "positions_path",
    "parallel_backend",
}

FAMILIES = {
    "HC2": "Hybrid",
    "Arsenal": "ConvolutionBased",
    "STC": "ShapeletBased",
    "MR-Hydra": "ConvolutionBased",
}
EEG_FAMILIES = {
    "feature_based": "FeatureBased",
    "deep_learning": "DeepLearning",
    "foundation_models": "DeepLearning",
}
HC2_COMPONENTS = (
    "ConvolutionBased/Arsenal",
    "IntervalBased/DrCIF-500",
    "ShapeletBased/STC-aeon",
)
RANDOM_CONTROLS = {
    f"{name}-random": name
    for name in PAPER_CLASSIFIERS
    if PAPER_CLASSIFIERS[name][0] == "foundation_models"
}


def _resolve_run(name):
    if name in RANDOM_CONTROLS:
        return name
    return resolve_name(name)


def _run_location(name, problem):
    base = RANDOM_CONTROLS.get(name, name)
    family, label = PAPER_CLASSIFIERS[base]
    if base == "LaBraM" and (eeg_info(problem).duration or 0) > 16:
        label = "LaBraM-FT-mid16"
    if name in RANDOM_CONTROLS:
        label += "-random"
    return FAMILIES[base] if base in FAMILIES else EEG_FAMILIES[family], label


def _published_dir(reference: Path, name: str, problem: str) -> Path | None:
    family, label = _run_location(_resolve_run(name), problem)
    relative = Path(label) / "Predictions" / problem / "testResample0.csv"
    return next(
        (
            path
            for path in (reference / family / relative, reference / relative)
            if path.is_file()
        ),
        None,
    )


def split_params(line: str) -> dict[str, str]:
    """Top-level ``'key': value`` pairs of a get_params string, values as text."""
    s = line.strip()
    s = s[1:-1] if s.startswith("{") else s
    parts, buf, depth, quote = [], "", 0, None
    for ch in s:
        if quote:
            buf += ch
            if ch == quote:
                quote = None
            continue
        if ch in "'\"":
            quote = ch
        elif ch in "([{":
            depth += 1
        elif ch in ")]}":
            depth -= 1
        if ch == "," and depth == 0:
            parts.append(buf)
            buf = ""
            continue
        buf += ch
    if buf.strip():
        parts.append(buf)
    out = {}
    for p in parts:
        m = re.match(r"\s*'([^']+)':\s*(.*)$", p, re.S)
        if m:
            out[m.group(1)] = re.sub(
                r"np\.(str_|float64|int64)\((.*?)\)", r"\2", m.group(2).strip()
            )
    return out


def _read_result(path: Path):
    with path.open(encoding="utf-8") as f:
        lines = f.read().splitlines()
    params = split_params(lines[1])
    rows = [line.split(",") for line in lines[3:] if line.strip()]
    n_classes = int(lines[2].split(",")[5])
    y = np.array([r[0] for r in rows])
    pred = np.array([r[1] for r in rows])
    proba = np.array([[float(v) for v in r[3 : 3 + n_classes]] for r in rows])
    if (
        not rows
        or proba.shape != (len(rows), n_classes)
        or not np.isfinite(proba).all()
        or not np.allclose(proba.sum(axis=1), 1, rtol=0, atol=1e-6)
    ):
        raise ValueError(f"{path}: invalid class probability rows")
    return params, y, pred, proba


def _diff_params(ref: dict, new: dict) -> list[str]:
    keys = (set(ref) | set(new)) - OPERATIONAL
    return [
        f"{k}: published {ref.get(k, '<absent>')[:60]} != new {new.get(k, '<absent>')[:60]}"
        for k in sorted(keys)
        if ref.get(k) != new.get(k)
    ]


def _problems(args):
    from neuroverse.datasets import by_type

    core = by_type("Core90")
    if args.problems:
        requested = args.problems
    elif args.problem_list:
        requested = [
            line
            for item in Path(args.problem_list).read_text(encoding="utf-8").splitlines()
            if (line := item.partition("#")[0].strip())
        ]
    else:
        return core
    unknown = sorted(set(requested) - set(core))
    if not requested or unknown:
        raise ValueError(
            "Select a Core90 problem"
            if not requested
            else f"Unknown problems: {unknown}"
        )
    return list(dict.fromkeys(requested))


def _names(args):
    return list(dict.fromkeys(map(_resolve_run, args.classifiers or PAPER_CLASSIFIERS)))


def cmd_preflight(args):
    lock = read_lock(args.data_lock) if args.verify_hashes else None
    roots = data_roots(args.data_path)
    problems = _problems(args)
    failed = 0
    for problem in problems:
        try:
            root = locate_problem(problem, roots)
            check_problem(problem, root, lock=lock)
            print(f"OK {problem}: {root}", flush=True)
        except (OSError, ValueError, KeyError) as error:
            failed += 1
            print(f"FAIL {problem}: {error}", flush=True)
    print(f"{len(problems) - failed}/{len(problems)} problems passed")
    return int(bool(failed))


def cmd_lock_data(args):
    lock = read_lock(args.data_lock)
    requested = _problems(args)
    if not (args.problems or args.problem_list):
        requested = [
            problem
            for problem in requested
            if any(not lock[problem].get(suffix) for suffix in SUFFIXES)
        ]
    extend_lock(lock, requested, data_roots(args.data_path), args.out)
    print(f"Recorded hashes for {len(requested)} problems in {args.out}")
    return 0


def _build_classifier(name, problem, root, args):
    base = RANDOM_CONTROLS.get(name, name)
    overrides = {"pretrained": False} if name in RANDOM_CONTROLS else {}
    return get_classifier(
        base,
        problem,
        data_path=root,
        weights_dir=args.weights_dir,
        device=getattr(args, "device", None),
        **overrides,
    )


def cmd_prepare(args):
    from neuroverse.loading import available_problems, load_problem

    selected = _problems(args)
    missing = set(selected) - set(available_problems())
    if missing:
        raise ValueError(f"Use the source-specific converters for {sorted(missing)}")
    args.data_path.mkdir(parents=True, exist_ok=True)
    lock = read_lock(args.data_lock)
    for problem in selected:
        if (args.data_path / problem).exists():
            check_problem(problem, args.data_path, lock=lock)
            continue
        with TemporaryDirectory(dir=args.data_path) as staging:
            path = load_problem(problem, cache_dir=args.cache_dir).save(staging)
            check_problem(problem, Path(staging), lock=lock)
            path.rename(args.data_path / problem)
    return 0


def cmd_params(args):
    problems = _problems(args)
    out = {}
    for name in _names(args):
        for problem in problems:
            try:
                root = locate_problem(problem, data_roots(args.data_path))
                est = _build_classifier(name, problem, root, args)
                out[f"{name}|{problem}"] = {
                    "class": type(est).__name__,
                    "params": str(est.get_params()).replace("\n", " "),
                }
            except Exception as err:  # noqa: BLE001, recorded and reported
                out[f"{name}|{problem}"] = {"error": f"{type(err).__name__}: {err}"}
    Path(args.out).write_text(json.dumps(out, indent=1))
    print(f"{len(out)} configurations written to {args.out}")
    return int(any("error" in record for record in out.values()))


def _run_estimator(
    estimator, root, output, family, label, problem, args, *, train_file=False
):
    from tsml_eval.experiments import load_and_run_classification_experiment

    print(f"running {label} on {problem}", flush=True)
    grouped = label == "REVE-FT" and args.reve_train_estimate
    load_and_run_classification_experiment(
        problem_path=str(root),
        results_path=str(output / family),
        dataset=problem,
        classifier=estimator,
        classifier_name=label,
        resample_id=0,
        overwrite=args.overwrite,
        build_train_file=train_file or grouped,
        train_cv_groups=10 if grouped else None,
        checkpoint=args.checkpoint and label in {"Arsenal", "DrCIF-500", "STC-aeon"},
    )


def _assemble_hc2(components, output, problem, *, label="HC2-noTDE-500-pc"):
    from tsml_eval.estimators.classification.hybrid import build_hivecote_from_results

    build_hivecote_from_results(
        [str(path) for path in components],
        problem,
        0,
        str(output / "Hybrid"),
        classifier_name=label,
        write_train_file=True,
        prior_correction=0.5,
    )


def cmd_run(args):
    output = Path(args.results_path)
    names = _names(args)
    roots = data_roots(args.data_path)
    lock = read_lock(args.data_lock) if args.verify_hashes else None
    if args.verify_hashes:
        try:
            _check_weights(names, args.weights_dir)
        except (OSError, ValueError) as error:
            print(f"FAIL weights: {error}")
            return 1
    failed = 0
    for problem in _problems(args):
        try:
            root = locate_problem(problem, roots)
            check_problem(problem, root, lock=lock)
        except (OSError, ValueError, KeyError) as error:
            failed += 1
            print(f"FAIL {problem}: {error}", flush=True)
            continue
        components_run = set()
        for name in names:
            try:
                family, label = _run_location(name, problem)
                if name == "HC2":
                    if (
                        args.overwrite
                        or not _published_dir(output, name, problem)
                        or not (
                            output
                            / family
                            / label
                            / "Predictions"
                            / problem
                            / "trainResample0.csv"
                        ).is_file()
                    ):
                        from aeon.classification.interval_based import DrCIFClassifier

                        for component in HC2_COMPONENTS:
                            group, alias = component.split("/")
                            if alias in components_run:
                                continue
                            estimator = (
                                DrCIFClassifier(
                                    n_estimators=500, random_state=0, n_jobs=1
                                )
                                if alias == "DrCIF-500"
                                else _build_classifier(
                                    resolve_name(alias), problem, root, args
                                )
                            )
                            _run_estimator(
                                estimator,
                                root,
                                output,
                                group,
                                alias,
                                problem,
                                args,
                                train_file=True,
                            )
                            components_run.add(alias)
                        _assemble_hc2(
                            [output / part for part in HC2_COMPONENTS], output, problem
                        )
                elif label not in components_run:
                    estimator = _build_classifier(name, problem, root, args)
                    _run_estimator(
                        estimator,
                        root,
                        output,
                        family,
                        label,
                        problem,
                        args,
                        train_file=name in {"STC", "Arsenal"},
                    )
                    components_run.add(label)
            except (
                Exception
            ) as error:  # Report individual failures and retain completed jobs.
                failed += 1
                print(
                    f"FAIL {name} on {problem}: {type(error).__name__}: {error}",
                    flush=True,
                )
    return int(bool(failed))


def _check_weights(names, weights_dir):
    lock_path = Path(__file__).with_name("paper-weights.json")
    models = json.loads(lock_path.read_text(encoding="utf-8"))
    for name in names:
        if name not in models and name != "REVE-random":
            continue
        location = weights_dir or os.environ.get("NEUROVERSE_WEIGHTS")
        if not location:
            raise ValueError(
                "set --weights-dir or NEUROVERSE_WEIGHTS to verify checkpoints"
            )
        model = models["REVE" if name == "REVE-random" else name]
        folder = Path(location).expanduser() / model["repo"].replace("/", "--")
        for file, digest in model["files"].items():
            if name == "REVE-random" and file != "reve_positions.json":
                continue
            path = folder / file
            if _sha256(path) != digest:
                raise ValueError(f"{path}: SHA-256 differs from the paper checkpoint")


def cmd_assemble(args):
    reference = Path(args.components)
    output = Path(args.results_path)
    failed = 0
    components = [reference / part for part in HC2_COMPONENTS]
    label = "HC2-noTDE-500-pc"
    if args.include_reve:
        label = "HC2-REVE"
        components.append(reference / "DeepLearning" / "REVE-FT")
    for problem in _problems(args):
        test = output / "Hybrid" / label / "Predictions" / problem / "testResample0.csv"
        try:
            if (
                args.overwrite
                or not test.is_file()
                or not test.with_name("trainResample0.csv").is_file()
            ):
                _assemble_hc2(components, output, problem, label=label)
        except (OSError, ValueError) as error:
            failed += 1
            print(f"FAIL HC2 on {problem}: {error}")
    return int(bool(failed))


def cmd_compare(args):
    reference = Path(args.reference)
    failed = 0
    if args.params:
        stored = json.loads(Path(args.params).read_text())
        n_ok = n_diff = n_missing = 0
        for key, rec in stored.items():
            name, problem = key.split("|")
            ref = _published_dir(reference, name, problem)
            if ref is None:
                n_missing += 1
                continue
            if "error" in rec:
                print(f"PARAMS {key}: construction failed: {rec['error']}")
                n_diff += 1
                continue
            if name == "HC2":
                # HC2's archived parameter line describes the fitted component ensemble.
                continue
            with ref.open(encoding="utf-8") as file:
                next(file)
                expected = split_params(next(file))
            diffs = _parameter_differences(
                name, ref, expected, split_params(rec["params"])
            )
            if diffs:
                n_diff += 1
                print(f"PARAMS {key}: " + "; ".join(diffs[:4]))
            else:
                n_ok += 1
        print(
            f"parameters: {n_ok} identical, {n_diff} differ, {n_missing} with no published result"
        )
        failed += n_diff + n_missing
    if args.new:
        for problem in _problems(args):
            for name in _names(args):
                ref = _published_dir(reference, name, problem)
                path = _published_dir(Path(args.new), name, problem)
                if ref is None or path is None:
                    failed += 1
                    print(
                        f"FAIL {name} {problem}: missing {'reference' if ref is None else 'rerun'}"
                    )
                    continue
                try:
                    p0, y0, pred0, prob0 = _read_result(ref)
                    p1, y1, pred1, prob1 = _read_result(path)
                except (ValueError, IndexError, OSError) as error:
                    failed += 1
                    print(f"FAIL {name} {problem}: {error}")
                    continue
                labels_match = np.array_equal(y0, y1)
                agree = (
                    float(np.mean(pred0 == pred1))
                    if pred0.shape == pred1.shape
                    else 0.0
                )
                delta = (
                    float(np.max(np.abs(prob0 - prob1)))
                    if prob0.shape == prob1.shape
                    else float("inf")
                )
                diffs = _parameter_differences(name, ref, p0, p1)
                passed = (
                    labels_match and agree >= args.min_agreement and delta <= args.atol
                )
                passed = passed and (not diffs or args.ignore_parameter_differences)
                failed += not passed
                print(
                    f"{'OK' if passed else 'FAIL'} {name} {problem}: labels match {labels_match}, "
                    f"agreement {agree:.4f}, max probability difference {delta:.2e}"
                )
                for diff in diffs:
                    print(f"  {diff}")
    print(f"{failed} comparisons failed or were missing")
    return int(bool(failed))


def _parameter_differences(name, reference, expected, actual):
    # The historical LaBraM alias implied the crop in its class name.
    if name.startswith("LaBraM") and "mid16" in reference.parts[-4]:
        expected = {"crop_seconds": "16.0", **expected}
        actual = {"crop_seconds": "16.0", **actual}
    return _diff_params(expected, actual)


def cmd_report(args):
    from neuroverse.experiments.paper_report import write_paper_report

    write_paper_report(Path(args.new), Path(args.out), plots=args.plots)
    return 0


def cmd_cognitive_report(args):
    from neuroverse.experiments.paper_cognitive import write_cognitive_report

    offsets = (
        json.loads(args.hc2_offsets.read_text(encoding="utf-8"))
        if args.hc2_offsets
        else None
    )
    write_cognitive_report(
        args.new, args.variant_results, args.out, hc2_offsets=offsets
    )
    return 0


def cmd_clinical_report(args):
    from neuroverse.experiments.paper_clinical import write_clinical_report

    write_clinical_report(
        args.new,
        args.variant_results,
        args.variant_data,
        data_roots(args.data_path),
        args.out,
    )
    return 0


def cmd_motor_imagery_report(args):
    from neuroverse.experiments.paper_motor_imagery import write_motor_imagery_report

    write_motor_imagery_report(args.new, args.between, args.within, args.out)
    return 0


def cmd_recentre(args):
    from neuroverse.experiments.paper_recentre import run_recentring

    roots = data_roots(args.data_path)
    lock = read_lock(args.data_lock) if args.verify_hashes else None
    failed = 0
    for problem in _problems(args):
        try:
            if not args.overwrite and (args.out / f"{problem}.npz").is_file():
                continue
            root = locate_problem(problem, roots)
            check_problem(problem, root, lock=lock)
            run_recentring(problem, root, args.out)
        except (OSError, ValueError) as error:
            failed += 1
            print(f"FAIL {problem}: {error}", flush=True)
    return int(bool(failed))


def cmd_recentre_report(args):
    from neuroverse.experiments.paper_recentre import write_recentring_report

    write_recentring_report(args.new, args.adaptation_results, args.out)
    return 0


def cmd_ensemble_report(args):
    from neuroverse.experiments.paper_ensemble import write_ensemble_report

    write_ensemble_report(args.new, args.ensemble_results, args.out)
    return 0


def cmd_pretraining_report(args):
    from neuroverse.experiments.paper_pretraining import (
        paper_pretraining_cohorts,
        write_pretraining_report,
    )

    if args.cohorts:
        cohorts = json.loads(args.cohorts.read_text(encoding="utf-8"))
    else:
        cohorts = None if args.all_matched else paper_pretraining_cohorts()
    write_pretraining_report(args.new, args.controls, args.out, cohorts=cohorts)
    return 0


def _selection(parser, *, classifiers=True):
    if classifiers:
        parser.add_argument("--classifiers", nargs="+")
    problems = parser.add_mutually_exclusive_group()
    problems.add_argument("--problems", nargs="+")
    problems.add_argument("--problem-list", help="file with one problem name per line")


def _data_options(parser, *, verify=True):
    parser.add_argument(
        "--data-path", action="append", help="archive root, repeat for multiple roots"
    )
    parser.add_argument("--data-lock", type=Path, default=DATA_LOCK)
    if verify:
        parser.add_argument("--verify-hashes", action="store_true")


def main(argv=None):
    ap = argparse.ArgumentParser(
        description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter
    )
    sub = ap.add_subparsers(dest="cmd", required=True)
    for cmd in ("params", "run", "preflight"):
        p = sub.add_parser(cmd)
        _selection(p, classifiers=cmd != "preflight")
        _data_options(p)
        if cmd != "preflight":
            p.add_argument("--weights-dir")
    sub.choices["params"].add_argument("--out", required=True)
    lock = sub.add_parser("lock-data")
    _selection(lock, classifiers=False)
    _data_options(lock, verify=False)
    lock.add_argument("--out", type=Path, required=True)
    r = sub.choices["run"]
    r.add_argument("--results-path", required=True)
    r.add_argument("--device")
    r.add_argument("--overwrite", action="store_true")
    r.add_argument("--checkpoint", action="store_true")
    r.add_argument(
        "--reve-train-estimate",
        action="store_true",
        help="write the subject-grouped ten-fold REVE training estimates",
    )
    assemble = sub.add_parser("assemble-hc2")
    _selection(assemble, classifiers=False)
    assemble.add_argument("--components", required=True)
    assemble.add_argument("--results-path", required=True)
    assemble.add_argument("--overwrite", action="store_true")
    assemble.add_argument(
        "--include-reve",
        action="store_true",
        help="add REVE-FT using its subject-grouped train estimate",
    )
    prepare = sub.add_parser("prepare")
    _selection(prepare, classifiers=False)
    prepare.add_argument("--data-path", type=Path, required=True)
    prepare.add_argument("--cache-dir", type=Path, required=True)
    prepare.add_argument("--data-lock", type=Path, default=DATA_LOCK)
    c = sub.add_parser("compare")
    _selection(c)
    c.add_argument("--reference", required=True)
    c.add_argument("--new")
    c.add_argument("--params")
    c.add_argument("--atol", type=float, default=1e-6)
    c.add_argument("--min-agreement", type=float, default=1.0)
    c.add_argument("--ignore-parameter-differences", action="store_true")
    report = sub.add_parser("report")
    report.add_argument("--new", required=True)
    report.add_argument("--out", required=True)
    report.add_argument("--plots", action="store_true")
    cognitive = sub.add_parser("cognitive-report")
    cognitive.add_argument(
        "--new", type=Path, required=True, help="main study prediction root"
    )
    cognitive.add_argument("--variant-results", type=Path, required=True)
    cognitive.add_argument(
        "--hc2-offsets", type=Path, help="JSON mapping of problem to fixed offsets"
    )
    cognitive.add_argument("--out", type=Path, required=True)
    clinical = sub.add_parser("clinical-report")
    clinical.add_argument(
        "--new", type=Path, required=True, help="main study prediction root"
    )
    clinical.add_argument("--variant-results", type=Path, required=True)
    clinical.add_argument("--variant-data", type=Path, required=True)
    clinical.add_argument("--data-path", action="append")
    clinical.add_argument("--out", type=Path, required=True)
    imagery = sub.add_parser("motor-imagery-report")
    imagery.add_argument(
        "--new", type=Path, required=True, help="main study prediction root"
    )
    imagery.add_argument("--between", type=Path, required=True)
    imagery.add_argument("--within", type=Path, required=True)
    imagery.add_argument("--out", type=Path, required=True)
    recentre = sub.add_parser("recentre")
    _selection(recentre, classifiers=False)
    _data_options(recentre)
    recentre.add_argument("--out", type=Path, required=True)
    recentre.add_argument("--overwrite", action="store_true")
    recentre_report = sub.add_parser("recentre-report")
    recentre_report.add_argument(
        "--new", type=Path, required=True, help="main study prediction root"
    )
    recentre_report.add_argument("--adaptation-results", type=Path, required=True)
    recentre_report.add_argument("--out", type=Path, required=True)
    ensemble = sub.add_parser("ensemble-report")
    ensemble.add_argument(
        "--new", type=Path, required=True, help="main study prediction root"
    )
    ensemble.add_argument("--ensemble-results", type=Path, required=True)
    ensemble.add_argument("--out", type=Path, required=True)
    pretraining = sub.add_parser("pretraining-report")
    pretraining.add_argument(
        "--new", type=Path, required=True, help="main study prediction root"
    )
    pretraining.add_argument("--controls", type=Path, required=True)
    cohorts = pretraining.add_mutually_exclusive_group()
    cohorts.add_argument(
        "--cohorts", type=Path, help="JSON mapping from each model to exact problems"
    )
    cohorts.add_argument(
        "--all-matched", action="store_true", help="include later random-control runs"
    )
    pretraining.add_argument("--out", type=Path, required=True)
    args = ap.parse_args(argv)
    if args.cmd == "compare":
        if not (args.new or args.params):
            c.error("specify --new, --params or both")
        if (
            not np.isfinite(args.atol)
            or args.atol < 0
            or not 0 <= args.min_agreement <= 1
        ):
            c.error(
                "use a finite, non-negative --atol and --min-agreement between 0 and 1"
            )
    try:
        return {
            "preflight": cmd_preflight,
            "params": cmd_params,
            "run": cmd_run,
            "compare": cmd_compare,
            "report": cmd_report,
            "prepare": cmd_prepare,
            "assemble-hc2": cmd_assemble,
            "lock-data": cmd_lock_data,
            "cognitive-report": cmd_cognitive_report,
            "clinical-report": cmd_clinical_report,
            "motor-imagery-report": cmd_motor_imagery_report,
            "recentre": cmd_recentre,
            "recentre-report": cmd_recentre_report,
            "ensemble-report": cmd_ensemble_report,
            "pretraining-report": cmd_pretraining_report,
        }[args.cmd](args)
    except (OSError, ValueError) as error:
        ap.exit(1, f"{error}\n")


if __name__ == "__main__":
    raise SystemExit(main())
