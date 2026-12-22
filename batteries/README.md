# 02 · Ideal range with different cells

[Project overview](../README.md) · [Vehicle model](../cltc/) · [Annual records](results/annual.csv) · [By manufacturer](results/by_company.csv) · [155 calculated results](cell_results.csv) · [Bibliography](../REFERENCES.md)

What happens when a new cell stores more energy per litre but weighs more? The model keeps the casing, non-cell components, payload and operating conditions fixed. Each cell must supply a pair of densities measured at the same level.

## Calculation

The net volume proxy is 108.32448 L, estimated from a related 4,416-cell layout. It represents the cells alone. Fixed mass including the driver is 1,665.712 kg. These estimates introduce uncertainty when transferred to other packaging designs.

$$E_{gross}=108.32448 D_v/1000,\qquad m=1665.712+1000E_{gross}/D_m$$

Here $D_v$ is in Wh/L and $D_m$ is in Wh/kg. The gross capacity is in kWh and the loaded mass in kg. The [vehicle model](../cltc/model.py) then updates rolling and inertial loads at that mass. Usable fraction stays at 95%.

| Hypothetical Wh/L | Wh/kg | Gross kWh | Loaded kg | CLTC-P km | 120 km/h km |
|---:|---:|---:|---:|---:|---:|
| 900 | 350 | 97.49 | 1,944.3 | 1,020.2 | 561.8 |
| 1,000 | 400 | 108.32 | 1,936.5 | 1,136.5 | 625.0 |
| 1,200 | 500 | 129.99 | 1,925.7 | 1,368.7 | 751.3 |

These scenarios are excluded from the historical ranking. For a packaging check, scaling the first BMW i3 battery by later published cell density ratios overshoots the next two gross capacities by 5.54% and 5.25% (references 9 and 12). An unchanged pack envelope still permits internal changes.

## Annual selection

![Historical record progression](results/range.svg)

The sample groups CATL and BYD under China, Panasonic and AESC under Japan, LG Energy Solution and Samsung SDI under South Korea, Edison and Tesla under the US, and Saft under France. The labels describe the study's historical grouping. Product names may identify a vehicle or test application. Multiple sources may describe the same family.

For each year and driving condition, select the largest calculated distance available up to that year. Resolve ties by earlier date then input order. Keep the previous record when no new result improves it. The sample starts when comparable data become available. It includes traction cells from BEVs, hybrids and plug-in hybrids, as well as automotive announcements. Model years, teardown dates and publication years can differ.

| Year | Source ID | CLTC-P km | 120 km/h km |
|---|---|---:|---:|
| 1903 | C126 · Edison | 63.6 | 34.7 |
| 1998 | C090 · Saft | 369.2 | 202.1 |
| 2008 | C024 · Panasonic | 541.1 | 298.4 |
| 2020 | C040 · Panasonic | 860.1 | 475.9 |
| 2026 | C013 · CATL announcement | 874.1 | 477.8 |

C013 is based on manufacturer specifications. A production installation has not been independently verified here. The 2020 and 2026 highway results are too close to establish a reliable ranking. No new comparable samples were found for 1916–1997.

## Your own cells

Use a local CSV with the following schema. The example is synthetic. Supply unique IDs and positive finite densities. The study ends in 2026.

```csv
id,year,manufacturer,wh_l,wh_kg
demo1,2024,Example,700,250
demo2,2026,Example,900,350
```

```bash
python -m batteries.scenarios --density 900 350
python -m batteries.scenarios --input local/custom.csv
python -m batteries.scenarios --input local/custom.csv --trace local/cltc.csv
```

Batch output goes to `local/results/`. Run `python -m batteries.scenarios` without arguments to rebuild [the two annual tables](results/) from the published distances. Run `python report.py` separately to refresh the chart and interactive report. Exact integration requires a local CLTC-P trace. The offline mode rejects masses outside its precomputed range.

## Separate hydrogen comparison

[Fuel-cell code](hydrogen.py) and [calculated results](results/hydrogen.csv) are a separate illustration. Run `python -m batteries.hydrogen` with a local trace. An 80 kW generator at an assumed 55% net efficiency supplies a charge-sustaining buffer. With 6.69 kg usable hydrogen the system needs roughly 409 L including storage, generator and buffer. The comparison does not establish packaging feasibility and is excluded from the fixed-volume records.
