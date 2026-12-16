"""One case: today's dark-energy density from the Planck 2018 base Lambda-CDM fit, given the expansion rate.

target = Omega_Lambda * 3 H0^2 / (8 pi G).  The relative errors of Omega_Lambda and of H0^2 are added linearly
(they are correlated in the fit; see eval.yaml).  Off-grid questions at other expansion rates are asked and not
scored.
"""
import math
import sys
from pathlib import Path

import yaml

sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
from harness.constants import CONSTANTS  # noqa: E402

G = CONSTANTS["G"][0]
METRES_PER_MEGAPARSEC = 1e6 * CONSTANTS["pc"][0]
OFF_GRID_HUBBLE = (50.0, 73.0, 100.0)


def critical_density_kg_m3(hubble_km_s_mpc):
    rate_per_second = hubble_km_s_mpc * 1e3 / METRES_PER_MEGAPARSEC
    return 3 * rate_per_second ** 2 / (8 * math.pi * G)


def build(ctx):
    typed = yaml.safe_load(ctx.data("qg-programmes/dark_energy_density.yaml").read_text(encoding="utf-8"))["planck2018"]["numbers"]
    hubble, hubble_error = typed["hubble_constant_km_s_mpc"]["value"], typed["hubble_constant_error"]["value"]
    fraction, fraction_error = typed["omega_lambda"]["value"], typed["omega_lambda_error"]["value"]
    density = fraction * critical_density_kg_m3(hubble)
    relative = fraction_error / fraction + 2 * hubble_error / hubble
    return {"cases": [{
        "id": "today",
        "inputs": {"hubble_constant_km_s_mpc": hubble},
        "targets": {"dark_energy_density_kg_m3": density},
        "sigma": {"dark_energy_density_kg_m3": relative * density},
        "meta": {"omega_lambda": fraction, "critical_density_kg_m3": critical_density_kg_m3(hubble), "relative_error": relative},
    }], "probe_inputs": [{"inputs": {"hubble_constant_km_s_mpc": value}, "n": {"dark_energy_density_kg_m3": 1}} for value in OFF_GRID_HUBBLE]}
