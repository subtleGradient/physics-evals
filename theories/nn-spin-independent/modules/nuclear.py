"""Neutron-proton scattering from the deuteron binding energy alone.

If the force has a range much shorter than the wavelength and does not depend
on spin, the S-wave scattering amplitude is fixed by the position of the one
bound state: the wave function outside the force falls off as exp(-gamma r)
with hbar^2 gamma^2 / 2 mu = B_d, and continuity gives k cot(delta) = -gamma, so

    sigma = 4 pi / (k^2 + gamma^2)

for every spin state (Wigner 1933; Bethe & Peierls 1935).
"""
import math

from pe_theory import observable


@observable("nn.np_total_cross_section")
def np_total_cross_section(inputs, ctx):
    constants = ctx.constants
    mev = 1e6 * constants["eV"]
    m_n = constants["m_n"] * constants["c"] ** 2 / mev
    m_p = constants["m_p"] * constants["c"] ** 2 / mev
    hbar_c = constants["hbar"] * constants["c"] / mev / 1e-15
    energy = inputs["t_lab_mev"]
    s = (m_n + m_p) ** 2 + 2 * m_p * energy                                 # relativistic invariant, MeV^2
    k2 = m_p ** 2 * energy * (energy + 2 * m_n) / s / hbar_c ** 2            # c.m. momentum squared, fm^-2
    reduced_mass = m_n * m_p / (m_n + m_p)
    gamma2 = 2 * reduced_mass * ctx.parameters["deuteron_binding_mev"] / hbar_c ** 2
    return {"sigma_tot_mb": 10 * 4 * math.pi / (k2 + gamma2)}               # 1 fm^2 = 10 mb
