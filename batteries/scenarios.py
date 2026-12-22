"""Fixed-volume cell substitution, optional batch runs and historical records."""

import argparse, csv, math
from pathlib import Path
from cltc.model import ranges, load_trace

ROOT = Path(__file__).resolve().parent
VOLUME = 108.32448
FIXED_KG = 1665.712


def estimate(wh_l, wh_kg, trace=None):
    """Return gross kWh, loaded kg, CLTC-P km and 120 km/h km."""
    if not all(math.isfinite(x) and x > 0 for x in (wh_l, wh_kg)):
        raise ValueError("Both densities must be positive and finite")
    kwh = wh_l * VOLUME / 1000
    kg = FIXED_KG + 1000 * kwh / wh_kg
    return kwh, kg, *ranges(kwh, kg, trace=trace)


def read(path):
    with path.open(encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))


def save(path, rows):
    with path.open("w", newline="", encoding="utf-8") as f:
        out = csv.DictWriter(f, fieldnames=list(rows[0]), lineterminator="\n")
        out.writeheader()
        out.writerows(rows)


def records(rows, firm=None, end=2026):
    """Independent records. Keep the earlier sample on exact ties."""
    filtered = [r for r in rows if firm is None or r["manufacturer"] == firm]
    filtered.sort(key=lambda r: int(r["year"]))
    if not filtered:
        raise ValueError("No eligible cells")
    result = []
    for y in range(int(filtered[0]["year"]), end + 1):
        eligible = [r for r in filtered if int(r["year"]) <= y]
        line = dict(
            manufacturer=firm or "All",
            year=y,
            new_rows=sum(int(r["year"]) == y for r in eligible),
        )
        for label in ["cltc", "highway"]:
            key = label + "_km"
            winner = max(eligible, key=lambda r: float(r[key]))
            line.update(
                {
                    key: round(float(winner[key]), 5),
                    label + "_id": winner["id"],
                    label + "_year": winner["year"],
                }
            )
        result.append(line)
    return result


def export(rows, out):
    out.mkdir(exist_ok=True, parents=True)
    save(out / "annual.csv", records(rows))
    save(
        out / "by_company.csv",
        [
            x
            for f in sorted({r["manufacturer"] for r in rows})
            for x in records(rows, f)
        ],
    )


def batch(file, trace=None):
    result = []
    for r in read(file):
        _, _, cl, hw = estimate(float(r["wh_l"]), float(r["wh_kg"]), trace)
        result.append(
            dict(
                id=r["id"],
                year=int(r["year"]),
                manufacturer=r["manufacturer"],
                cltc_km=cl,
                highway_km=hw,
            )
        )
    return result


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    g = p.add_mutually_exclusive_group()
    g.add_argument("--density", nargs=2, type=float, metavar=("Wh/L", "Wh/kg"))
    g.add_argument("--input", type=Path, help="Local density CSV")
    p.add_argument("--trace", type=Path, help="Optional CLTC-P track")
    a = p.parse_args()
    t = load_trace(a.trace, "CLTC-P") if a.trace else None
    if a.density:
        print(
            "Gross {:.3f} kWh | Loaded {:.2f} kg | CLTC-P {:.2f} km | 120 km/h {:.2f} km".format(
                *estimate(*a.density, t)
            )
        )
    elif a.input:
        r = batch(a.input, t)
        dest = ROOT.parent / "local" / "results"
        export(r, dest)
        save(dest / "estimates.csv", r)
        print(dest)
    else:
        if t is not None:
            p.error("Choose --input or --density to use --trace")
        r = read(ROOT / "cell_results.csv")
        export(r, ROOT / "results")
        print(records(r)[-1])
