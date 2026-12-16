"""The 2P1/2 - 2S1/2 interval of a muonic atom at leading order, with every number computed here.

Two terms, both first-order perturbation theory with non-relativistic hydrogenic 2S and 2P states
of the reduced mass m_r:

  vacuum polarization   the one-loop polarization of the electron field (the Uehling potential),

      dE = (Z alpha)^2 m_r c^2 (2 alpha / 3 pi) Int_1^inf dt (1 + 1/(2 t^2)) sqrt(t^2 - 1)/t^2 * k^2 / (2 (1 + k)^4),
      k = 2 t m_e / (Z alpha m_r);

      the last factor is <exp(-2 m_e t r)/r>(2S) - <...>(2P) in units of the inverse Bohr radius of the
      atom (hydrogenic radial integrals done by hand: (1/2)[(1+k)^-2 - 2(1+k)^-3 + (3/2)(1+k)^-4] for 2S,
      (1/4)(1+k)^-4 for 2P).  The t integral is done numerically with t = 1/sin(theta).

  finite size           E(2S) rises by (2 pi / 3) Z alpha |psi_2S(0)|^2 r^2 = (Z alpha)^4 m_r^3 c^4 r^2 / (12 hbar^2 c^2);
                        the 2P state vanishes at the nucleus.

Left out, knowingly: the two-loop polarization, the relativistic and recoil corrections, the muon's
own self-energy, and everything that depends on the structure of the nucleus beyond its rms radius.
For muonic hydrogen they add about 1.0 meV to about 201 meV (CODATA 2022, Table XV, against this
calculation), which is some thirty times the error of the eval.  No uncertainty is stated.
"""
import math

from pe_theory import Abstain, observable


def reduced_mass_u(lepton_mass_u, nuclear_mass_u):
    return lepton_mass_u * nuclear_mass_u / (lepton_mass_u + nuclear_mass_u)


def vacuum_polarization_milli_ev(z, reduced_u, c, steps=4000):
    beta = z * c["alpha"] * reduced_u / (c["m_e"] / c["m_u"])      # electron Compton wavelength / Bohr radius of the atom
    total = 0.0
    for i in range(steps):                                         # midpoint rule in theta on (0, pi/2)
        theta = (i + 0.5) * (math.pi / 2) / steps
        s, cos = math.sin(theta), math.cos(theta)
        total += (1 + s * s / 2) * cos * cos * 2 * beta ** 2 * s / (beta * s + 2) ** 4
    rest_energy_milli_ev = reduced_u * c["m_u"] * c["c"] ** 2 / c["eV"] * 1e3
    return (z * c["alpha"]) ** 2 * rest_energy_milli_ev * (2 * c["alpha"] / (3 * math.pi)) * total * (math.pi / 2) / steps


def finite_size_milli_ev(z, reduced_u, radius_fm, c):
    """Shift of E(2P) - E(2S): minus (Z alpha)^4 (m_r c^2)^3 r^2 / (12 (hbar c)^2)."""
    rest_energy_ev = reduced_u * c["m_u"] * c["c"] ** 2 / c["eV"]
    hbar_c_ev_fm = c["hbar"] * c["c"] / c["eV"] * 1e15
    return -(z * c["alpha"]) ** 4 * rest_energy_ev ** 3 * radius_fm ** 2 / (12 * hbar_c_ev_fm ** 2) * 1e3


@observable("muonic_atom.lamb_shift")
def lamb_shift(inputs, ctx):
    z, mass, radius, lepton = (float(inputs[name]) for name in ("nuclear_charge", "nuclear_mass_u", "nuclear_charge_radius_fm", "lepton_mass_u"))
    c = ctx.constants
    reduced = reduced_mass_u(lepton, mass)
    bohr_radius_fm = c["hbar"] / (z * c["alpha"] * reduced * c["m_u"] * c["c"]) * 1e15
    if radius > 0.1 * bohr_radius_fm:
        raise Abstain("out of scope: the nucleus is not small against the orbit, first-order perturbation theory in its size does not apply")
    return {"lamb_shift_milli_ev": vacuum_polarization_milli_ev(z, reduced, c) + finite_size_milli_ev(z, reduced, radius, c)}
