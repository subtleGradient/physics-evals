"""Three cases (argon, krypton, xenon): the refractive index of the liquid from the refractivity of the gas.

Inputs per case: the gas table (wavelength, n-1) and the number density of the gas it was measured in; and,
for every (temperature, wavelength) pair of Sinnock and Smith (1969), the number density of the liquid.
Targets: the printed indices of the liquid.

Error model, fixed before any theory was run (evals/matter/_optics.py states the rules):
  each printed index: one unit of its last digit (0.0001), independent;
  common to a case:   a fractional error on n-1 of sqrt(f_gas^2 + f_density^2), fully correlated, where
                      f_gas is the krypton lab-to-lab difference of gas refractivities (Smith 1976 against
                      Koch 1949, computed here from the two tables) and f_density = 0.001 is our allowance
                      for the equations of state that supply the densities (no file here prints it).

One printed value is left out by the rule in evals/matter/_optics_rows.py: liquid argon at 90 K, 0.3612 micrometres.
"""
import numpy as np

SUBSTANCES = {
    # name: (fluid name in the density file, folder, gas table, liquid temperatures as in the file names)
    "argon": ("Argon", "Ar", "Ar/nk/Larsen.yml", ["83.81", "86", "88", "90"]),
    "krypton": ("Krypton", "Kr", "Kr/nk/Koch.yml", ["115.95", "118", "122", "126"]),
    "xenon": ("Xenon", "Xe", "Xe/nk/Koch.yml", ["161.35", "166", "170", "174", "178"]),
}
INDEX_SIGMA_UNITS = 1.0          # units of the last printed digit
DENSITY_FRACTION = 1.0e-3        # ours: allowance for the equation of state

# A made-up gas for the unscored question: eight wavelengths, n - 1 = 0.05 / (100 - 1/wavelength^2).
PROBE_WAVELENGTHS = [0.25, 0.30, 0.35, 0.40, 0.45, 0.50, 0.55, 0.60]
PROBE_REFRACTIVITY = [0.05 / (100.0 - 1.0 / w ** 2) for w in PROBE_WAVELENGTHS]


def build(ctx):
    optics = ctx.pack_module("_optics")
    rows = ctx.pack_module("_optics_rows")
    density = optics.densities(ctx)
    gas_fraction = abs(1.0 - optics.krypton_interlab(ctx)[0])
    common = float(np.hypot(gas_fraction, DENSITY_FRACTION))
    cases = []
    for name, (fluid, folder, gas_file, temperatures) in SUBSTANCES.items():
        gas_w, gas_n = optics.table(ctx, gas_file)
        rows_t, rows_density, rows_w, rows_n, dropped = [], [], [], [], []
        sigma = None
        for label in temperatures:
            wavelength, index = optics.table(ctx, f"{folder}/nk/Sinnock-liquid-{label}K.yml")
            sigma = INDEX_SIGMA_UNITS * optics.last_digit(index)
            keep = rows.monotonic(wavelength, index)
            dropped += [[float(label), float(w)] for w in wavelength[~keep]]
            for w, n in zip(wavelength[keep], index[keep]):
                rows_t.append(float(label))
                rows_density.append(density[(fluid, "liquid", float(label))])
                rows_w.append(float(w))
                rows_n.append(float(n))
        target = np.array(rows_n)
        shared = common * (target - 1.0)
        cov = sigma ** 2 * np.eye(len(target)) + np.outer(shared, shared)
        cases.append({
            "id": name,
            "inputs": {"substance": name,
                       "gas_number_density_m3": density[(fluid, "gas", 273.15)],
                       "gas_wavelength_um": gas_w.tolist(), "gas_refractivity": (gas_n - 1.0).tolist(),
                       "liquid_temperature_k": rows_t, "liquid_number_density_m3": rows_density,
                       "wavelength_um": rows_w},
            "targets": {"refractive_index": rows_n},
            "cov": {"refractive_index": cov.tolist()},
            "meta": {"index_sigma": sigma, "common_fraction_on_n_minus_1": common, "gas_lab_fraction": gas_fraction,
                     "density_fraction": DENSITY_FRACTION, "left_out": dropped, "gas_table": gas_file,
                     "points": len(rows_n)},
        })
    # Asked and not scored: a made-up substance at two densities.
    probes = [{"inputs": {"substance": "a gas that was not measured", "gas_number_density_m3": 2.7e25,
                          "gas_wavelength_um": PROBE_WAVELENGTHS, "gas_refractivity": PROBE_REFRACTIVITY,
                          "liquid_temperature_k": [100.0, 100.0], "liquid_number_density_m3": [1.0e28, 2.0e28],
                          "wavelength_um": [0.45, 0.45]},
               "n": {"refractive_index": 2}}]
    return {"cases": cases, "probe_inputs": probes}
