"""Optional full calibration and sensitivity tests using three local speed profiles."""

import itertools
import numpy as np
from scipy.optimize import least_squares
from .model import M0, M1, MROT, H120, ET, UTIL, features, local_cycles, energy, ROOT
from .model import rates as simulate_rates

CL, UD, HW = local_cycles()
CASES = [("UDDS", UD, M0), ("HWFET", HW, M0), ("CLTC-P", CL, M1), ("120", H120, M1)]
# 2026 LR RWD certification TTSL10090507, order 1,2,3,5,6,7. The two CSC segments
# do not have a confirmed actual speed trace. Phase 1 is reserved for a start-of-test check.
PHASES = [1, 2, 3, 5, 6, 7]
TYPE = np.array([0, 1, 0, 0, 1, 0])
# Derived DC intensity for each phase. The report's original tables are excluded.
Y = np.array(
    [
        105.36474742550968,
        105.75178203493506,
        91.12003870118485,
        87.9936149456993,
        103.13817568404609,
        88.16348624727894,
    ]
)
TRAIN = np.arange(1, 6)
X = np.array([features(t, m) for name, t, m in CASES])


def fit(y=Y, sel=TRAIN, robust=True, prior=(0.94, 0.82), strength=1.0):
    """Estimate effective inverse propulsion efficiency and net regen fraction.
    Pseudo-Huber scale 2 Wh/km, quadratic prior. All fit inputs are US DC segments."""
    old = np.array([1 / prior[0], prior[1]])

    def fun(b):
        z = (X[TYPE[sel]] @ np.r_[b, 1] - y[sel]) / 2
        if not robust:
            return z
        return np.r_[
            z * np.sqrt(2 / (np.hypot(z, 1) + 1)),
            np.sqrt(strength) * (b - old) / [0.02 / 0.94**2, 0.04],
        ]

    res = least_squares(
        fun,
        np.clip(old, [1 / 0.98, 0.60], [1 / 0.88, 0.93]),
        bounds=([1 / 0.98, 0.60], [1 / 0.88, 0.93]),
        ftol=1e-12,
        gtol=1e-12,
        xtol=1e-12,
    )
    assert res.success
    return np.array([1 / res.x[0], res.x[1]])


theta = fit()


def rates(m=M1, eta=theta[0], reg=theta[1], **kw):
    return simulate_rates(m, eta, reg, trace=CL, **kw)


def ranges(e=ET, m=M1, use=UTIL, **kw):
    return e * use * 1000 / rates(m, **kw)


def predicted(par):
    return X @ np.array([1 / par[0], par[1], 1])


def fitrange(par):
    return ET * UTIL * 1000 / predicted(par)[2:]


def old(t, m):
    v = 0.5 * (t[:-1] + t[1:])
    s = v * 3.6
    w = (
        m * 9.81 * (0.00559 + 5e-7 * s + 2e-7 * s**2)
        + 0.5 * 1.225 * 0.22 * 2.65 * v * v
        + m * np.diff(t)
    ) * v
    return (
        (sum(np.maximum(w, 0)) / 0.94 + sum(np.minimum(w, 0)) * 0.82 + len(v) * 250)
        / 3.6
        / v.sum()
    )


def returnfit(y=Y, sel=TRAIN, **kw):
    return fitrange(fit(y, sel, **kw))


def stress():
    """Each observation is independently shocked in both directions. Refit after each change."""
    ans = {}
    for r in [True, False]:
        ref = returnfit(robust=r)
        aa = {"base": ref.tolist()}
        for delta in [0.01, 0.02, 0.05, 0.10, 0.20]:
            z = []
            for i in TRAIN:
                for h in [-delta, delta]:
                    y = Y.copy()
                    y[i] *= 1 + h
                    z.append(returnfit(y, robust=r))
            aa[str(delta)] = (100 * abs(z / ref - 1)).max(axis=0).tolist()
        ans["robust" if r else "ls"] = aa
    return ans


def validate():
    out = []
    for i, n in enumerate(PHASES):
        t = TYPE[i]
        q = fit(sel=TRAIN[TRAIN != i])
        out.append(
            dict(
                stage=n,
                cycle=CASES[t][0],
                measure=Y[i],
                estimate=predicted(q)[t],
                err=(predicted(q)[t] / Y[i] - 1) * 100,
                forecast=fitrange(q).tolist(),
                old=old(CASES[t][1], M0),
            )
        )
    return out


PARAM = dict(
    e=ET,
    m=M1,
    roll=1,
    air=1,
    aux=200.0,
    eta=theta[0],
    reg=theta[1],
    rot=MROT,
    cap=60.0,
    fade=2.0,
)


def change(factors):
    k = {n: val * x for (n, val), x in zip(PARAM.items(), factors)}
    k["eta"] = min(k["eta"], 1.0)
    return ranges(**k)


def stable():
    base = ranges()
    ans = []
    for p in [0.01, 0.02, 0.05]:
        one = []
        bc = np.ones(len(PARAM))
        for i, n in enumerate(PARAM):
            f = bc.copy()
            f[i] = 1 + p
            one.append(
                dict(
                    name=n,
                    down=(100 * (change(2 - f) / base - 1)).tolist(),
                    up=(100 * (change(f) / base - 1)).tolist(),
                )
            )
        corners = np.array(
            [
                change(1 + p * np.array(row))
                for row in itertools.product((-1, 1), repeat=len(PARAM))
            ]
        )
        ans.append(
            dict(
                p=p,
                single=one,
                maximum=np.max(
                    np.abs([v[k] for v in one for k in ["down", "up"]]), axis=0
                ).tolist(),
                low=corners.min(axis=0).tolist(),
                high=corners.max(axis=0).tolist(),
            )
        )
    return ans


if __name__ == "__main__":
    print("Efficiencies", theta)
    print("Range, km", ranges())
    for r in validate():
        print("Phase", r["stage"], "relative error (%)", r["err"])
    print("Contamination tests", stress())
    for row in stable():
        print(
            "Perturbation",
            row["p"],
            "largest change (%)",
            row["maximum"],
            "joint km",
            row["low"],
            row["high"],
        )
