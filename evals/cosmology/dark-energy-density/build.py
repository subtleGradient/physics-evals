"""One case: the vacuum density today in Planck units, from Planck 2018's Omega_Lambda and H0."""
import math
import sys
from pathlib import Path

import yaml

sys.path.insert(0, str(Path(__file__).resolve().parents[3]))

from harness.constants import CONSTANTS  # noqa: E402


def build(ctx):
    planck = yaml.safe_load(ctx.data("planck-2018-dark-energy/omega_lambda.yaml").read_text())
    omega, h0 = planck["Omega_Lambda"], planck["H0_km_s_mpc"]
    c, gravitation, hbar, parsec = (CONSTANTS[name][0] for name in ("c", "G", "hbar", "pc"))
    hubble_per_s = h0["value"] * 1e3 / (1e6 * parsec)
    critical_kg_m3 = 3 * hubble_per_s ** 2 / (8 * math.pi * gravitation)
    planck_kg_m3 = c ** 5 / (hbar * gravitation ** 2)
    target = omega["value"] * critical_kg_m3 / planck_kg_m3
    # Omega_Lambda and H0 are positively correlated in the fit and the table gives no correlation:
    # relative errors added linearly (eval.yaml, theory_laden).
    relative = omega["sigma"] / omega["value"] + 2 * h0["sigma"] / h0["value"]
    return {"cases": [{
        "id": "today",
        "inputs": {"hubble_constant_km_s_mpc": h0["value"]},
        "targets": {"vacuum_density_planck_units": target},
        "sigma": {"vacuum_density_planck_units": relative * target},
        "meta": {"where": omega["where"], "Omega_Lambda": omega["value"], "critical_density_kg_m3": critical_kg_m3,
                 "planck_density_kg_m3": planck_kg_m3, "relative_error": relative},
    }]}
