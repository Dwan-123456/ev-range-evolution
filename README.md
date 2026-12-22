# EV Range Evolution

**How far could a Tesla Model Y travel with cells from 1903?** The model estimates **63.6 km** on the CLTC-P cycle and **34.7 km** at a steady 120 km/h using an early Edison traction cell. With the highest-ranking 2026 specification in the sample, those estimates reach **874.1 km** and **477.8 km**.

This is a controlled simulation. The car keeps the same body, drivetrain, payload and **108.32 litres of net cell space**. Energy per litre determines how much energy fits. Energy per kilogram determines how heavy the cells are, which changes the energy needed to drive the car.

[Offline calculator](report.html) · [Vehicle model](cltc/) · [Battery study](batteries/) · [References](REFERENCES.md)

![Highest estimated CLTC-P and 120 km/h range from 1998 to 2026](batteries/results/range.svg)

## 1. Check the vehicle model

The reference car is a China-market Model Y Long Range RWD with 19-inch wheels, a 75 kg payload and an assumed 74.48 kWh of usable energy.

| Test | Estimated range | Comparison | Relative error |
|---|---:|---:|---:|
| CLTC-P | 814.6 km | 821 km published | −0.78% |
| Steady 120 km/h, stock energy | 450.2 km | — | — |
| Steady 120 km/h, matched to the road test's 77.3 kWh | 467.2 km | 447 km measured | +4.52% |

Only the first comparison meets the 2% target. The published CLTC-P rating was known during development. The model uses US test phases for calibration. [See the equations, sensitivity tests and cross-market limitations](cltc/README.md#performance).

## 2. Explore the battery history

The study compares [155 application estimates](batteries/cell_results.csv) from nine manufacturers in five country groups. For each driving condition, the [annual series](batteries/results/annual.csv) keeps the longest range available by that year. The [manufacturer series](batteries/results/by_company.csv) applies the same rule separately to each supplier.

- **Gaps in coverage.** The series begins in 1903. From 1916 through 1997 no new comparable samples were available. A flat line carries the last record forward.
- **Small differences.** The 2026 result uses an announced specification. Its highway advantage over the 2020 sample is just 1.9 km. A 1% change in assumed volumetric density can reverse their ranking.
- **Physical limits.** These estimates assume each cell can deliver the required power. Early cells may be unable to sustain highway speed. A real installation would also need checks for packaging, thermal management, current limits, safety and cycle life.

## Try it locally

Download [report.html](report.html) with GitHub's **Download raw file** button and open it in a browser. Change the cell densities, select a manufacturer or export a year-by-year CSV. The report runs offline.

For Python 3.11 or newer, run these commands from the repository root.

```bash
python -m pip install -r requirements.txt
python -m cltc.model
python -m batteries.scenarios --density 900 350
```

The last command tries a hypothetical 900 Wh/L, 350 Wh/kg cell. Expect 97.49 kWh gross, 1,020.2 km on CLTC-P and 561.8 km at 120 km/h.

To rebuild the annual tables from the published distances, regenerate the chart and report, and run the tests, use the commands below.

```bash
python -m batteries.scenarios
python report.py
python -m unittest -v
```

The default model runs from derived cycle integrals. For additional inputs, see [time-step simulation](cltc/README.md#local-traces) and [custom battery batches](batteries/README.md#your-own-cells). The optional trace test skips when the local CLTC-P file is absent. Tested with Python 3.12, NumPy 2.3.5 and SciPy 1.17.0.

## Sources and license

The [MIT license](LICENSE) applies to the original software. Third-party datasets and driving schedules are [cited for reference](REFERENCES.md) and excluded from the release. Recalculating every historical estimate from the original specifications requires separate access to those inputs.

Independent research project. No affiliation with Tesla or the cited suppliers.
