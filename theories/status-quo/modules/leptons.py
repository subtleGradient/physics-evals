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

The muon's lifetime from the masses of the W and the Z
-----------------------------------------------------
The Fermi constant is defined from the muon's lifetime, so predicting the lifetime from G_F is a
circle.  The Standard Model has another route: muon decay is the exchange of a W, so
G_F = pi alpha / (sqrt2 M_W^2 (1 - M_W^2/M_Z^2)(1 - Delta r)), with Delta r the same radiative
correction that modules/particle.py uses to predict M_W (running of alpha and the top loop).
decay.lifetime_from_boson_masses computes G_F that way from the masses in the question and hands
it to particle.py's decay-rate formula (two-loop QED).  The stated uncertainty is that of Delta r,
alpha/(4 pi sin^2), the bosonic one-loop terms left out: 0.5% on the lifetime.

The polarisation of taus made at the Z
-------------------------------------
e+ e- -> tau+ tau- through a photon and a Z, at tree level with effective couplings: for each
helicity of the incoming electron and of the outgoing tau the amplitude is
Q_e Q_tau + chi(s) c_e c_tau, c_L = 2 sin^2 - 1, c_R = 2 sin^2, chi the Z propagator relative to the
photon's in the G_F scheme (the one modules/particle.py uses for R); equal helicities go as
(1 + cos theta)^2, opposite ones as (1 - cos theta)^2.  The weak mixing angle is not an input: the
on-shell one follows from the W mass that particle.py predicts from alpha, G_F, M_Z and m_t, and the
effective leptonic one is sin^2_eff = sin^2_W + cos^2_W rho_t (the leading top-quark term).  Left
out: the remaining one-loop corrections to the angle and photon radiation from the initial state.
The stated uncertainty is what the W mass's stated uncertainty does to the angle (0.0008), which is
4% of the polarisation.

Lepton pairs above the Z
------------------------
The same amplitudes give the cross section and the forward-backward asymmetry of e+ e- -> mu+ mu-
or tau+ tau- at any energy: sigma_0 = (4 pi alpha(s)^2 / 3s)(F_same + F_opp)/4 and
A_FB = (3/4)(F_same - F_opp)/(F_same + F_opp), F the summed squared amplitudes for equal and for
opposite helicities.  Above the Z most events radiate a photon from the initial state and return
to the resonance; the experiments select the rest by asking that the pair keep a fraction
s'/s of the squared energy.  That cut is applied here by folding sigma_0(z s), z from the cut to 1,
with the standard radiator of the incoming electrons, first order with soft photons exponentiated,
    G(z) = beta (1 - z)^(beta - 1) [1 + 3 beta/4 + (alpha/pi)(pi^2/3 - 1/2)] - beta (1 + z)/2,
    beta = (2 alpha/pi)(ln(s/m_e^2) - 1)
(the radiator of Kuraev and Fadin 1985 as used in the LEP reports; written from memory, unchecked
against a source on this machine; derivations/leptons_selfcheck.py checks its normalisation
against the first-order total).  Left out: weak box diagrams (W pairs in the loop), second-order
radiation, radiation from the final state and its interference.  Their sizes, about
(alpha/(4 pi sin^2)) ln^2(s/M_W^2) = 1% and beta^2/2 = 0.7% at 200 GeV, are stated as 2% on the
cross section and 0.01 on the asymmetry.

Charge radii seen by electrons
------------------------------
In the status quo the rms charge radius is a property of the nucleus: an electron and a muon see
the same one.  nucleus.charge_radius_electron_probe returns the radius given in the question.
"""
import math
import sys
import types

from scipy import integrate

from pe_theory import Abstain, observable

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


# ---------------------------------------------------------------- muon lifetime without G_F

def _particle_module():
    """modules/particle.py as already loaded in this process (under the loader's name, or a borrower's)."""
    for name, module in list(sys.modules.items()):
        if name.endswith("particle") and hasattr(module, "leptonic_rate") and hasattr(module, "lepton_masses_gev"):
            return module
    raise Abstain("the electroweak module (status-quo modules/particle.py) is not loaded")


def fermi_constant_from_boson_masses(w_gev, z_gev, ctx):
    """(G_F in GeV^-2, relative uncertainty) from alpha, M_W and M_Z.

    M_W^2 (1 - M_W^2/M_Z^2) = pi alpha / (sqrt2 G_F (1 - Delta r)),
    Delta r = Delta alpha-hat(M_Z) - rho_t cos^2/sin^2, rho_t = 3 G_F m_t^2/(8 sqrt2 pi^2):
    the expression of particle.w_mass (PDG 2024, Eqs. 10.12, 10.22, 10.23) solved for G_F instead of M_W.
    derivations/leptons_muon_lifetime.py checks that the two are inverses of each other.
    """
    c, particle = ctx.constants, _particle_module()
    alpha = c["alpha"]
    cos2 = (w_gev / z_gev) ** 2
    sin2 = 1.0 - cos2
    on_shell = sum(alpha / (3 * math.pi) * (math.log(z_gev ** 2 / mass ** 2) - 5 / 3) for mass in particle.lepton_masses_gev(ctx)) \
        + ctx.parameters["delta_alpha_had5_mz"]
    ms_bar = on_shell + alpha / math.pi * (100 / 27 - 1 / 6 + 7 / 4 * math.log(cos2))
    tree = math.pi * alpha / (math.sqrt(2) * w_gev ** 2 * sin2)
    fermi = tree
    for _ in range(50):
        rho_top = 3 * fermi * c["m_t"] ** 2 / (8 * math.sqrt(2) * math.pi ** 2)
        fermi = tree / (1.0 - (ms_bar - rho_top * cos2 / sin2))
    # Left out: the rest of the one-loop bosonic correction to Delta r, of order alpha / (4 pi sin^2).
    return fermi, alpha / (4 * math.pi * sin2)


@observable("decay.lifetime_from_boson_masses")
def lifetime_from_boson_masses(inputs, ctx):
    """Mean life of a charged lepton decaying to a lighter one and two neutrinos, from M_W and M_Z."""
    fermi, relative = fermi_constant_from_boson_masses(float(inputs["w_mass_gev"]), float(inputs["z_mass_gev"]), ctx)
    shadow = types.SimpleNamespace(constants=dict(ctx.constants, G_F=fermi), parameters=ctx.parameters)
    answer, extras = _particle_module().leptonic_rate(
        {"parent_mass_mev": inputs["parent_mass_mev"], "daughter_mass_mev": [inputs["daughter_mass_mev"]]}, shadow)
    rate = float(answer["rate_per_s"][0])
    qed = float(extras["sigma"]["rate_per_s"][0]) / rate
    return {"mean_life_s": 1.0 / rate}, {"sigma": {"mean_life_s": math.hypot(2.0 * relative, qed) / rate}}


# ---------------------------------------------------------------- tau polarisation at the Z

def effective_weak_mixing(ctx):
    """(sin^2 theta_eff for charged leptons, its uncertainty) from alpha, G_F, M_Z and m_t."""
    c, particle = ctx.constants, _particle_module()
    w, w_sigma = particle.w_mass(ctx)
    cos2 = (w / c["m_Z"]) ** 2
    rho_top = 3 * c["G_F"] * c["m_t"] ** 2 / (8 * math.sqrt(2) * math.pi ** 2)
    return (1.0 - cos2) + cos2 * rho_top, 2.0 * cos2 * w_sigma / w


def helicity_weights(s, sin2, ctx):
    """|amplitude|^2 of e-(i) e+ -> l-(f) l+ for helicities i, f in {L, R}, in units of the photon's alone."""
    c, particle = ctx.constants, _particle_module()
    chi = c["G_F"] * c["m_Z"] ** 2 / (2 * math.sqrt(2) * math.pi * float(particle.alpha_running(s, ctx))) \
        * s / complex(s - c["m_Z"] ** 2, c["m_Z"] * c["Gamma_Z"])
    coupling = {"L": 2.0 * sin2 - 1.0, "R": 2.0 * sin2}
    return {(i, f): abs(1.0 + chi * coupling[i] * coupling[f]) ** 2 for i in "LR" for f in "LR"}     # Q_e Q_l = 1


def tau_polarisation_in_bins(sqrt_s, lows, highs, sin2, ctx):
    """Mean helicity of the tau- in each bin of cos(theta), theta between the tau- and the incoming e-."""
    s = sqrt_s ** 2
    weight = helicity_weights(s, sin2, ctx)
    result = []
    for low, high in zip(lows, highs):
        same = ((1 + high) ** 3 - (1 + low) ** 3) / 3.0           # integral of (1 + cos)^2
        opposite = ((1 - low) ** 3 - (1 - high) ** 3) / 3.0       # integral of (1 - cos)^2
        right = weight[("R", "R")] * same + weight[("L", "R")] * opposite
        left = weight[("L", "L")] * same + weight[("R", "L")] * opposite
        result.append((right - left) / (right + left))
    return result


@observable("collider.tau_polarisation")
def tau_polarisation(inputs, ctx):
    lows = [float(x) for x in inputs["cos_theta_lo"]]
    highs = [float(x) for x in inputs["cos_theta_hi"]]
    sqrt_s = float(inputs["sqrt_s_gev"])
    sin2, sin2_sigma = effective_weak_mixing(ctx)
    central = tau_polarisation_in_bins(sqrt_s, lows, highs, sin2, ctx)
    shifted = tau_polarisation_in_bins(sqrt_s, lows, highs, sin2 + sin2_sigma, ctx)
    return {"polarisation": central}, {"sigma": {"polarisation": [abs(a - b) for a, b in zip(central, shifted)]}}


# ---------------------------------------------------------------- lepton pairs above the Z

GEV2_TO_PB_FACTOR = 1e40          # 1 m^2 = 1e28 barn = 1e40 pb


def born_forward_backward_pb(s, sin2, ctx):
    """(forward, backward) cross sections in pb of e+ e- -> l+ l- at squared energy s (GeV^2), no radiation."""
    c, particle = ctx.constants, _particle_module()
    weight = helicity_weights(s, sin2, ctx)
    same = weight[("L", "L")] + weight[("R", "R")]
    opposite = weight[("L", "R")] + weight[("R", "L")]
    hbarc_gev_m = c["hbar"] * c["c"] / c["eV"] / 1e9
    point = 4 * math.pi * float(particle.alpha_running(s, ctx)) ** 2 / (3 * s) * hbarc_gev_m ** 2 * GEV2_TO_PB_FACTOR
    total = point * (same + opposite) / 4.0
    asymmetry = 0.75 * (same - opposite) / (same + opposite)
    return total * (1 + asymmetry) / 2.0, total * (1 - asymmetry) / 2.0


def radiator_fold(function, s, z_min, ctx):
    """int_{z_min}^{1} dz G(z) function(z s) with the initial-state radiator G (see the module docstring)."""
    c = ctx.constants
    alpha = c["alpha"]
    electron_gev = c["m_e"] * c["c"] ** 2 / c["eV"] / 1e9
    beta = 2 * alpha / math.pi * (math.log(s / electron_gev ** 2) - 1.0)
    soft = 1.0 + 0.75 * beta + alpha / math.pi * (math.pi ** 2 / 3 - 0.5)
    # soft part: substitute t = (1 - z)^beta, so that int beta (1-z)^(beta-1) f dz = int_0^{x^beta} f dt
    upper = (1.0 - z_min) ** beta
    soft_part, _ = integrate.quad(lambda t: function((1.0 - t ** (1.0 / beta)) * s), 0.0, upper, epsabs=0, epsrel=1e-9, limit=200)
    hard_part, _ = integrate.quad(lambda z: -0.5 * beta * (1.0 + z) * function(z * s), z_min, 1.0, epsabs=0, epsrel=1e-9, limit=200)
    return soft * soft_part + hard_part


@observable("collider.lepton_pair_production")
def lepton_pair_production(inputs, ctx):
    if inputs["final_lepton"] not in ("mu", "tau"):
        raise Abstain("only muon and tau pairs: electron pairs also scatter by photon exchange in the t channel, which is not computed here")
    sin2, _ = effective_weak_mixing(ctx)
    z_min = float(inputs["min_sprime_over_s"])
    sigma, asymmetry = [], []
    for sqrt_s in inputs["sqrt_s_gev"]:
        s = float(sqrt_s) ** 2
        forward = radiator_fold(lambda sp: born_forward_backward_pb(sp, sin2, ctx)[0], s, z_min, ctx)
        backward = radiator_fold(lambda sp: born_forward_backward_pb(sp, sin2, ctx)[1], s, z_min, ctx)
        sigma.append(forward + backward)
        asymmetry.append((forward - backward) / (forward + backward))
    # Left out: weak boxes, second-order and final-state radiation (sizes in the module docstring).
    return {"sigma_pb": sigma, "afb": asymmetry}, {"sigma": {"sigma_pb": [0.02 * value for value in sigma], "afb": [0.01 for _ in asymmetry]}}
