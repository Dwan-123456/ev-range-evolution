"""Build a standalone report and the GitHub overview chart from derived outputs only."""

import json
from pathlib import Path
from batteries.scenarios import read, ROOT, records
from cltc.model import ROOT as C, ROAD, M0, DEFAULT_ETA, DEFAULT_REGEN

cells = read(ROOT / "cell_results.csv")
series = {"All": records(cells)}
for firm in sorted(set(x["manufacturer"] for x in cells)):
    series[firm] = records(cells, firm)


def svg():
    lines = [
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 940 410" font-family="Arial,sans-serif" font-size="14" fill="#2e475b"><rect width="940" height="410" rx="12" fill="#f7fafc"/><text x="48" y="36" font-size="22" font-weight="bold">Best estimated range by year · km</text>'
    ]
    for d in range(0, 901, 150):
        y = 340 - 0.29 * d
        lines.append(
            f'<path d="M70 {y}H861" stroke="#d7e1e7"/><text x="55" y="{y+5}" text-anchor="end">{d}</text>'
        )
    for yr in [1998, 2002, 2006, 2010, 2014, 2018, 2022, 2026]:
        lines.append(
            f'<text x="{70+(yr-1998)*28}" y="365" text-anchor="middle">{yr}</text>'
        )
    for offset, key, color, title in [
        (565, "cltc_km", "#007966", "CLTC-P"),
        (715, "highway_km", "#b94e19", "120 km/h"),
    ]:
        path = ""
        for r in series["All"]:
            if r["year"] < 1998:
                continue
            x = 70 + (r["year"] - 1998) * 28
            val = r[key]
            y = 340 - 0.29 * val
            path += f"H{x}V{y:.2f}" if path else f"M{x} {y:.2f}"
        lines.append(
            f'<path d="{path}" stroke="{color}" stroke-width="3" fill="none"/><g fill="{color}" font-weight="bold"><text x="{offset}" y="36">{title}</text><circle cx="{x}" cy="{y}" r="5"/><text x="{x+13}" y="{y+5}">{val:.1f}</text></g>'
        )
    lines.append(
        '<text x="48" y="396">1998–2026 detail  /  Earlier records start in 1903. Flat segments carry the previous best estimate forward.</text></svg>'
    )
    return "".join(lines)


chart = svg()
(ROOT / "results" / "range.svg").write_text(chart, encoding="utf-8")
data = dict(
    road=ROAD,
    ref=M0,
    drive=DEFAULT_ETA,
    regen=DEFAULT_REGEN,
    cells=cells,
    series=series,
    grid=[[float(x) for x in r.values()] for r in read(C / "cycle_integrals.csv")],
)
base = Path(__file__).resolve().parent
template = (base / "report.template").read_text(encoding="utf-8")
(base / "report.html").write_text(
    template.replace("@@CHART@@", chart).replace(
        "@@DATA@@", json.dumps(data, separators=(",", ":")).replace("<", "\\u003c")
    ),
    encoding="utf-8",
)
