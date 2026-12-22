# 01 · Model Y CLTC-P simulation

[Project overview](../README.md) · [Battery study](../batteries/) · [References 1–8](../REFERENCES.md)

The [Python model](model.py) estimates energy at the battery terminals for a standard driving cycle and a steady highway speed. Run `python -m cltc.model` from the repository root to reproduce the reference result. The [results directory](results/) contains the calibration checks and sensitivity tables.

## Performance

| Check | Simulation | Comparison | Relative error |
|---|---:|---:|---:|
| Long Range RWD, 19-inch CLTC-P | 814.58 km | 821 km | −0.78% |
| Long Range RWD, 20-inch CLTC-P, wheel-ratio extrapolation | 749.41 km | 756 km | −0.87% |
| Standard RWD, change mass and energy only | 643.04 km | 593 km | +8.44% |
| 120 km/h battery consumption | 165.45 Wh/km | 173 Wh/km | −4.36% |
| 120 km/h, matched 77.3 kWh usable | 467.20 km | 447 km | +4.52% |

The 19-inch result meets the 2% comparison target. The China rating was known during development but was excluded from the V2 fitting objective. The 20-inch comparison borrows the AWD ratio 690/750. The standard variant uses 62.5 kWh and 1,921 kg before payload. Both are transfer checks.

The stock calculation assumes 78.4 kWh gross, 95% usable, 1,891 kg curb mass and 75 kg payload. At 91.43 Wh/km on CLTC-P and 165.45 Wh/km at constant speed, 74.48 kWh supplies 814.58 and 450.16 km respectively. The Thailand comparison used a different usable energy at 19 °C. Comparing 450.16 directly with 447 would hide this difference.

## Physical model

For each one-second interval, use midpoint speed $v$ in m/s and acceleration $a$ in m/s². Let $m$ be loaded vehicle mass. Convert the road load to SI units and scale its first two terms by mass relative to the US dynamometer test mass $m_0$. Applying this scaling across versions is an assumption.

$$F=(A+Bv)m/m_0+Cv^2,\qquad P_w=(F+(m+m_{rot})a)v$$

Wheel inertia adds about 24.75 kg during acceleration and braking. At zero grade and wind the fitted road load already includes speed-dependent forces. Positive wheel work draws energy through the effective drive efficiency. Regeneration tapers below 2 m/s and is capped at 60 kW at the wheel.

$$P_{DC}=\frac{\max(P_w,0)}{\eta_d}-\eta_r\min(\max(-P_w,0),60000)\min(1,v/2)+200$$

$$e=\frac{\sum P_{DC}\Delta t}{3.6\sum v\Delta t}\quad[\mathrm{Wh/km}],\qquad R=1000 E_{usable}/e$$

The 200 W auxiliary load represents mild conditions without cabin climate control. CLTC-P covers 14.47975 km in 1,800 s. The 120 km/h case excludes the initial acceleration. Energy is measured at the battery terminals.

## Calibration and robustness

The fit uses five later UDDS and HWFET phases from one US certification session, test TTSL10090507. Standard profiles approximate the actual traces. Phases 4 and 8 lack confirmed second-by-second speeds. The initial phase is evaluated separately.

[Validation code](validation.py) fits inverse drive efficiency and net regenerative efficiency using pseudo-Huber loss at 2 Wh/km with quadratic priors anchored to 94% and 82%. Effective efficiencies are 95.26% and 81.13%. These summarize combined losses. The five observations span only two distinct cycles.

- [Leave-one-phase-out checks](results/backtest.csv) give 1.77% mean absolute percentage error for five phases. Phase 1 is underestimated by 15.99%. Counting that check raises the six-phase average to 4.14%.
- [Single-parameter tests](results/perturb.csv) vary ten inputs independently. [Joint tests](results/stability.csv) enumerate all 1,024 endpoint combinations. The extremes describe deterministic scenarios. They have no assigned probabilities.
- [Refitting](results/robustness.csv) after shifting one observed phase by ±10% changes CLTC-P range by up to 1.61% and highway range by 1.41%. Bounded least squares without priors yields 2.98% and 6.00% respectively.

| Relative change in one input | Largest CLTC-P change | Largest 120 km/h change |
|---|---:|---:|
| ±1% | 1.56% | 1.00% |
| ±2% | 3.15% | 2.00% |
| ±5% | 7.96% | 5.00% |

## Local traces

The default [cycle integrals](cycle_integrals.csv) store calculated positive work, recoverable negative work and auxiliary energy per kilometre at loaded masses from 1,650 to 3,000 kg. Linear interpolation with a maximum 5 kg spacing differed from exact integration by less than 0.00002 km across the 155 reference estimates. The stock point is included explicitly. Use the full trace to change road load, recovery limits or auxiliary power.

Obtain the following files separately under the terms of references 4 and 5. Place them in the ignored directory `local/` at the repository root.

| Name | Format |
|---|---|
| cltc.csv | One CSV header, 1,801 rows of seconds and km/h |
| uddscol.txt | Two headers, 1,370 whitespace-separated rows of seconds and mph |
| hwycol.txt | Two headers, 766 whitespace-separated rows of seconds and mph |

```bash
python -m cltc.model --trace local/cltc.csv
python -m cltc.model --trace local/cltc.csv --regenerate
python -m cltc.validation
```

For the optional mechanical check install fastsim==3.1.0 and place the pinned vehicle template from reference 6 at `local/base2200.yaml`. Run `python -m cltc.check_fast`. The [archived comparison](results/fastsim_check.json) aligns the constant and quadratic terms and omits the linear term in both implementations for this check alone. The two wheel-work integrals match to floating-point precision. This verifies mechanics under aligned assumptions. Battery efficiency and real range still require independent testing.
