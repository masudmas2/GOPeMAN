# GOPeMAN
# GOPeMAN — Version 2.0 Publication Package

## Scientific status
GOPeMAN is a research proposal, not a confirmed physical theory. Version 2 defines one explicit candidate pair-scalar, P_GOP = eta * delta^2 * chi_eff^2, but this candidate was introduced after the archived 85-event pilot existed. Therefore every P_GOP statistic on that archive is exploratory. A confirmatory test must freeze the candidate before accessing a new test set.

## Contents
- `GOPeMAN_v2.0.pdf` — manuscript
- `GOPeMAN_v2.0.docx` — editable manuscript
- `gwtc_full_raw.csv` — archived 85-event pilot dataset used in §§7.2–7.3
- `gopeman_pilot_analysis_85event.py` — reproduces the archived in-sample pilot and exploratory P_GOP diagnostics
- `gopeman_pilot_loocv.py` — reproduces the archived LOOCV diagnostics
- `ZENODO_METADATA.md` — recommended metadata
- `REPRODUCTION_CHECK.txt` — checked outputs

## Key methodological corrections in v2.0
1. The candidate is called a symmetric, dimensionless pair scalar rather than an established physical invariant.
2. The paper states why the candidate has its chosen low-order form and explicitly says the choice is not unique or first-principles derived.
3. The post-hoc status of the candidate is explicit; the archived P_GOP results are exploratory only.
4. The misleading `full_catalog` script name was removed because the bundled CSV is an 85-event snapshot, not the complete current GWTC-5.0 catalog.
5. The reproducibility statement now distinguishes the fully bundled 85-event analysis from the 10-event GWTC-1 pilot, whose raw input is not bundled.
6. Current GWTC-5.0 scale is described without an outdated fixed “200+ BBH” shorthand. The LVK reports 390 cumulative transients and 161 new O4b signals consistent with BBH mergers.
7. The NSBH section no longer claims that only one NSBH event exists; it distinguishes the astrophysical catalog from the manuscript's BBH-oriented data filter.
8. The earlier heuristic 15–20 event NSBH sample-size claim was removed in favor of prospective power analysis.

## Reproduction
From this directory:
```bash
python gopeman_pilot_analysis_85event.py
python gopeman_pilot_loocv.py
```
These scripts require Python, NumPy, and SciPy.

## Confirmatory protocol
A future confirmatory analysis must use a verified independent NR-calibrated model, full posterior uncertainty propagation, selection-effect treatment, a pre-specified likelihood/model comparison, a held-out test set, and independent replication.
