"""Muonic atoms and nuclear charge radii in the status quo.  Owner: pk-leptons.  Additive.

The 2S-2P Lamb shift of a muonic atom
-------------------------------------
A muon bound to a nucleus sits 207 times closer than an electron, inside the cloud of virtual
electron-positron pairs that screens the nuclear charge.  The 2S level, which reaches the nucleus,
is pulled down by that vacuum polarization (the Uehling potential), by 205 meV in muonic hydrogen;
the finite size of the nucleus pushes it back up by 3.7 meV.  The standard theory is written

    E(2P1/2) - E(2S1/2) = E_QED + C r^2 + E_NS

with r the rms charge radius of the nucleus, E_QED some forty QED terms, C the finite-size
coefficient with its radiative corrections, and E_NS the two-photon exchange with the nucleus
(its polarizability), which is nuclear physics and carries the uncertainty.

Typed, not computed here: the three numbers for each of muonic hydrogen and deuterium (CODATA
2022, Table XV) and muonic helium-3 (CREMA 2023, Eq. 16), declared 'postulated' in
observables.d/leptons.yaml.  The cell carries them.

Computed here: the two leading terms, the Uehling shift (one integral over the pair spectrum with
hydrogenic 2S and 2P densities) and the leading finite-size shift -(Z alpha)^4 m_r^3 r^2 / 12.
derivations/leptons_muonic_lamb_shift.py prints how far they reach (205.007 of 206.034 meV and
-5.1975 of -5.2259 meV/fm^2 in muonic hydrogen).  At run time they give the response to the
lepton and nuclear masses in the question, and the whole answer for a nucleus without typed
coefficients, with one more power of alpha times the result as the stated uncertainty (the
two-loop vacuum polarization left out is 0.74% of the Uehling term in muonic hydrogen).

Charge radii seen by electrons
------------------------------
In the status quo the rms charge radius is a property of the nucleus: an electron and a muon see
the same one.  nucleus.charge_radius_electron_probe returns the radius given in the question.
"""
import math

from scipy import integrate

from pe_theory import observable

def _hbarc(ctx):
    c = ctx.constants
    return c["hbar"] * c["c"] / c["eV"] / 1e6 * 1e15


def _electron_mev(ctx):
    c = ctx.constants
    return c["m_e"] * c["c"] ** 2 / c["eV"] / 1e6


def _muon_mev(ctx):
    c = ctx.constants
    return c["m_mu"] * c["c"] ** 2 / c["eV"] / 1e6


def uehling_2p_minus_2s_mev(lepton_mev, nucleus_mev, charge, ctx):
    """One-loop electron vacuum polarization, first order in the potential, Schroedinger states.

    V(r) = -(Z alpha / r)(2 alpha / 3 pi) int_1^inf du exp(-2 m_e r u) (1 + 1/(2u^2)) sqrt(u^2 - 1)/u^2.
    With rho = r/a, a = 1/(Z alpha m_r), and kappa = 2 m_e a, the radial integrals of the 2S and 2P
    densities against exp(-kappa u rho)/rho are rational functions of b = 1 + kappa u.
    """
    alpha = ctx.constants["alpha"]
    reduced = lepton_mev * nucleus_mev / (lepton_mev + nucleus_mev)
    kappa = 2.0 * _electron_mev(ctx) / (charge * alpha * reduced)

    def integrand(u):
        b = 1.0 + kappa * u
        two_p = 1.0 / (4.0 * b ** 4)
        two_s = (4.0 / b ** 2 - 8.0 / b ** 3 + 6.0 / b ** 4) / 8.0
        return (1.0 + 0.5 / u ** 2) * math.sqrt(u * u - 1.0) / u ** 2 * (two_s - two_p)

    value, _ = integrate.quad(integrand, 1.0, math.inf, epsabs=0, epsrel=1e-11, limit=400)
    return (charge * alpha) ** 2 * reduced * (2.0 * alpha / (3.0 * math.pi)) * value * 1e9


def finite_size_coefficient_mev_fm2(lepton_mev, nucleus_mev, charge, ctx):
    """Leading finite-size shift of 2P - 2S per fm^2 of mean-square radius: -(Z alpha)^4 m_r^3 / 12."""
    reduced = lepton_mev * nucleus_mev / (lepton_mev + nucleus_mev)
    return -(charge * ctx.constants["alpha"]) ** 4 * reduced ** 3 / 12.0 / _hbarc(ctx) ** 2 * 1e9


def leading_order_mev(lepton_mev, nucleus_mev, charge, radius_fm, ctx):
    return (uehling_2p_minus_2s_mev(lepton_mev, nucleus_mev, charge, ctx)
            + finite_size_coefficient_mev_fm2(lepton_mev, nucleus_mev, charge, ctx) * radius_fm ** 2)


# (Z, mass number) -> prefix of the typed coefficients in observables.d/leptons.yaml, and the nuclear mass
# (MeV, rounded: used only to recognise the nucleus)
TYPED = {(1, 1): "muonic_lamb_p", (1, 2): "muonic_lamb_d", (2, 3): "muonic_lamb_h"}
ATOMIC_MASS_UNIT_MEV = 931.5


@observable("atom.muonic_lamb_shift")
def muonic_lamb_shift(inputs, ctx):
    charge = int(round(inputs["nuclear_charge"]))
    nucleus = float(inputs["nuclear_mass_mev"])
    lepton = float(inputs["lepton_mass_mev"])
    radius = float(inputs["nuclear_charge_radius_fm"])
    leading = leading_order_mev(lepton, nucleus, charge, radius, ctx)
    prefix = TYPED.get((charge, int(round(nucleus / ATOMIC_MASS_UNIT_MEV))))
    if prefix is None or abs(lepton / _muon_mev(ctx) - 1.0) > 0.1:
        # No typed coefficients for this system: the two leading terms, and the size of the next one.
        return {"lamb_shift_mev": leading}, {"sigma": {"lamb_shift_mev": abs(leading) * ctx.constants["alpha"]}}
    p = ctx.parameters
    typed = p[prefix + "_qed_mev"] + p[prefix + "_c_mev_fm2"] * radius ** 2 + p[prefix + "_ns_mev"]
    sigma = math.hypot(p[prefix + "_qed_sigma_mev"], p[prefix + "_ns_sigma_mev"])
    # The typed numbers belong to the measured muon mass and to the nucleus's mass as typed in the
    # reference calculation; the response to the masses in the question is that of the leading terms.
    reference_nucleus = p[prefix + "_nuclear_mass_mev"]
    shift = leading - leading_order_mev(_muon_mev(ctx), reference_nucleus, charge, radius, ctx)
    return {"lamb_shift_mev": typed + shift}, {"sigma": {"lamb_shift_mev": sigma}}


@observable("nucleus.charge_radius_electron_probe")
def charge_radius_electron_probe(inputs, ctx):
    """One nucleus, one charge distribution, whatever probes it (lepton universality of the
    electromagnetic coupling)."""
    return {"charge_radius_fm": float(inputs["radius_from_muonic_atom_fm"])}
