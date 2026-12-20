"""Lepton asymmetry parameters at the Z pole.  Additive module; owner: pk-hadrons.

A_l = 2x / (1 + x^2),  x = gV/gA = 1 - 4 sin^2(theta_eff),  the same for e, mu, tau.

The effective angle comes from the W mass that modules/particle.py computes
(PDG 2024, Eq. 10.26 and Eq. 10.57):

    sin^2-hat(M_Z) = pi alpha / (sqrt(2) G_F M_W^2 (1 - Delta r-hat_W)),
    sin^2(theta_eff) = sin^2-hat(M_Z) + a small constant (declared parameter),

with Delta r-hat_W taken as the running of alpha to the Z alone (the same
expression as in w_mass).  Left out: the bosonic and higher-order terms of
Delta r-hat_W, and whatever w_mass leaves out.  Both are stated as the
uncertainty; A is very sensitive to them.
"""
import math
import sys

from pe_theory import Abstain, observable


def _particle_module():
    for name, module in list(sys.modules.items()):
        if name.endswith("particle") and hasattr(module, "w_mass") and hasattr(module, "lepton_masses_gev"):
            return module
    raise Abstain("out of scope: needs the W-mass calculation of status-quo's modules/particle.py, which is not loaded in this row")


def effective_sin2(ctx):
    """(sin^2 theta_eff for charged leptons, its uncertainty)."""
    c, particle = ctx.constants, _particle_module()
    alpha, m_z = c["alpha"], c["m_Z"]
    m_w, m_w_sigma = particle.w_mass(ctx)
    on_shell = sum(alpha / (3 * math.pi) * (math.log(m_z ** 2 / mass ** 2) - 5 / 3) for mass in particle.lepton_masses_gev(ctx)) \
        + ctx.parameters["delta_alpha_had5_mz"]
    running = on_shell + alpha / math.pi * (100 / 27 - 1 / 6 + 7 / 4 * math.log((m_w / m_z) ** 2))
    ms_bar = math.pi * alpha / (math.sqrt(2) * c["G_F"] * m_w ** 2 * (1 - running))
    sin2 = ms_bar + ctx.parameters["sin2_effective_minus_ms_bar"]
    relative = math.hypot(2 * m_w_sigma / m_w, alpha / (4 * math.pi * sin2) / (1 - running))
    return sin2, sin2 * relative


@observable("collider.z_asymmetry_parameter")
def z_asymmetry_parameter(inputs, ctx):
    if inputs["lepton"] not in ("e", "mu", "tau"):
        raise Abstain("only the charged leptons are implemented")
    sin2, sigma = effective_sin2(ctx)
    x = 1 - 4 * sin2
    slope = 8 * (1 - x ** 2) / (1 + x ** 2) ** 2          # |dA / d sin^2|
    return {"asymmetry_parameter": 2 * x / (1 + x ** 2)}, {"sigma": {"asymmetry_parameter": slope * sigma}}
