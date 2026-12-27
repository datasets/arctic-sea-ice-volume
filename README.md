Arctic sea ice is shrinking in thickness as well as area. In September, when the ice is at its yearly low, its volume has fallen by three-quarters: from 16,900 km³ in 1979 to 4,000 km³ in 2025. The lowest September was 2012, at 3,800 km³, and 2025 had the lowest yearly average in the series, half the 1979 level. This dataset gives Arctic sea ice volume daily from January 1979 to February 2026, monthly, and as yearly summaries, from PIOMAS, the ice-ocean model run by the University of Washington's Polar Science Center.

## What stands out

- **September ice volume has fallen by more than two-thirds between the first ten years and the last.** It averaged 15,000 km³ in the first ten years of the series (1979 to 1988) and 4,600 km³ in the last ten (2016 to 2025).
- **2025 had the lowest average volume in the series**: 12,800 km³ over the year (the mean of its twelve monthly values), against 25,400 km³ in 1979, essentially tied with 2017 (12,900 km³).
- **April ice volume has fallen too.** April volume, near the yearly high, fell from 33,000 km³ in 1979 to 21,700 km³ in 2025; the lowest was 2017 (20,700 km³).
- **February 2026 was the second-lowest February** in the series: 17,700 km³, after 2017 (17,400 km³).

## Data

- `data/arctic-sea-ice-volume-yearly.csv`: one row per year, 1979 to 2025 (47 rows): annual mean, September and April volume, and the lowest and highest daily volume.
- `data/arctic-sea-ice-volume-monthly.csv`: monthly mean volume, January 1979 to February 2026 (566 rows).
- `data/arctic-sea-ice-volume-daily.csv`: daily volume, 1 January 1979 to 28 February 2026 (17,214 rows). PIOMAS models 365 days a year, so 31 December is missing in leap years.

Volumes are in thousand km³ over the whole PIOMAS Arctic domain. The monthly values are PIOMAS's own monthly product, not averages of the daily rows, so the two can differ slightly.

## Caveats

- **This is a model, not a measurement.** PIOMAS combines a sea ice and ocean model with satellite ice concentration and sea surface temperatures; there is no direct measurement of total Arctic ice volume. Its authors put the uncertainty of the monthly anomalies (departures from the average for that month) at about 750 km³, and of the long-term trend at about 1,000 km³ per decade ([Schweiger et al. 2011](https://doi.org/10.1029/2011JC007084)).
- **The series stops in February 2026.** The weather reanalysis that drives PIOMAS (NCEP/NCAR R1) was discontinued on 18 March 2026. The Polar Science Center says it needs replacement forcing and a recalibration; whether and when the series resumes is uncertain.

## Source and licence

Polar Science Center, Applied Physics Laboratory, University of Washington, [PIOMAS ice volume data](https://psc.apl.uw.edu/research/projects/arctic-sea-ice-volume-anomaly/data/), version 2.1: the daily volume file (`PIOMAS.vol.daily.1979.2026.Current.v2.1.dat.gz`) and the monthly table (`PIOMAS.2sst.monthly.Current.v2.1.txt`). Retrieved 13 December 2026 and archived in `archive/` with the data page.

Cite as the source asks: Schweiger, A., R. Lindsay, J. Zhang, M. Steele, H. Stern, and R. Kwok (2011), Uncertainty in modeled Arctic sea ice volume, J. Geophys. Res., 116, C00D06, [doi:10.1029/2011JC007084](https://doi.org/10.1029/2011JC007084); and for the model, Zhang, J., and D. A. Rothrock (2003), Mon. Weather Rev., 131, 845–861.

Licence: the Polar Science Center states no licence; it publishes the files for download and asks for the citations above. The values are model estimates, which as facts are not protected by copyright in the United States, where they are published, so this dataset republishes them with that credit.

Changes made here: dates added to the daily series, months not yet modelled (coded −1) dropped, yearly summaries computed from the monthly and daily values. The Polar Science Center has not endorsed these changes.

## Upkeep

Frozen snapshot retrieved on 13 December 2026, ending at 28 February 2026, the last day PIOMAS has published. `scripts/build.py` rebuilds every CSV from `archive/`.
