"""Check that neuroverse.classification reproduces the published bake-off results.

Three commands, so the expensive part can run on a cluster and the comparison on
the machine holding the published results:

``params``
    Build each classifier with ``get_classifier`` for each problem and write its
    ``get_params()`` string, in the form tsml-eval writes on line 2 of a results
    file, to a JSON file. Cheap: nothing is fitted.

``run``
    Rerun classifiers on problems with tsml-eval's
    ``load_and_run_classification_experiment``, the function that produced the
    published results, writing ``<results_path>/<results name>/Predictions/...``.

``compare``
    Compare new results (or a ``params`` JSON) with the published results:
    parameters, test predictions, probabilities and accuracy.

Examples::

    python -m neuroverse.experiments.reproduce params --out params.json
    python -m neuroverse.experiments.reproduce run --classifiers TS-LR DE-LR \\
        --problems ImaginedAnkleRest --results-path ./repro
    python -m neuroverse.experiments.reproduce compare --reference D:/Results/EEG \\
        --new ./repro --params params.json
"""

from __future__ import annotations

import argparse
import json
import os
import re
from pathlib import Path

import numpy as np

from neuroverse.classification import PAPER_CLASSIFIERS, get_classifier, resolve_name

# Parameters that do not affect the fitted model or its predictions.
OPERATIONAL = {
    "n_jobs", "device", "verbose", "checkpoint_path", "checkpoint_interval",
    "weights_path", "positions_path", "parallel_backend", "contract_max_n_estimators",
    "contract_max_n_shapelet_samples",
}


def _published_dir(reference: Path, name: str, problem: str) -> Path | None:
    name = resolve_name(name)
    dirs = [PAPER_CLASSIFIERS[name][1]] + (["LaBraM-FT-mid16"] if name == "LaBraM" else [])
    for d in dirs:
        hits = list(reference.glob(f"*/{d}/Predictions/{problem}/testResample0.csv"))
        if hits:
            return hits[0]
    return None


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
            out[m.group(1)] = re.sub(r"np\.(str_|float64|int64)\((.*?)\)", r"\2", m.group(2).strip())
    return out


def _read_result(path: Path):
    with open(path) as f:
        lines = f.read().splitlines()
    params = split_params(lines[1])
    rows = [l.split(",") for l in lines[3:] if l.strip()]
    y = np.array([r[0] for r in rows])
    pred = np.array([r[1] for r in rows])
    proba = np.array([[float(v) for v in r[3:] if v.strip() != ""] for r in rows])
    return params, y, pred, proba


def _diff_params(ref: dict, new: dict) -> list[str]:
    keys = (set(ref) | set(new)) - OPERATIONAL
    return [f"{k}: published {ref.get(k, '<absent>')[:60]} != new {new.get(k, '<absent>')[:60]}"
            for k in sorted(keys) if ref.get(k) != new.get(k)]


def _problems(args):
    if args.problems:
        return args.problems
    if args.problem_list:
        return [l.strip() for l in open(args.problem_list) if l.strip() and not l.startswith("#")]
    from neuroverse.datasets import by_type

    return by_type("Core90")


def cmd_params(args):
    problems = _problems(args)
    names = args.classifiers or list(PAPER_CLASSIFIERS)
    out = {}
    for name in names:
        for problem in problems:
            try:
                est = get_classifier(name, problem, data_path=args.data_path,
                                     weights_dir=args.weights_dir)
                out[f"{resolve_name(name)}|{problem}"] = {
                    "class": type(est).__name__,
                    "params": str(est.get_params()).replace("\n", " "),
                }
            except Exception as err:  # noqa: BLE001, recorded and reported
                out[f"{resolve_name(name)}|{problem}"] = {"error": f"{type(err).__name__}: {err}"}
    Path(args.out).write_text(json.dumps(out, indent=1))
    print(f"{len(out)} configurations written to {args.out}")


def cmd_run(args):
    from tsml_eval.experiments import load_and_run_classification_experiment

    data_path = args.data_path or os.environ.get("NEUROVERSE_DATA_PATH", "D:/Data/EEG")
    for problem in _problems(args):
        for name in args.classifiers:
            name = resolve_name(name)
            est = get_classifier(name, problem, data_path=data_path,
                                 weights_dir=args.weights_dir, device=args.device)
            label = PAPER_CLASSIFIERS[name][1]
            if type(est).__name__ == "LabramMiddleCropFineTuneClassifier":
                label = "LaBraM-FT-mid16"
            print(f"running {name} ({label}) on {problem}", flush=True)
            load_and_run_classification_experiment(
                problem_path=data_path,
                results_path=args.results_path,
                dataset=problem,
                classifier=est,
                classifier_name=label,
                resample_id=0,
                overwrite=args.overwrite,
            )


def cmd_compare(args):
    reference = Path(args.reference)
    rows = []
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
            diffs = _diff_params(_read_result(ref)[0], split_params(rec["params"]))
            if diffs:
                n_diff += 1
                print(f"PARAMS {key}: " + "; ".join(diffs[:4]))
            else:
                n_ok += 1
        print(f"parameters: {n_ok} identical, {n_diff} differ, {n_missing} with no published result")
    if args.new:
        for path in sorted(Path(args.new).glob("*/Predictions/*/testResample0.csv")):
            label, problem = path.parts[-4], path.parts[-2]
            name = resolve_name(label)
            ref = _published_dir(reference, name, problem)
            if ref is None:
                print(f"RUN {label} {problem}: no published result")
                continue
            p0, y0, pred0, prob0 = _read_result(ref)
            p1, y1, pred1, prob1 = _read_result(path)
            same_y = np.array_equal(y0, y1)
            agree = float(np.mean(pred0 == pred1)) if len(pred0) == len(pred1) else float("nan")
            dprob = float(np.max(np.abs(prob0 - prob1))) if prob0.shape == prob1.shape else float("nan")
            acc0, acc1 = float(np.mean(y0 == pred0)), float(np.mean(y1 == pred1))
            diffs = _diff_params(p0, p1)
            rows.append((label, problem, same_y, agree, dprob, acc0, acc1, len(diffs)))
            print(f"RUN {label:22s} {problem:24s} labels {'same' if same_y else 'DIFFER'}  "
                  f"predictions agree {agree:.4f}  max|dprob| {dprob:.2e}  "
                  f"acc published {acc0:.4f} new {acc1:.4f}  param diffs {len(diffs)}"
                  + (f" ({'; '.join(diffs[:3])})" if diffs else ""))
    return rows


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    for cmd in ("params", "run"):
        p = sub.add_parser(cmd)
        p.add_argument("--classifiers", nargs="*")
        p.add_argument("--problems", nargs="*")
        p.add_argument("--problem-list", help="file with one problem name per line")
        p.add_argument("--data-path")
        p.add_argument("--weights-dir")
    sub.choices["params"].add_argument("--out", required=True)
    r = sub.choices["run"]
    r.add_argument("--results-path", required=True)
    r.add_argument("--device")
    r.add_argument("--overwrite", action="store_true")
    c = sub.add_parser("compare")
    c.add_argument("--reference", required=True)
    c.add_argument("--new")
    c.add_argument("--params")
    args = ap.parse_args(argv)
    {"params": cmd_params, "run": cmd_run, "compare": cmd_compare}[args.cmd](args)


if __name__ == "__main__":
    main()
