# Fact check: arctic-sea-ice-volume

Claims to check: README lede, "What stands out", Data counts, caveats, the `description` in datapackage.json, the view, and the licence and citation statements.

Rebuild: `python3 scripts/build.py` (must leave `data/` unchanged). Recompute every number from the CSVs, and cross-check against `archive/PIOMAS.monthly.Current.v2.1.csv` (more decimals) and the daily file. Check the date mapping for leap years. Source page with formats and citations: `archive/data-page.html`; live https://psc.apl.uw.edu/research/projects/arctic-sea-ice-volume-anomaly/ (notice of 24 March 2026 about NCEP/NCAR R1).

Claims not in the data: PIOMAS method and its uncertainty (Schweiger et al. 2011, doi:10.1029/2011JC007084); the forcing discontinuation.
