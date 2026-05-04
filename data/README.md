# spectropy-speclib · data/

This directory holds curated spectral metadata that **can** ship in the repo and the placement guide for the larger external libraries that **cannot**.

## Committed to git
- `ree_subset.csv` — Spectropy's working list of REE / Li / pegmatite indicator minerals
- `lib_metadata.csv` — index across libraries with feature wavelengths

## Not committed (fetch separately)
- `usgs_splib07a/` — populate via `python -m spectropy_speclib.fetch usgs`
- `ecostress/` — populate via `python -m spectropy_speclib.fetch ecostress`
- `relab/` — request access from Brown University; do not redistribute

## Why this split?
USGS and ECOSTRESS libraries are public domain but large (hundreds of MB). Keeping them out of git keeps clones fast and avoids accidental rehosting that breaks attribution. The fetch script downloads from the canonical source on demand.
