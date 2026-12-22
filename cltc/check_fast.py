"""Optional independent mechanical cross-check using FASTSim 3.1.0."""

import json, hashlib
from pathlib import Path
import numpy as np
from .model import ROAD, M0, wheel, LOCAL
from .validation import CASES
import fastsim as fs

HERE = Path(__file__).resolve().parent
address = "https://raw.githubusercontent.com/NatLabRockies/fastsim-vehicles/4155663a92197e6decfe1d15d486fe6fb3d24ea6/v1/fastsim-3/bev/tesla/model-y-rwd/2022/base/r1.yaml"


def check():
    cfg = LOCAL / "base2200.yaml"
    if not cfg.is_file():
        raise FileNotFoundError(
            f"Supply {cfg} from {address} to enable this optional test."
        )
    assert (
        hashlib.sha256(cfg.read_bytes()).hexdigest()
        == "b65eced4fc367eb275e9ca3f5c26ccec6979c78013d18bfa20d926e52d2749ef"
    )
    # A separate 10 m/s stock probe reads the two physical constants actually used
    # by FASTSim wheel power calculations, without tuning against any range.
    probe = fs.SimDrive(
        fs.Vehicle.from_file(str(cfg)),
        fs.Cycle.from_json(
            json.dumps(
                {
                    "time_seconds": list(range(12)),
                    "speed_meters_per_second": list(range(11)) + [10],
                }
            )
        ),
    )
    probe.run()
    sample = json.loads(probe.to_json())["veh"]
    bch = sample["chassis"]
    st = sample["state"]
    rho = (
        2
        * st["pwr_drag_watts"]
        / 10**3
        / bch["drag_coef"]
        / bch["frontal_area_square_meters"]
    )
    g = st["pwr_rr_watts"] / 10 / st["mass_kilograms"] / bch["wheel_rr_coef"]
    print("FASTSim constants", rho, g)
    runs = []
    for name, t, m in CASES:
        if name == "120":
            t = np.r_[np.linspace(0, 120 / 3.6, 61), np.full(120, 120 / 3.6)]
        n = len(t) - 1 if name != "120" else 120
        cyc = fs.Cycle.from_json(
            json.dumps(
                {
                    "time_seconds": list(range(len(t))),
                    "speed_meters_per_second": t.tolist(),
                }
            )
        )
        d = json.loads(fs.Vehicle.from_file(str(cfg)).to_json())
        v = (t[1:] + t[:-1]) / 2
        a, b, c = ROAD
        # FASTSim 3.1 native load has constant and quadratic terms only.
        # Remove the linear term from our wheel power only for this check.
        d["chassis"].update(
            wheel_rr_coef=a / M0 / g,
            drag_coef=2 * c / rho / 2.65,
            frontal_area_square_meters=2.65,
            glider_mass_kilograms=None,
            cargo_mass_kilograms=None,
        )
        d["mass_kilograms"] = m
        d["pt_type"]["BEV"]["res"]["energy_capacity_joules"] = 78400 * 3600
        d["pt_type"]["BEV"]["res"]["state"]["soc"] = 0.65
        veh = fs.Vehicle.from_json(json.dumps(d))
        sim = fs.SimDrive(veh, cyc)
        sim.run()
        ev = json.loads(sim.to_json())["veh"]
        assert ev["state"]["cyc_met_overall"]
        hist = ev["history"]
        assert abs(ev["state"]["mass_kilograms"] - m) < 0.01
        pfast = np.array(hist["pwr_tractive_watts"])[-n:]
        corr = b * (m / M0) * v[-n:] ** 2
        pmodel = wheel(t, m)[0][-n:] - corr

        def vals(w):
            return np.array([np.maximum(0, w).sum(), -np.minimum(0, w).sum()]) / 3600

        tons = vals(pfast)
        ours = vals(pmodel)
        err = 100 * sum(abs(tons - ours)) / sum(abs(ours))
        print(
            name,
            "Wh+/−",
            tons,
            ours,
            "weighted error",
            err,
            "max W",
            max(abs(pfast - pmodel)),
        )
        runs.append(dict(name=name, fast=tons.tolist(), ours=ours.tolist(), err=err))
    (HERE / "results" / "fastsim_check.json").write_text(json.dumps(runs, indent=2))


if __name__ == "__main__":
    check()
