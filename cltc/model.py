"""Battery DC energy and distance for the Model Y. All time steps are one second."""

from pathlib import Path
import csv
import numpy as np

ROOT = Path(__file__).resolve().parent
LOCAL = ROOT.parent / "local"
# EPA road-load targets converted to N with speed in m/s (reference V2).
ROAD = (106.49042546933637, 2.4915772469157775, 0.3412210398510814)
M0 = 2041.165665
MROT = 4 * 0.815 / 0.36295**2
ET = 78.4
M1 = 1966.0
UTIL = 0.95
H120 = np.array([120 / 3.6] * 2)
DEFAULT_ETA, DEFAULT_REGEN = (0.9526242202224734, 0.8112792464731865)


def load_trace(path, cycle):
    """Read a locally supplied CLTC-P csv or EPA text file. Validate time and speed."""
    is_cltc = cycle == "CLTC-P"
    x = np.loadtxt(
        path, delimiter="," if is_cltc else None, skiprows=1 if is_cltc else 2
    )
    n = {"CLTC-P": 1801, "UDDS": 1370, "HWFET": 766}[cycle]
    if (
        x.shape != (n, 2)
        or not np.array_equal(x[:, 0], np.arange(n))
        or not np.isfinite(x).all()
        or x[:, 1].min() < 0
    ):
        raise ValueError(
            f"Invalid {cycle} trace. Expected {n} consecutive one-second observations starting at zero."
        )
    t = x[:, 1] / 3.6 if is_cltc else x[:, 1] * 0.44704
    if is_cltc and (
        abs(np.trapezoid(t) - 14479.75) > 0.5 or abs(t.max() * 3.6 - 114) > 0.01
    ):
        raise ValueError("Check the CLTC-P edition and units.")
    return t


def local_cycles():
    return tuple(
        load_trace(LOCAL / name, cycle)
        for name, cycle in [
            ("cltc.csv", "CLTC-P"),
            ("uddscol.txt", "UDDS"),
            ("hwycol.txt", "HWFET"),
        ]
    )


def wheel(t, m, roll=1.0, air=1.0, wind=0.0, rot=MROT, slope=0.0):
    """Midpoint speed, 1-second steps. wind in km/h, positive for headwind. slope in %."""
    v = (t[:-1] + t[1:]) * 0.5
    y = v + wind / 3.6
    a, b, c = ROAD
    load = (
        (a + b * v) * (m / M0) * roll + c * y * abs(y) * air
    ) + m * 9.81 * slope / 100
    return (load + (m + rot) * np.diff(t)) * v, v


def features(t, m, aux=200.0, cap=60, fade=2.0, **kw):
    w, v = wheel(t, m, **kw)
    denom = v.sum() * 3.6
    p = np.maximum(0, w)
    r = np.minimum(np.maximum(0, -w), cap * 1000) * np.minimum(1, v / fade)
    return np.array([p.sum(), -r.sum(), aux * len(v)]) / denom


def energy(parts, eta=DEFAULT_ETA, reg=DEFAULT_REGEN):
    if not 0 < eta <= 1 or not 0 <= reg <= 1:
        raise ValueError("Invalid efficiency")
    return parts @ np.array([1 / eta, reg, 1])


def rates(m=M1, eta=DEFAULT_ETA, reg=DEFAULT_REGEN, trace=None, **kw):
    """Return CLTC-P and steady 120 km/h consumption, Wh/km.

    The offline mass table contains cycle integrals calculated with the reference
    road load and recovery limits. Pass trace=... for any other conditions.
    """
    if not np.isfinite(m) or m <= 0:
        raise ValueError("Mass must be positive")
    if trace is None:
        if kw:
            raise ValueError(
                "Provide a speed trace when varying road load, recovery limits or accessories."
            )
        grid = np.loadtxt(ROOT / "cycle_integrals.csv", delimiter=",", skiprows=1)
        if not grid[0, 0] <= m <= grid[-1, 0]:
            raise ValueError("Mass outside the offline table. Supply a CLTC-P trace.")
        parts = np.array([np.interp(m, grid[:, 0], col) for col in grid.T[1:]])
    else:
        parts = features(trace, m, **kw)
    return np.array(
        [energy(parts, eta, reg), energy(features(H120, m, **kw), eta, reg)]
    )


def ranges(e=ET, m=M1, use=UTIL, **kw):
    """Distance in km from gross kWh, loaded mass in kg and usable fraction."""
    if not np.isfinite(e) or e <= 0 or not 0 < use <= 1:
        raise ValueError("Check energy and usable fraction")
    return e * use * 1000 / rates(m, **kw)


def regenerate(trace):
    rows = [
        [m, *features(trace, m)]
        for m in sorted(set(range(1650, 3001, 5)) | {1966, 1996})
    ]
    with (ROOT / "cycle_integrals.csv").open("w", newline="") as file:
        w = csv.writer(file, lineterminator="\n")
        w.writerow(
            [
                "loaded_kg",
                "positive_wheel_Wh_km",
                "negative_recoverable_Wh_km",
                "aux_Wh_km",
            ]
        )
        w.writerows(rows)


if __name__ == "__main__":
    import argparse

    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument(
        "--trace", type=Path, help="Local CLTC-P trace for exact integration"
    )
    p.add_argument(
        "--regenerate", action="store_true", help="Rebuild cycle integrals with --trace"
    )
    opts = p.parse_args()
    trace = load_trace(opts.trace, "CLTC-P") if opts.trace else None
    if opts.regenerate:
        if trace is None:
            p.error("--regenerate requires --trace")
        regenerate(trace)
    cl, hw = ranges(trace=trace)
    print(
        f"CLTC-P {cl:.2f} km ({100*(cl/821-1):+.2f}% vs 821 km), steady 120 km/h {hw:.2f} km"
    )
