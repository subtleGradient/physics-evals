"""Six cases (argon, krypton, xenon; liquid and solid): the dispersion of the condensed phase from that of the gas.

No density is used.  For each temperature the index at one reference wavelength (0.5461 micrometres, the
green mercury line, present in every table) is an input; the targets are the printed indices at the other
wavelengths of the same row.  The gas table is an input.

Error model, fixed before any theory was run: each printed index is good to one unit of its last digit
(0.0001).  A target and the reference of its row both carry that error, so the covariance of the targets of
one row is sigma^2 (identity + all-ones): the reference error is common to the row.

Left out by the rule stated in the liquid eval's README: liquid argon at 90 K, 0.3612 micrometres.
"""
import glob
import os

import numpy as np

REFERENCE_UM = 0.5461
SUBSTANCES = {"argon": ("Ar", "Ar/nk/Larsen.yml"), "krypton": ("Kr", "Kr/nk/Koch.yml"), "xenon": ("Xe", "Xe/nk/Koch.yml")}

# A made-up gas for the unscored question: eight wavelengths, n - 1 = 0.05 / (100 - 1/wavelength^2).
PROBE_WAVELENGTHS = [0.25, 0.30, 0.35, 0.40, 0.45, 0.50, 0.55, 0.60]
PROBE_REFRACTIVITY = [0.05 / (100.0 - 1.0 / w ** 2) for w in PROBE_WAVELENGTHS]


def build(ctx):
    optics = ctx.pack_module("_optics")
    liquids = ctx.pack_module("_optics_rows")
    cases = []
    for name, (folder, gas_file) in SUBSTANCES.items():
        gas_w, gas_n = optics.table(ctx, gas_file)
        directory = ctx.data(f"{optics.ROOT}/{folder}/nk")
        for phase in ("liquid", "solid"):
            files = sorted(glob.glob(os.path.join(directory, f"Sinnock-{phase}-*K.yml")),
                           key=lambda p: float(os.path.basename(p).split("-")[2][:-5]))
            rows_t, rows_ref, rows_w, rows_n, blocks = [], [], [], [], []
            sigma = None
            for path in files:
                temperature = float(os.path.basename(path).split("-")[2][:-5])
                wavelength, index = optics.table(ctx, f"{folder}/nk/{os.path.basename(path)}")
                sigma = optics.last_digit(index)
                keep = liquids.monotonic(wavelength, index)
                reference = float(index[np.argmin(np.abs(wavelength - REFERENCE_UM))])
                for w, n, kept in zip(wavelength, index, keep):
                    if kept and abs(w - REFERENCE_UM) > 1.0e-6:
                        rows_t.append(temperature)
                        rows_ref.append(reference)
                        rows_w.append(float(w))
                        rows_n.append(float(n))
            same_row = np.equal.outer(rows_t, rows_t).astype(float)
            cov = sigma ** 2 * (np.eye(len(rows_n)) + same_row)
            cases.append({
                "id": f"{name}-{phase}",
                "inputs": {"substance": name, "phase": phase,
                           "gas_wavelength_um": gas_w.tolist(), "gas_refractivity": (gas_n - 1.0).tolist(),
                           "reference_wavelength_um": REFERENCE_UM,
                           "temperature_k": rows_t, "reference_index": rows_ref, "wavelength_um": rows_w},
                "targets": {"refractive_index": rows_n},
                "cov": {"refractive_index": cov.tolist()},
                "meta": {"index_sigma": sigma, "temperatures": sorted(set(rows_t)), "points": len(rows_n), "gas_table": gas_file},
            })
    probes = [{"inputs": {"substance": "a gas that was not measured", "phase": "liquid",
                          "gas_wavelength_um": PROBE_WAVELENGTHS, "gas_refractivity": PROBE_REFRACTIVITY,
                          "reference_wavelength_um": 0.5461, "temperature_k": [100.0, 100.0],
                          "reference_index": [1.30, 1.30], "wavelength_um": [0.35, 0.65]},
               "n": {"refractive_index": 2}}]
    return {"cases": cases, "probe_inputs": probes}
