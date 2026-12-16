"""One case: the FIRAS monopole at 43 frequencies, rebuilt as Planck(2.728 K) + published residual."""
import csv
import sys
from pathlib import Path

import numpy as np
import yaml

sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
from harness.constants import CONSTANTS  # noqa: E402

H, K_B, C = (CONSTANTS[name][0] for name in ("h", "k_B", "c"))
KJY = 1e-23                      # W m^-2 Hz^-1
GALAXY_FREEDOM = 10.0            # the Galactic amplitude was free in the source's fit: ten times the printed spectrum


def planck_kjy_sr(frequency_per_cm, temperature):
    nu = 100.0 * C * np.asarray(frequency_per_cm, dtype=float)
    x = H * nu / (K_B * temperature)
    return 2.0 * H * nu ** 3 / C ** 2 / np.expm1(x) / KJY


def planck_temperature_derivative(frequency_per_cm, temperature):
    nu = 100.0 * C * np.asarray(frequency_per_cm, dtype=float)
    x = H * nu / (K_B * temperature)
    return planck_kjy_sr(frequency_per_cm, temperature) * x * np.exp(x) / np.expm1(x) / temperature


def build(ctx):
    facts = yaml.safe_load(ctx.data("firas-monopole/fixsen1996.yaml").read_text())
    lines = [line for line in ctx.data("firas-monopole/fixsen1996_table4.csv").read_text().splitlines()
             if not line.startswith("#")]
    rows = list(csv.DictReader(lines))
    column = lambda name: np.array([float(row[name]) for row in rows])  # noqa: E731
    frequency, residual, sigma, galaxy = (column(name) for name in
                                          ("frequency_per_cm", "residual_kjy_sr", "uncertainty_kjy_sr", "galaxy_at_pole_kjy_sr"))
    temperature = facts["temperature_K"]
    temperature_mode = facts["temperature_sigma_earlier_K"] * planck_temperature_derivative(frequency, temperature)
    galaxy_mode = GALAXY_FREEDOM * galaxy
    cov = np.diag(sigma ** 2) + np.outer(temperature_mode, temperature_mode) + np.outer(galaxy_mode, galaxy_mode)
    case = {
        "id": "firas-monopole",
        "inputs": {"frequency_per_cm": frequency.tolist(), "temperature_K": temperature},
        "targets": {"brightness_kjy_sr": (planck_kjy_sr(frequency, temperature) + residual).tolist()},
        "cov": {"brightness_kjy_sr": cov},
        "meta": {"points": len(rows), "chi2_of_residuals": float(np.sum((residual / sigma) ** 2)),
                 "y_table2": facts["y"], "mu_table2": facts["mu"]},
    }
    # Unscored: frequencies outside the band FIRAS published.
    probes = [{"inputs": {"frequency_per_cm": [1.0, 30.0, 60.0], "temperature_K": temperature}, "n": {"brightness_kjy_sr": 3}}]
    return {"cases": [case], "probe_inputs": probes}
