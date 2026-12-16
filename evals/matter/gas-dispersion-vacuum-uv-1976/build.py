"""Two cases (krypton, hydrogen): the refractivity of a gas in the vacuum ultraviolet from its refractivity
at longer wavelengths.

Known (inputs): an older laboratory's table at 0.23 micrometres and longer (Koch 1949 for krypton, Koch
1913 for hydrogen), put on the scale of the target table by the mean ratio of the two tables where they
overlap (data against data; for hydrogen the older file does not state the pressure, so the link is needed).
Targets: the values of Smith, Huber and Parkinson (1976) at wavelengths shorter than the older table reaches.

Error model, fixed before any theory was run (rules in evals/matter/_optics.py):
  point error   the larger of one unit of the last printed digit of the target table and its scatter about
                a smooth curve through itself;
  common error  the standard deviation of the point-by-point ratio of the two tables in the overlap, as a
                fully correlated fractional error (the link between the two scales is no better than that).
"""
import numpy as np

GASES = {"krypton": ("Kr/nk/Smith.yml", "Kr/nk/Koch.yml"), "hydrogen": ("H2/nk/Smith.yml", "H2/nk/Koch.yml")}


def build(ctx):
    optics = ctx.pack_module("_optics")
    cases = []
    for gas, (target_file, known_file) in GASES.items():
        target_w, target_n = optics.table(ctx, target_file)
        known_w, known_n = optics.table(ctx, known_file)
        overlap = target_w >= known_w.min()
        ratio = (target_n[overlap] - 1.0) / optics.interpolate(known_w, known_n, target_w[overlap])
        scale, spread = float(ratio.mean()), float(ratio.std(ddof=1))
        below = ~overlap
        order = np.argsort(known_w)
        cases.append({
            "id": gas,
            "inputs": {"gas": gas,
                       "known_wavelength_um": known_w[order].tolist(),
                       "known_refractivity": ((known_n[order] - 1.0) * scale).tolist(),
                       "wavelength_um": target_w[below].tolist()},
            "targets": {"refractivity": (target_n[below] - 1.0).tolist()},
            "sigma": {"refractivity": optics.point_error(target_w, target_n)},
            "corr_frac": {"refractivity": spread},
            "meta": {"scale_target_over_known": scale, "overlap_points": int(overlap.sum()), "overlap_ratio_sd": spread,
                     "point_sigma": optics.point_error(target_w, target_n), "last_digit": optics.last_digit(target_n),
                     "scatter": optics.scatter(target_w, target_n), "targets": int(below.sum()),
                     "shortest_um": float(target_w[below].min()), "known_shortest_um": float(known_w.min())},
        })
    probes = [{"inputs": {"gas": "a gas that was not measured",
                          "known_wavelength_um": [0.25, 0.3, 0.4, 0.5, 0.6],
                          "known_refractivity": [3.30e-4, 3.20e-4, 3.10e-4, 3.06e-4, 3.04e-4],
                          "wavelength_um": [0.18, 0.2]},
               "n": {"refractivity": 2}}]
    return {"cases": cases, "probe_inputs": probes}
