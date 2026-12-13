#!/usr/bin/env python3
"""Build Arctic sea ice volume tables from the PIOMAS v2.1 files in archive/ (Polar Science Center, UW)."""
import csv, datetime, gzip, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
A = os.path.join(ROOT, "archive")
OUT = os.path.join(ROOT, "data")


def write(name, header, rows):
    with open(os.path.join(OUT, name), "w", newline="") as fh:
        w = csv.writer(fh, lineterminator="\n")
        w.writerow(header)
        w.writerows(rows)


def main():
    os.makedirs(OUT, exist_ok=True)
    # Daily: year, day of year, volume (1000 km3). PIOMAS integrates 365 days a year, so the
    # last day of a leap year is missing; day n is 1 January + (n - 1) days.
    daily = []
    with gzip.open(os.path.join(A, "PIOMAS.vol.daily.1979.2026.Current.v2.1.dat.gz"), "rt") as fh:
        next(fh)
        for line in fh:
            y, d, v = line.split()
            y, d, v = int(y), int(d), float(v)
            date = datetime.date(y, 1, 1) + datetime.timedelta(days=d - 1)
            daily.append([date.isoformat(), y, d, f"{v:.3f}"])
    write("arctic-sea-ice-volume-daily.csv", ["date", "year", "day_of_year", "volume_1000km3"], daily)

    monthly = []
    for line in open(os.path.join(A, "PIOMAS.2sst.monthly.Current.v2.1.txt")):
        p = line.split()
        if not p:
            continue
        y = int(p[0])
        for m, v in enumerate(p[1:], start=1):
            if float(v) >= 0:  # -1 marks months not yet modelled
                monthly.append([f"{y}-{m:02d}", y, m, f"{float(v):.3f}"])
    write("arctic-sea-ice-volume-monthly.csv", ["month", "year", "month_number", "volume_1000km3"], monthly)

    # Yearly: complete years only
    by_year = {}
    for _, y, m, v in monthly:
        by_year.setdefault(y, {})[m] = float(v)
    dmin, dmax = {}, {}
    for _, y, _, v in daily:
        v = float(v)
        dmin[y] = min(dmin.get(y, v), v)
        dmax[y] = max(dmax.get(y, v), v)
    yearly = []
    for y, ms in sorted(by_year.items()):
        if len(ms) == 12:
            yearly.append([y, f"{sum(ms.values()) / 12:.3f}", f"{ms[9]:.3f}", f"{ms[4]:.3f}", f"{dmin[y]:.3f}", f"{dmax[y]:.3f}"])
    write("arctic-sea-ice-volume-yearly.csv",
          ["year", "annual_mean_1000km3", "september_1000km3", "april_1000km3", "daily_minimum_1000km3", "daily_maximum_1000km3"], yearly)
    print(len(daily), "days;", len(monthly), "months;", len(yearly), "years")


if __name__ == "__main__":
    main()
