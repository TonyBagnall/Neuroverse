"""Download or reuse files described by a source lock."""

from pathlib import Path
from shutil import copyfileobj
from tempfile import NamedTemporaryFile
from urllib.request import urlopen

from neuroverse.loading._problem import _sha256


def _matches(path: Path, entry: dict) -> bool:
    return (
        path.is_file()
        and path.stat().st_size == entry["bytes"]
        and _sha256(path) == entry["sha256"]
    )


def _verified_file(cache: Path, entry: dict, *, download: bool) -> Path:
    path = cache / entry["name"]
    if _matches(path, entry):
        return path
    if not download:
        if path.exists():
            raise ValueError(f"Source checksum or size mismatch: {path}")
        raise FileNotFoundError(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    pending = None
    try:
        with NamedTemporaryFile(dir=path.parent, suffix=".part", delete=False) as temp:
            pending = Path(temp.name)
            with urlopen(entry["url"], timeout=60) as response:
                copyfileobj(response, temp, length=1024 * 1024)
        if not _matches(pending, entry):
            raise ValueError(f"Downloaded source checksum or size mismatch: {path}")
        pending.replace(path)
    finally:
        if pending is not None:
            pending.unlink(missing_ok=True)
    return path


def stage_source(cache: Path, lock: dict, *, download: bool) -> Path:
    """Stage the files the conversion reads in their native directory layout."""
    root = cache / lock["dataset"]
    for entry in lock["files"]:
        _verified_file(root, entry, download=download)
    return root
