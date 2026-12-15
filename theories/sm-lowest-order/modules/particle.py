"""The Standard Model at lowest order: no loops beyond the first, no radiative corrections."""
import math

import numpy as np
from pe_theory import Abstain, observable

COLOURS = 3
CHARGES = [2 / 3, -1 / 3, -1 / 3, 2 / 3, -1 / 3]          # u d s c b


@observable("collider.r_ratio")
def r_ratio(inputs, ctx):
    energies = np.atleast_1d(np.asarray(inputs["sqrt_s_gev"], dtype=float))
    open_flavours = 3 + (energies > ctx.parameters["open_charm_threshold_gev"]) + (energies > ctx.parameters["open_bottom_threshold_gev"])
    return {"r_hadrons": [COLOURS * sum(charge ** 2 for charge in CHARGES[:count]) for count in open_flavours]}


def alpha_s_one_loop(mu, ctx):
    a, at = ctx.parameters["alpha_s_mz"], ctx.constants["m_Z"]
    for threshold, flavours in ((ctx.parameters["m_b_msbar_gev"], 5), (ctx.parameters["m_c_msbar_gev"], 4), (0.0, 3)):
        b0 = (11 * COLOURS - 2 * flavours) / (12 * math.pi)
        stop = max(mu, threshold)
        a, at = a / (1 + a * b0 * math.log(stop ** 2 / at ** 2)), stop
        if mu >= threshold:
            return a


@observable("qcd.alpha_s_running")
def alpha_s_running(inputs, ctx):
    return {"alpha_s": [alpha_s_one_loop(mu, ctx) for mu in np.atleast_1d(inputs["scale_gev"])]}


def w_mass_tree(ctx):
    """M_W^2 (1 - M_W^2 / M_Z^2) = pi alpha / (sqrt(2) G_F)."""
    m_z = ctx.constants["m_Z"]
    product = math.pi * ctx.constants["alpha"] / (math.sqrt(2) * ctx.constants["G_F"] * m_z ** 2)
    return m_z * math.sqrt((1 + math.sqrt(1 - 4 * product)) / 2)


@observable("particle.mass")
def mass(inputs, ctx):
    if inputs["particle"] != "W":
        raise Abstain("at lowest order the Standard Model relates only the W mass to other measured quantities")
    return {"mass_gev": w_mass_tree(ctx)}


@observable("lepton.anomalous_magnetic_moment")
def anomaly(inputs, ctx):
    return {"anomaly": ctx.constants["alpha"] / (2 * math.pi)}


@observable("decay.leptonic_rate")
def leptonic_rate(inputs, ctx):
    parent = inputs["parent_mass_mev"] / 1e3
    daughters = np.atleast_1d(np.asarray(inputs["daughter_mass_mev"], dtype=float)) / 1e3
    rho = (daughters / parent) ** 2
    phase_space = 1 - 8 * rho + 8 * rho ** 3 - rho ** 4 - 12 * rho ** 2 * np.log(rho)
    width_gev = ctx.constants["G_F"] ** 2 * parent ** 5 / (192 * math.pi ** 3) * phase_space
    return {"rate_per_s": width_gev * ctx.constants["eV"] * 1e9 / ctx.constants["hbar"]}


@observable("hadron.multiplet_mass")
def multiplet_mass(inputs, ctx):
    """Exact flavour symmetry: every member of a multiplet has the same mass, the mean of the known ones."""
    return {"mass_mev": float(np.mean(inputs["known_mass_mev"]))}
