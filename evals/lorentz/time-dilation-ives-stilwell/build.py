"""One case: the four laser and transition frequencies of the ESR lithium experiment."""
import math


def build(ctx):
    shared = ctx.pack_module()
    data = shared.load(ctx, "botermann2014")
    f = data["frequencies_mhz"]
    nu_1, nu_2, nu_a, nu_p = (f[key]["value"] for key in ("nu_1", "nu_2", "nu_a", "nu_p"))
    # Error of the comparison: the measured antiparallel frequency, plus the errors of the three
    # inputs propagated with the logarithmic derivatives of nu_a = nu_1 nu_2 / nu_p (1, 1, -1).
    relative_inputs = math.sqrt(sum((f[key]["sigma"] / f[key]["value"]) ** 2 for key in ("nu_1", "nu_2", "nu_p")))
    sigma = math.hypot(f["nu_a"]["sigma"], nu_a * relative_inputs)
    epsilon = math.sqrt(nu_a * nu_p / (nu_1 * nu_2)) - 1.0
    return {"cases": [{
        "id": "botermann2014-li7",
        "inputs": {"rest_frequency_parallel_mhz": nu_1, "rest_frequency_antiparallel_mhz": nu_2,
                   "parallel_laser_frequency_mhz": nu_p},
        "targets": {"antiparallel_laser_frequency_mhz": nu_a},
        "sigma": {"antiparallel_laser_frequency_mhz": sigma},
        "meta": {"epsilon_recomputed": epsilon, "epsilon_sigma_recomputed": 0.5 * sigma / nu_a,
                 "epsilon_published": data["published_result"]["epsilon"], "epsilon_sigma_published": data["published_result"]["sigma"],
                 "beta_nominal": data["experiment"]["beta_nominal"]},
    }]}
