# Model Y range at fixed battery volume

How far could the same car travel if only its cells changed? This study separates the energy the vehicle needs from the energy that fits inside it.

| Part | Question | Result |
|---|---|---|
| [01 · CLTC-P model](cltc/) | How closely does the model reproduce the reference Model Y? | 814.6 km against 821 km published, a −0.78% difference |
| [02 · Battery comparison](batteries/) | Which cell in the sample gives the longest ideal range in each year? | The 2026 record is 874.1 km on CLTC-P and 477.8 km at 120 km/h |

![Highest estimated range per year from 1998 through 2026](batteries/range.svg)

The reference vehicle is a China-market Tesla Model Y Long Range RWD with 19-inch wheels. Its steady 120 km/h estimate is **450.2 km**. The highway comparison misses the 2% target by a meaningful margin. With the road test's usable energy, the simulation overpredicts its distance by **4.52%**. See [validation](cltc/README.md#performance).

## Run the study

Download [report.html](report.html) and open it locally in a browser. It works offline. The calculator uses two inputs, volumetric energy density in Wh/L and specific energy in Wh/kg.

For the Python version, run these commands from the repository root with Python 3.11 or newer. Tested with Python 3.12, NumPy 2.3.5 and SciPy 1.17.0.

```bash
python -m pip install -r requirements.txt
python -m cltc.model
python -m batteries.scenarios --density 900 350
python -m batteries.scenarios
python report.py
python -m unittest -v
```

The first simulation uses derived cycle integrals. The second tests a hypothetical cell. The last three commands rebuild the annual tables, render the chart and offline report, and run the tests. [Exact time-step simulation](cltc/README.md#local-traces) and [custom battery batches](batteries/README.md#your-own-cells) accept locally supplied inputs.

## How to read the estimates

- **Scope.** 155 application estimates, nine manufacturers and five country groups. The year series spans 1903–2026. The first usable observation may postdate the start of production. The 1916–1997 gap carries the earlier record forward.
- **Comparability.** The best 2026 result uses a manufacturer announcement. The difference from the 2020 highway record is just 1.9 km. A 1% change in the assumed volumetric density can reverse the ranking.
- **Feasibility.** Holding net cell volume constant isolates one engineering question. Packaging, peak current, thermal management, safety and cycle life can prevent a real installation from achieving these results.

## Sources and license

[References](REFERENCES.md) cross-link the study to the external literature. [MIT](LICENSE) covers the original software. Third-party data and driving schedules are cited for reference only and excluded from the release. The historical CSVs contain the project's calculated distances. Recomputing each historical distance from the original specifications requires separate access to those inputs.

Independent research project. No affiliation with Tesla or the cited suppliers.
