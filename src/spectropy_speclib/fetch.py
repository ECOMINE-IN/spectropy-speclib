"""Download scripts for external spectral libraries."""

from __future__ import annotations

import sys
from pathlib import Path

DATA_DIR = Path(__file__).resolve().parents[2] / "data"

USGS_SPLIB07A_URL = (
    "https://crustal.usgs.gov/speclab/splib07/data_from_splib07a.zip"
)
ECOSTRESS_BUNDLE_URL = (
    "https://speclib.jpl.nasa.gov/downloads/ECOSTRESS-1-Library.zip"
)


def fetch_usgs() -> None:
    """Download and extract USGS splib07a into data/usgs_splib07a/."""
    raise NotImplementedError("Implement in Week 1")


def fetch_ecostress() -> None:
    """Download and extract ECOSTRESS library into data/ecostress/."""
    raise NotImplementedError("Implement in Week 1")


if __name__ == "__main__":
    target = sys.argv[1] if len(sys.argv) > 1 else "usgs"
    if target == "usgs":
        fetch_usgs()
    elif target == "ecostress":
        fetch_ecostress()
    else:
        sys.exit(f"unknown target: {target}")
