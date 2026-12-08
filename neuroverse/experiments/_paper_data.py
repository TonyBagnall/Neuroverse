"""Locate and verify the fixed data files used by the JNE bake-off."""

import csv
import os
from pathlib import Path

from neuroverse.datasets import metadata
from neuroverse.loading._problem import _sha256

DATA_LOCK = Path(__file__).with_name("core90-data.csv")
SUFFIXES = ("_TRAIN.ts", "_TEST.ts", "_id_TRAIN.txt", "_id_TEST.txt")
SESSION_SPLITS = {
    "ImaginedGrasps",
    "ImaginedHandSides",
    "ImaginedHandsOnline",
    "ImaginedHandsRobot",
}


def data_roots(paths):
    """Return explicitly supplied archive roots or the configured default."""
    if paths:
        return [Path(path).expanduser() for path in paths]
    configured = os.environ.get("NEUROVERSE_DATA_PATH")
    if configured:
        return [Path(path).expanduser() for path in configured.split(os.pathsep)]
    return (
        [Path("D:/Data/EEG")]
        if os.name == "nt"
        else [Path.home() / ".cache/neuroverse"]
    )


def locate_problem(problem, roots):
    """Find a complete split and both sidecars together under one root."""
    errors = []
    for root in roots:
        folder = root / problem
        try:
            missing = [
                suffix
                for suffix in SUFFIXES
                if not (folder / (problem + suffix)).is_file()
            ]
        except PermissionError as error:
            errors.append(f"{folder}: {error.strerror}")
            continue
        if not missing:
            return root
        errors.append(f"{folder}: missing {', '.join(missing)}")
    raise FileNotFoundError(f"{problem}: " + "; ".join(errors))


def read_lock(path=DATA_LOCK):
    """Return the archive lock indexed by problem name."""
    with Path(path).open(encoding="utf-8", newline="") as file:
        return {row["problem"]: row for row in csv.DictReader(file)}


def check_problem(problem, root, *, lock=None):
    """Check group metadata and optionally verify all four archived file hashes."""
    row = metadata().loc[problem]
    folder = root / problem
    groups = []
    for split in ("TRAIN", "TEST"):
        path = folder / f"{problem}_id_{split}.txt"
        ids = path.read_text(encoding="utf-8").split()
        expected = row[f"{split.lower()}_size"]
        if len(ids) != expected:
            raise ValueError(f"{path}: {len(ids)} subject IDs, expected {expected}")
        groups.append(set(ids))
    if bool(groups[0] & groups[1]) != (problem in SESSION_SPLITS):
        raise ValueError(f"{problem}: subject overlap differs from the paper's split")

    if lock is not None:
        record = lock.get(problem, {})
        for suffix in SUFFIXES:
            expected = record.get(suffix)
            path = folder / (problem + suffix)
            if not expected:
                raise ValueError(
                    f"{problem}: no published hash for {suffix} in the data lock"
                )
            if _sha256(path) != expected:
                raise ValueError(f"{path}: SHA-256 differs from the data lock")


def extend_lock(lock, problems, roots, output):
    """Record new hashes from original archive files, preserving existing checks."""
    for problem in problems:
        root = locate_problem(problem, roots)
        check_problem(problem, root)
        record = lock[problem]
        for suffix in SUFFIXES:
            path = root / problem / (problem + suffix)
            actual = _sha256(path)
            if record[suffix] and record[suffix] != actual:
                raise ValueError(f"{path}: SHA-256 differs from the existing data lock")
            record[suffix] = actual
    with output.open("x", encoding="utf-8", newline="") as file:
        writer = csv.DictWriter(
            file, fieldnames=list(next(iter(lock.values()))), lineterminator="\n"
        )
        writer.writeheader()
        writer.writerows(lock.values())
