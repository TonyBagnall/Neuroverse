"""Build Neuroverse problems from pinned public sources."""

from functools import partial
from pathlib import Path

from neuroverse.datasets import LEGACY_DATASET_NAMES, load_eeg_classification
from neuroverse.loading._openneuro import hull_lock, load_hull_problem
from neuroverse.loading._problem import ProblemSplit, SourceProblem, _sha256
from neuroverse.loading._zenodo import load_resting_eye_state, resting_eye_state_lock

_LOADERS = {"RestingEyeState": (load_resting_eye_state, resting_eye_state_lock)}
for _name in ("ArithmeticDifficulty", "NBackDifficulty"):
    _LOADERS[_name] = (partial(load_hull_problem, _name), partial(hull_lock, _name))

__all__ = [
    "ProblemSplit",
    "SourceProblem",
    "available_problems",
    "load_eeg_classification",
    "load_problem",
    "verify_archive",
]


def available_problems() -> tuple[str, ...]:
    """Return the problems with an implemented source converter."""
    return tuple(sorted(_LOADERS))


def _recipe(name: str):
    name = LEGACY_DATASET_NAMES.get(name, name)
    if name not in _LOADERS:
        raise ValueError(f"No source converter for {name!r}. Available: {available_problems()}")
    return _LOADERS[name]


def load_problem(
    name: str, *, cache_dir: str | Path, download: bool = True
) -> SourceProblem:
    """Convert an upstream release, verifying original files even on cache hits."""
    convert, _ = _recipe(name)
    return convert(Path(cache_dir), download=download)


def verify_archive(name: str, problem_dir: str | Path) -> dict[str, str]:
    """Return a description of each missing or mismatched benchmark artifact."""
    _, read_lock = _recipe(name)
    differences = {}
    for filename, expected in read_lock()["archive_sha256"].items():
        path = Path(problem_dir) / filename
        if not path.is_file():
            differences[filename] = "missing"
            continue
        actual = _sha256(path)
        if actual != expected:
            differences[filename] = f"expected SHA-256 {expected}, got {actual}"
    return differences
