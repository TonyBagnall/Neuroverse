"""Per-problem EEG metadata the EEG classifiers need: sampling rate, units, channels.

``eeg_info.csv`` is a copy of tsml-eval's
``_tsml_research_resources/dataset_lists/eeg_fm_info.csv``, the table the bake-off
experiments read, keeping one channel-name column: the names passed to LaBraM, REVE
and LUNA (``ch_names_any_length`` there), and adding the series length from Neuroverse's
``docs/datasets.md`` (used to choose LaBraM's 16 s crop). Subject IDs for the subject-wise
validation split are read from ``<data_path>/<problem>/<problem>_id_TRAIN.txt``, as
in the experiments.
"""

from __future__ import annotations

__all__ = ["EEGInfo", "eeg_info", "train_groups"]

import csv
import os
from dataclasses import dataclass
from functools import lru_cache
from pathlib import Path

_TABLE = Path(__file__).with_name("eeg_info.csv")


@dataclass(frozen=True)
class EEGInfo:
    """EEG metadata of one problem."""

    dataset: str
    sfreq: float | int
    input_units: str
    ch_names: tuple[str, ...] | None
    n_timepoints: int | None = None

    @property
    def duration(self) -> float | None:
        """Case length in seconds, if the series length is known."""
        return None if self.n_timepoints is None else self.n_timepoints / self.sfreq


@lru_cache(maxsize=1)
def _table() -> dict[str, dict[str, str]]:
    with open(_TABLE, encoding="utf-8") as f:
        return {r["dataset"]: r for r in csv.DictReader(f)}


def eeg_info(problem: str) -> EEGInfo:
    """Return the sampling rate, units and channel names of ``problem``."""
    row = _table().get(problem)
    if row is None:
        raise KeyError(f"No EEG metadata for {problem!r} in {_TABLE.name}.")
    names = tuple(n.strip() for n in row["ch_names"].split(",") if n.strip())
    sfreq = float(row["sfreq"])
    return EEGInfo(
        dataset=problem,
        # an int where it is one, as the experiments passed it (get_params parity)
        sfreq=int(sfreq) if sfreq.is_integer() else sfreq,
        input_units=row["input_units"],
        ch_names=names or None,
        n_timepoints=int(row["n_timepoints"]) if row["n_timepoints"] else None,
    )


def train_groups(problem: str, data_path: str | os.PathLike | None = None):
    """Subject ID of each training case, from ``<problem>_id_TRAIN.txt``, or None.

    ``data_path`` defaults to ``$NEUROVERSE_DATA_PATH`` (or ``D:/Data/EEG``).
    """
    root = Path(data_path or os.environ.get("NEUROVERSE_DATA_PATH", "D:/Data/EEG"))
    path = root / problem / f"{problem}_id_TRAIN.txt"
    if not path.exists():
        return None
    return path.read_text(encoding="utf-8").split()
