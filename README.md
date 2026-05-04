# spectropy-speclib

> Curated spectral libraries used by Spectropy for REE & critical-mineral mapping. Pulls from USGS splib07a and ECOSTRESS, plus an REE-focused subset.

[![Apache 2.0](https://img.shields.io/badge/license-Apache--2.0-blue)](LICENSE)

## What's in here

| File | Source | License | Notes |
|------|--------|---------|-------|
| `data/usgs_splib07a/` | [USGS Spectral Library v7](https://www.usgs.gov/labs/spectroscopy-lab/science/spectral-library) | Public domain | ~2400 entries, ASCII format |
| `data/ecostress/` | [ECOSTRESS Spectral Library v1.0](https://speclib.jpl.nasa.gov/) | Public, citation requested | JPL |
| `data/ree_subset.csv` | Curated by Spectropy | Apache-2.0 | Working list for the MVP |
| `data/lib_metadata.csv` | Curated by Spectropy | Apache-2.0 | Spectral feature wavelengths, group, references |

> **RELAB (Brown Univ.)** — REE-relevant samples available on request. Not redistributed here. See `docs/RELAB_REQUEST.md`.

## REE / Li target list (data/ree_subset.csv)

These are the minerals the MVP will look for, with their diagnostic wavelengths:

| Mineral | Group | Diagnostic absorption (nm) | Notes |
|---------|-------|----------------------------|-------|
| Monazite | LREE phosphate | 580, 740, 800 (Nd³⁺) | Sharp |
| Allanite | LREE epidote | 580, 740, 800 (Nd³⁺) | Sharp |
| Bastnäsite | LREE fluoride-carbonate | 580, 740, 800 (Nd³⁺) | Sharp |
| Xenotime | HREE phosphate | weak; rely on host context | |
| Spodumene | Li pyroxene | 2200 region (weak) | |
| Lepidolite | Li mica | 2190–2200 (Al-OH) | Strong proxy |
| Muscovite | mica | 2200 (Al-OH) | Pegmatite proxy |
| Tourmaline | borosilicate | 2230, 1400 | Pegmatite indicator |
| K-feldspar | host rock | — | Background |
| Biotite | mica | 2240–2260 (Fe-Mg-OH) | Background |
| Chlorite | phyllosilicate | 2260, 2350 | Alteration |
| Sericite | fine muscovite | 2200 | Hydrothermal alteration |

## Install / Use

```bash
pip install -r requirements.txt
python -m spectropy_speclib.fetch usgs        # downloads + unpacks splib07a
python -m spectropy_speclib.fetch ecostress   # downloads ECOSTRESS bundle
python -m spectropy_speclib.cli list-ree
```

## Project layout

```
src/spectropy_speclib/
├── __init__.py
├── loader.py     # load and resample spectra to PRISMA/EnMAP wavelengths
├── fetch.py      # download scripts for USGS / ECOSTRESS
└── cli.py
data/
├── ree_subset.csv
├── lib_metadata.csv
└── README.md     # how to populate USGS / ECOSTRESS folders
```

## Attribution

When reusing spectra from this repo, cite the original sources:
- USGS: Kokaly et al. (2017) USGS Spectral Library Version 7
- ECOSTRESS: Meerdink et al. (2019) ECOSTRESS Spectral Library v1.0

## Contact

Spectropy · enquiry@spectropy.space
