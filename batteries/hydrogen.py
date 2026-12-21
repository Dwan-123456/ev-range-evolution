"""Optional fuel-cell scenario. No claim of a physical fit inside the Model Y."""

import numpy as np
from cltc.model import M1, wheel, rates, DEFAULT_ETA, DEFAULT_REGEN, load_trace, LOCAL


def h2(CL, kg=6.69, fc=0.55, vol=0.86, spec=1.71, buffer_eta=0.97):
    """Illustrative constant net generator, steady-state periodic battery. No initial battery credit.
    80 kW FCS from DOE status. 2.64 kWh buffer; volume and weight assumed. Full tank mass held constant.
    """
    chemical = kg * 33.3
    mass = M1 - 448 + chemical / spec + 80 / 0.86 + 35
    liters = chemical / vol
    p, v = wheel(CL, mass)
    pdc = (
        np.maximum(0, p) / DEFAULT_ETA
        - np.minimum(60000, np.maximum(0, -p)) * DEFAULT_REGEN * np.minimum(v / 2, 1)
        + 200
    ) / 1000

    def storage(P):
        x = P - pdc
        return np.r_[
            0, np.cumsum(np.where(x >= 0, x * buffer_eta, x / buffer_eta)) / 3600
        ]

    lo, hi = 0.0, 80.0
    for i in range(50):
        mid = (lo + hi) / 2
        if storage(mid)[-1] > 0:
            hi = mid
        else:
            lo = mid
    soc = storage(mid)
    assert (
        abs(soc[-1]) < 1e-8 and np.ptp(soc) < 0.8 * 2.64 and abs(mid - pdc).max() <= 80
    )
    use_c = mid * len(pdc) / 3600 / (v.sum() / 1000)
    use_h = rates(mass)[1] / 1000
    assert use_h * 120 < 80
    return dict(
        kg=kg,
        tank=liters,
        system=liters + 80 / 0.64 + 25,
        mass=mass,
        eta=fc,
        DC=chemical * fc,
        CL=chemical * fc / use_c,
        HW=chemical * fc / use_h,
        swing=np.ptp(soc),
        peak=abs(mid - pdc).max(),
        avg=mid,
        end=soc[-1],
    )


if __name__ == "__main__":
    print(h2(load_trace(LOCAL / "cltc.csv", "CLTC-P")))
