"""One case: do the Earth and the Moon fall toward the Sun at the same rate, given their different gravitational self-energies?"""

HANDLE = 1.0          # weight / inertia of gravitational self-energy in the real world, as far as measured


def build(ctx):
    shared = ctx.pack_module()
    llr = shared.load(ctx, "llr")["williams2004"]
    difference = llr["self_energy_difference"]                 # (U/Mc^2)_earth - (U/Mc^2)_moon
    target, sigma = llr["strong_equivalence_principle"]
    total, total_sigma = llr["equivalence_principle"]
    lab, lab_sigma = shared.own(ctx, "sep_gdot_frames")["williams2004"]["laboratory_composition_test"]
    return {"cases": [{
        "id": "earth-moon-sun",
        "inputs": {"self_energy_fraction_difference": difference, "self_energy_weight_ratio": HANDLE},
        "targets": {"acceleration_difference": target},
        "sigma": {"acceleration_difference": sigma},
        "meta": {"llr_total": [total, total_sigma], "laboratory_composition": [lab, lab_sigma],
                 "our_recombination": [total - lab, (total_sigma ** 2 + lab_sigma ** 2) ** 0.5],
                 "eta_equivalent": [target / difference, sigma / abs(difference)],
                 # d(output)/d ln(handle) at handle = 1: if self-energy weighed r times its inertia the two
                 # bodies would differ by (r - 1) times the difference of their self-energy fractions.
                 "null_response": abs(difference)},
    }]}
