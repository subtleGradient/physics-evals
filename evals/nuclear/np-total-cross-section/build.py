"""One case per energy: the PWA93 neutron-proton total cross section with an indicative error."""
import math

import numpy as np

ENERGIES_MEV = (1, 2, 3, 4, 5, 6, 8, 10, 12, 15, 20, 25, 30, 40, 50, 60, 80, 100, 120, 150, 200, 250, 300, 350)
REFERENCE = "pwa93"
SAME_QUALITY = ("nijm1", "nijm2", "reid93")      # potentials fitted to the same database as PWA93
FLOOR_FRACTION = 0.005                            # see theory_laden: an invented floor


def table(ctx, model):
    rows = np.loadtxt(ctx.data(f"buqeye-nn/{model}_SGT.csv"), delimiter=",", skiprows=1)
    return {int(round(energy)): float(value) for energy, value in rows}


def build(ctx):
    reference = table(ctx, REFERENCE)
    others = [table(ctx, model) for model in SAME_QUALITY]
    cases = []
    for energy in ENERGIES_MEV:
        value = reference[energy]
        spread = max(abs(other[energy] - value) for other in others)
        cases.append({
            "id": f"T{energy:03d}",
            "inputs": {"t_lab_mev": float(energy)},
            "targets": {"sigma_tot_mb": value},
            "sigma": {"sigma_tot_mb": math.sqrt((FLOOR_FRACTION * value) ** 2 + spread ** 2)},
            "meta": {"model_spread_mb": spread},
        })
    return {"cases": cases}
