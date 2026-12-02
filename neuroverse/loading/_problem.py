"""In-memory output and archive file format for source conversions."""

from dataclasses import dataclass
from hashlib import file_digest
from pathlib import Path
from tempfile import TemporaryDirectory

import numpy as np


def _sha256(path: Path) -> str:
    with path.open("rb") as handle:
        return file_digest(handle, "sha256").hexdigest()


@dataclass(frozen=True)
class ProblemSplit:
    """Cases, labels and source subject IDs in archive order."""

    X: np.ndarray
    y: np.ndarray
    subject_ids: tuple[str, ...]


@dataclass(frozen=True)
class SourceProblem:
    """Problem data and metadata recovered by a source converter."""

    name: str
    train: ProblemSplit
    test: ProblemSplit
    sfreq: float
    input_units: str
    ch_names: tuple[str, ...]
    n_timepoints: int
    cohort: str | None
    source_doi: str
    class_labels: tuple[str, ...]
    archive_comment: str

    def save(self, output_dir: str | Path) -> Path:
        """Write the two .ts files and ordered subject sidecars to a new folder."""
        root = Path(output_dir)
        target = root / self.name
        if target.exists():
            raise FileExistsError(target)
        root.mkdir(parents=True, exist_ok=True)
        header = (
            f"# {self.archive_comment}\n"
            f"@problemName {self.name}\n"
            "@timestamps false\n@missing false\n"
            f"@univariate {str(len(self.ch_names) == 1).lower()}\n"
            f"@dimensions {len(self.ch_names)}\n@equalLength true\n"
            f"@seriesLength {self.n_timepoints}\n"
            f"@classLabel true {' '.join(self.class_labels)}\n@data\n"
        )
        with TemporaryDirectory(dir=root) as staging:
            folder = Path(staging) / self.name
            folder.mkdir()
            for partition, split in (("TRAIN", self.train), ("TEST", self.test)):
                with (folder / f"{self.name}_{partition}.ts").open(
                    "w", encoding="utf-8", newline="\n"
                ) as ts:
                    ts.write(header)
                    for case, label, _ in zip(split.X, split.y, split.subject_ids, strict=True):
                        series = ":".join(",".join(map(repr, ch.tolist())) for ch in case)
                        ts.write(f"{series}:{label}\n")
                (folder / f"{self.name}_id_{partition}.txt").write_text(
                    "".join(f"{subject}\n" for subject in split.subject_ids),
                    encoding="utf-8",
                    newline="\r\n",
                )
            folder.rename(target)
        return target
