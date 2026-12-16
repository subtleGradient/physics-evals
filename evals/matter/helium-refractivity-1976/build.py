"""One case: the refractivity n-1 of helium gas at 25 ultraviolet wavelengths (Smith, Huber and Parkinson 1976).

Targets: the 25 tabulated values, as printed in the database file.
Point error: the larger of one unit of the last printed digit and the scatter of the table about a smooth
curve through itself (evals/matter/_optics.py).
Common error (one fractional error shared by all 25 points): the larger of
  (a) the krypton comparison: the same apparatus against Koch (1949) where the two tables overlap, and
  (b) the root-mean-square fractional difference between this table and the one-term formula of
      Mansfield and Peck (1969), which was fitted at 0.48 to 2.06 micrometres and is extrapolated here.
All of it is fixed by these rules before any theory is run.
"""
import math

import numpy as np


def build(ctx):
    optics = ctx.pack_module("_optics")
    wavelength, index = optics.table(ctx, "He/nk/Smith.yml")
    density = optics.densities(ctx)[("Helium", "gas", 273.15)]
    sigma = optics.point_error(wavelength, index)
    krypton_ratio, _, _ = optics.krypton_interlab(ctx)
    mansfield = optics.formula6(ctx, "He/nk/Mansfield.yml")
    ratio = (index - 1.0) / mansfield(wavelength)
    versus_formula = math.sqrt(float(np.mean((ratio - 1.0) ** 2)))
    common = max(abs(1.0 - krypton_ratio), versus_formula)
    case = {
        "id": "helium-273K-1atm",
        "inputs": {"gas": "helium", "nuclear_charge": 2, "electrons_per_atom": 2,
                   "number_density_m3": density, "wavelength_um": wavelength.tolist()},
        "targets": {"refractivity": (index - 1.0).tolist()},
        "sigma": {"refractivity": sigma},
        "corr_frac": {"refractivity": common},
        "meta": {"temperature_k": 273.15, "pressure_pa": 101325.0,
                 "point_sigma": sigma, "last_digit": optics.last_digit(index), "scatter": optics.scatter(wavelength, index),
                 "common_fraction": common, "krypton_smith_over_koch": krypton_ratio,
                 "rms_fraction_vs_mansfield_peck_extrapolated": versus_formula,
                 "smith_over_mansfield_peck": [round(float(r), 5) for r in ratio]},
    }
    # Asked and not scored: the same gas at another density and at visible and infrared wavelengths.
    probes = [{"inputs": {"gas": "helium", "nuclear_charge": 2, "electrons_per_atom": 2,
                          "number_density_m3": 1.0e25, "wavelength_um": [0.2, 0.5, 1.0, 2.0]},
               "n": {"refractivity": 4}}]
    return {"cases": [case], "probe_inputs": probes}
