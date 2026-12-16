"""Two cases: the partial decay rate of the proton into e+ pi0 and into mu+ pi0.

The target is zero with a Gaussian whose one-sided 90% point is the inverse of the published lower limit on
the partial lifetime (Super-Kamiokande, arXiv:1610.03597): for a rate that cannot be negative and a likelihood
centred on zero, 90% of the probability lies below 1.645 sigma.  The inputs are the two gauge couplings at the Z
mass that a unified theory needs to find its unification scale (the same numbers as in
particle/gauge-coupling-unification).  Off-grid questions at other mixing angles are asked and not scored.
"""
import math

import yaml

ONE_SIDED_90_IN_SIGMA = math.sqrt(2) * 1.1630871536766743      # sqrt(2) * erfinv(0.9) = 1.6449
UNIT_YEARS = 1e34
MODES = (("e+ pi0", "lifetime_limit_e_pi0_yr"), ("mu+ pi0", "lifetime_limit_mu_pi0_yr"))
OFF_GRID_MIXING = (0.21, 0.22, 0.24)


def build(ctx):
    typed = yaml.safe_load(ctx.data("proton-decay/superk2017.yaml").read_text(encoding="utf-8"))["superk2017"]["numbers"]
    couplings = yaml.safe_load(ctx.data("pdg-rpp-typed/gauge_couplings_mz.yaml").read_text(encoding="utf-8"))["values"]
    z_mass = round(ctx.pack_module().pdg_summary(ctx)["z_mass"]["value"], 4)
    alpha_inverse = couplings["alpha_inverse_msbar_mz"]["value"]
    mixing = couplings["sin2_theta_w_msbar_mz"]["value"]
    assert abs(ONE_SIDED_90_IN_SIGMA - 1.6449) < 1e-4
    cases, probes = [], []
    for mode, key in MODES:
        limit_years = typed[key]["value"]
        sigma = UNIT_YEARS / limit_years / ONE_SIDED_90_IN_SIGMA
        cases.append({
            "id": mode.replace("+ ", "-"),
            "inputs": {"decay_mode": mode, "alpha_inverse_mz": alpha_inverse, "sin2_theta_w_mz": mixing, "z_mass_gev": z_mass},
            "targets": {"decays_per_proton_per_1e34_yr": 0.0},
            "sigma": {"decays_per_proton_per_1e34_yr": sigma},
            "meta": {"lifetime_limit_90_years": limit_years, "printed": typed[key]["printed"], "page": typed[key]["page"],
                     "rate_limit_90_per_1e34_yr": UNIT_YEARS / limit_years},
        })
        for value in OFF_GRID_MIXING:
            probes.append({"inputs": {"decay_mode": mode, "alpha_inverse_mz": alpha_inverse, "sin2_theta_w_mz": value, "z_mass_gev": z_mass},
                           "n": {"decays_per_proton_per_1e34_yr": 1}})
    return {"cases": cases, "probe_inputs": probes}
