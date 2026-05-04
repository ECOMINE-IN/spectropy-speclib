"""Load curated REE subset and resample spectra to a target wavelength grid."""

from __future__ import annotations

from pathlib import Path
import csv
import numpy as np

DATA_DIR = Path(__file__).resolve().parents[2] / "data"


def load_ree_subset() -> list[dict[str, str]]:
    """Return the REE subset as a list of dicts."""
    rows: list[dict[str, str]] = []
    with (DATA_DIR / "ree_subset.csv").open(newline="", encoding="utf-8") as f:
        for row in csv.DictReader(f):
            rows.append(row)
    return rows


def resample(
    src_wavelengths_nm: np.ndarray,
    src_reflectance: np.ndarray,
    target_wavelengths_nm: np.ndarray,
) -> np.ndarray:
    """Linear-interpolate a single spectrum to a target wavelength grid."""
    return np.interp(target_wavelengths_nm, src_wavelengths_nm, src_reflectance)
