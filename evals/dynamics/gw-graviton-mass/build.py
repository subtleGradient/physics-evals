"""The alpha = 0 term of the dispersion of gravitational waves (a graviton mass), from the combined GWTC-3 posterior.
The other seven powers of Table VII are asked as off-grid questions and not scored."""
import math

import yaml

ROW = "gwtc3_43_events"


def load(ctx):
    return yaml.safe_load(ctx.data("lvk-gwtc3-dispersion/table7.yaml").read_text(encoding="utf-8"))


def gaussian_from_conditional_bounds(negative_bound, positive_bound, credibility=0.90):
    """(mean, sigma) of the Gaussian for which the two published statements hold:
         P(A < -negative_bound | A < 0) = 1 - credibility,   P(A > positive_bound | A > 0) = 1 - credibility.
    Two equations, two unknowns; the published P(A < 0) is not used and serves as a check."""
    from scipy.optimize import fsolve
    from scipy.stats import norm
    tail = 1.0 - credibility

    def equations(x):
        mean, sigma = x[0], math.exp(x[1])
        q = norm.cdf(-mean / sigma)
        return [norm.cdf((-negative_bound - mean) / sigma) - tail * q,
                norm.sf((positive_bound - mean) / sigma) - tail * (1.0 - q)]

    start = [(positive_bound - negative_bound) / 2.0, math.log((positive_bound + negative_bound) / 3.0)]
    mean, log_sigma = fsolve(equations, start, xtol=1.0e-12)
    sigma = math.exp(log_sigma)
    return float(mean), float(sigma), float(norm.cdf(-mean / sigma))


def reduction(ctx, row=ROW):
    """Per power alpha: mean and sigma of the amplitude in eV^(2-alpha), the implied and the printed P(A < 0)."""
    data = load(ctx)
    out = []
    for alpha, exponent, (negative, positive, quantile) in zip(data["alpha"], data["unit_log10"], data["rows"][row]["bounds"]):
        mean, sigma, implied = gaussian_from_conditional_bounds(negative, positive)
        unit = 10.0 ** exponent
        out.append({"alpha": alpha, "unit": unit, "mean": mean * unit, "sigma": sigma * unit,
                    "implied_quantile": implied, "printed_quantile": quantile / 100.0,
                    "negative_bound": negative * unit, "positive_bound": positive * unit})
    return out


def build(ctx):
    data = load(ctx)
    table = reduction(ctx)
    first = table[0]
    assert first["alpha"] == 0
    case = {
        "id": "GWTC-3-alpha-0",
        "inputs": {"momentum_power": 0.0},
        "targets": {"dispersion_amplitude": first["mean"]},
        "sigma": {"dispersion_amplitude": first["sigma"]},
        "meta": {"bound_negative_90": first["negative_bound"], "bound_positive_90": first["positive_bound"],
                 "printed_P_negative": first["printed_quantile"], "implied_P_negative": first["implied_quantile"],
                 "graviton_mass_bound_90_ev": data["graviton_mass_bound_90_ev"], "events": data["events"]["total"]},
    }
    probes = [{"inputs": {"momentum_power": float(row["alpha"])}} for row in table[1:]]
    return {"cases": [case], "probe_inputs": probes}
