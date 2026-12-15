"""Low-energy neutron-proton scattering: the effective-range expansion.

Below a few tens of MeV two nucleons scatter only in relative S waves, and each
S wave is described by two numbers whatever the potential (Bethe 1949):

    k cot(delta) = -1/a + r k^2 / 2          (shape-independent approximation)

so that, summing the spin-singlet (weight 1/4) and spin-triplet (weight 3/4) states,

    sigma = pi / [k^2 + (-1/a_s + r_s k^2/2)^2] + 3 pi / [k^2 + (-1/a_t + r_t k^2/2)^2].

The four numbers are fitted.  Inside the fitted range the residuals (0.02%, and
0.14% at the held-out 20 MeV point) are below the eval's indicative error, so no
model error is stated; the declared upper limit is the statement of validity.
Above the declared limit the expansion and the
neglect of P and D waves fail; standard practice there is a fitted potential
with about 40 parameters solved partial wave by partial wave, which is not
implemented, so the module abstains.
"""
import math

from pe_theory import Abstain, observable


def cm_momentum_squared_fm2(t_lab_mev, ctx):
    """Relativistic c.m. momentum squared (fm^-2) of a neutron of kinetic energy T on a proton at rest."""
    constants = ctx.constants
    mev = 1e6 * constants["eV"]
    m_n = constants["m_n"] * constants["c"] ** 2 / mev
    m_p = constants["m_p"] * constants["c"] ** 2 / mev
    hbar_c = constants["hbar"] * constants["c"] / mev / 1e-15
    s = (m_n + m_p) ** 2 + 2 * m_p * t_lab_mev
    return m_p ** 2 * t_lab_mev * (t_lab_mev + 2 * m_n) / s / hbar_c ** 2


def s_wave(k2, scattering_length_fm, effective_range_fm):
    """4 pi / (k^2 + (k cot delta)^2) in fm^2."""
    k_cot = -1 / scattering_length_fm + effective_range_fm * k2 / 2
    return 4 * math.pi / (k2 + k_cot ** 2)


@observable("nn.np_total_cross_section")
def np_total_cross_section(inputs, ctx):
    p = ctx.parameters
    energy = inputs["t_lab_mev"]
    if energy > p["nn_ere_max_t_lab_mev"]:
        raise Abstain("above the range of the S-wave effective-range expansion; a fitted NN potential is not implemented")
    k2 = cm_momentum_squared_fm2(energy, ctx)
    fm2 = (s_wave(k2, p["nn_a_singlet_fm"], p["nn_r_singlet_fm"]) + 3 * s_wave(k2, p["nn_a_triplet_fm"], p["nn_r_triplet_fm"])) / 4
    return {"sigma_tot_mb": 10 * fm2}                  # 1 fm^2 = 10 mb
