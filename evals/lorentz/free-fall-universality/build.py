"""Three cases: a torsion balance on the ground (towards the Earth and towards the centre of the
Galaxy) and a drag-free satellite."""
import math

HANDLE = 1.0          # weight / inertia of nuclear binding energy in the real world, as far as measured


def build(ctx):
    shared = ctx.pack_module()
    experiments = shared.load(ctx, "free_fall")["experiments"]
    elements = shared.element_means(ctx)
    cases = []
    for name, experiment in experiments.items():
        z_a, n_a, mass_a = shared.alloy(experiment["body_a"]["composition"], elements)
        z_b, n_b, mass_b = shared.alloy(experiment["body_b"]["composition"], elements)
        if "eotvos_dark_matter" in experiment:
            # Published for the dark-matter part of the galactic acceleration; asked here for all of it.
            share = experiment["dark_matter_share_of_acceleration"]
            eotvos, sigma = experiment["eotvos_dark_matter"] * share, experiment["sigma_dark_matter"] * share
        else:
            eotvos = experiment["eotvos"]
            sigma = experiment["sigma"] if "sigma" in experiment else math.hypot(experiment["sigma_stat"], experiment["sigma_syst"])
        cases.append({
            "id": name,
            "inputs": {"z_a": round(z_a, 6), "n_a": round(n_a, 6), "mass_a_u": round(mass_a, 8),
                       "z_b": round(z_b, 6), "n_b": round(n_b, 6), "mass_b_u": round(mass_b, 8),
                       "source": experiment["attractor"], "binding_energy_weight_ratio": HANDLE},
            "targets": {"eotvos_parameter": eotvos},
            "sigma": {"eotvos_parameter": sigma},
            "meta": {"body_a": experiment["body_a"]["name"], "body_b": experiment["body_b"]["name"],
                     "baryons_per_u_a": (z_a + n_a) / mass_a, "baryons_per_u_b": (z_b + n_b) / mass_b},
        })
    return {"cases": cases}
