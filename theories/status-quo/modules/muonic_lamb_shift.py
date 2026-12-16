"""The 2P1/2 - 2S1/2 interval of muonic hydrogen, deuterium and helium-3.  Additive module; owner: pk-proton.

WHAT IS QUOTED.  The answer is the published formula of bound-state QED with one nuclear charge
radius for every lepton,

    E(2P1/2) - E(2S1/2) = E_QED + C r^2 + E_NS ,

with the three coefficients of CODATA 2022, Table XV (p. 21; from Pachucki et al. 2024) for the
proton and the deuteron, and of Eq. 16 of Schuhmann et al. (CREMA, arXiv:2305.11679, p. 5; the same
theory) for the helion, carried as declared parameters.  Nothing in this repository computes E_QED (the electron-loop vacuum
polarization to two loops, the muon's self-energy, recoil), C beyond leading order, or E_NS (two-photon
exchange with the structure of the nucleus).  The observable is declared a lookup.  The cell tests
the arithmetic from radius to energy of that formula and whether the radius that electrons measure
is the one the muon sees.

WHAT IS COMPUTED.  The largest term, the one-loop vacuum polarization of the electron field
(Uehling) in first order with non-relativistic wave functions,

    dE = (Z alpha)^2 m_r c^2 (2 alpha / 3 pi) Int_1^inf dt (1 + 1/(2 t^2)) sqrt(t^2 - 1)/t^2 * k^2 / (2 (1 + k)^4),
    k = 2 t m_e / (Z alpha m_r),

where k^2/(2(1+k)^4) is <exp(-2 m_e t r)/r>(2S) - <...>(2P) in units of the inverse Bohr radius of
the muonic atom (hydrogenic radial integrals, done by hand).  It gives 205.007 meV for muonic
hydrogen, which the review of Antognini, Hagelstein and Pascalutsa prints as 205.0074 (Eq. 38).  It
is used for one thing only: the response of the answer to a lepton mass or a nuclear mass other
than the reference ones (with the finite-size coefficient scaled by m_r^3, its leading dependence).
At the reference masses both corrections vanish and the answer is the printed formula exactly.

The stated uncertainty is the printed one of E_QED and E_NS combined: what the formula's authors
say the theory leaves uncomputed.  The uncertainty of the input radius is the eval's, not ours.
"""
import math

from pe_theory import Abstain, observable

NUCLEI = {(1, 1): "p", (1, 2): "d", (2, 3): "h"}   # (charge number, mass number) -> set of quoted coefficients


def reduced_mass_u(lepton_mass_u, nuclear_mass_u):
    return lepton_mass_u * nuclear_mass_u / (lepton_mass_u + nuclear_mass_u)


def uehling_2p_minus_2s_milli_ev(z, lepton_mass_u, nuclear_mass_u, constants, steps=4000):
    """One-loop electron vacuum polarization, first order, non-relativistic 2S and 2P states; meV."""
    c = constants
    m_r = reduced_mass_u(lepton_mass_u, nuclear_mass_u)
    beta = z * c["alpha"] * m_r / (c["m_e"] / c["m_u"])     # electron Compton wavelength / Bohr radius of the atom
    total = 0.0
    for i in range(steps):                                  # t = 1/sin(theta), midpoint rule on (0, pi/2)
        theta = (i + 0.5) * (math.pi / 2) / steps
        s, cos = math.sin(theta), math.cos(theta)
        total += (1 + s * s / 2) * cos * cos * 2 * beta ** 2 * s / (beta * s + 2) ** 4
    integral = total * (math.pi / 2) / steps
    rest_energy_milli_ev = m_r * c["m_u"] * c["c"] ** 2 / c["eV"] * 1e3
    return (z * c["alpha"]) ** 2 * rest_energy_milli_ev * (2 * c["alpha"] / (3 * math.pi)) * integral


@observable("muonic_atom.lamb_shift")
def lamb_shift(inputs, ctx):
    z, mass, radius, lepton = (float(inputs[name]) for name in ("nuclear_charge", "nuclear_mass_u", "nuclear_charge_radius_fm", "lepton_mass_u"))
    nucleus = NUCLEI.get((round(z), round(mass))) if z == round(z) else None
    if nucleus is None:
        raise Abstain("out of scope: the quoted formula is carried for the proton, the deuteron and the helion only")
    p, c = ctx.parameters, ctx.constants
    reference_lepton = c["m_mu"] / c["m_u"]
    reference_nucleus = c["m_p"] / c["m_u"] if nucleus == "p" else p[f"muonic_reference_{nucleus}_mass_u"]
    if abs(lepton / reference_lepton - 1) > 0.05 or abs(mass / reference_nucleus - 1) > 0.05:
        raise Abstain("out of scope: the quoted coefficients are for a muon on a proton, deuteron or helion; only masses within 5 per cent are extrapolated")
    mass_response = (uehling_2p_minus_2s_milli_ev(z, lepton, mass, c)
                     - uehling_2p_minus_2s_milli_ev(z, reference_lepton, reference_nucleus, c))
    size_scale = (reduced_mass_u(lepton, mass) / reduced_mass_u(reference_lepton, reference_nucleus)) ** 3
    energy = (p[f"muonic_{nucleus}_e_qed_milli_ev"] + mass_response
              + p[f"muonic_{nucleus}_c_milli_ev_per_fm2"] * size_scale * radius ** 2 + p[f"muonic_{nucleus}_e_ns_milli_ev"])
    sigma = math.hypot(p[f"muonic_{nucleus}_e_qed_error_milli_ev"], p[f"muonic_{nucleus}_e_ns_error_milli_ev"])
    return {"lamb_shift_milli_ev": energy}, {"sigma": {"lamb_shift_milli_ev": sigma}}
