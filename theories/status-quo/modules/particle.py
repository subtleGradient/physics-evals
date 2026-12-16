"""The Standard Model for the particle-physics evals, at the leading practical order.

What is computed, and what is not:

  alpha_s(Q)     two-loop running from one fitted number, alpha_s(M_Z), with the
                 charm and bottom thresholds; five flavours above the bottom mass
                 at every scale, because that is how the extractions are quoted.
  R(s)           quark-parton model with three colours, photon and Z exchange at
                 tree level in the G_F scheme, massless QCD correction through
                 order alpha_s^2.  Quark masses enter only as thresholds.
  alpha(s)       one-loop leptonic running plus the hadronic shift at the Z, which
                 is an input obtained by others from low-energy hadron data.

  sigma_tot      not calculable from QCD: the PDG/COMPETE parametrization, six
                 fitted numbers for pp and pbar-p, declared as a fit.
  M_W            from alpha, G_F and M_Z with the two largest radiative
                 corrections: the running of alpha to M_Z and the top-quark loop
                 (PDG 2024, Eqs. 10.22-10.23).  The remaining bosonic loops are
                 left out and stated as the uncertainty.
  M_H            not predicted: a free parameter of the Standard Model.
  a_e            QED through five loops (two and three loops from their closed
                 forms, four and five from published numerical coefficients),
                 plus the muon loop.  Hadronic and weak loops are left out.
  l -> l' nu nu  Fermi theory with phase space, QED corrections to two loops
                 and the W propagator (PDG 2024, Eqs. 10.9-10.10 and 10.44).
  hadron masses  not calculated.  Within a flavour multiplet, first-order
                 breaking of SU(3) by the strange-quark mass (Gell-Mann-Okubo)
                 relates one member to the others.

Stated uncertainties are truncation estimates: the size of the last term kept or
of the first effect left out, named where they are computed.
"""
import math

import numpy as np
from scipy.special import zeta

from pe_theory import Abstain, observable

COLOURS = 3
C_A, C_F, T_F = 3, 4 / 3, 1 / 2                      # SU(3) invariants
# (electric charge, third component of weak isospin) in order of mass: d u s c b
QUARKS = [(-1 / 3, -1 / 2), (2 / 3, 1 / 2), (-1 / 3, -1 / 2), (2 / 3, 1 / 2), (-1 / 3, -1 / 2)]
ELECTRON = (-1, -1 / 2)


# ---------------------------------------------------------------- couplings

def lepton_masses_gev(ctx):
    to_gev = ctx.constants["c"] ** 2 / ctx.constants["eV"] / 1e9
    return [ctx.constants["m_e"] * to_gev, ctx.constants["m_mu"] * to_gev, ctx.constants["m_tau"]]


def alpha_running(s, ctx):
    """QED coupling at timelike s (GeV^2), valid well above the light hadrons.

    Leptons at one loop.  Quarks: the measured five-flavour shift at the Z mass,
    moved to s with the perturbative slope of five massless flavours.
    """
    alpha, m_z = ctx.constants["alpha"], ctx.constants["m_Z"]
    leptons = sum(alpha / (3 * math.pi) * (np.log(s / mass ** 2) - 5 / 3) for mass in lepton_masses_gev(ctx))
    charges_squared = COLOURS * sum(charge ** 2 for charge, _ in QUARKS)
    hadrons = ctx.parameters["delta_alpha_had5_mz"] + alpha / (3 * math.pi) * charges_squared * np.log(s / m_z ** 2)
    return alpha / (1 - leptons - hadrons)


def beta(a, flavours):
    """d alpha_s / d ln(mu^2) at two loops."""
    b0 = (11 * C_A - 4 * T_F * flavours) / (12 * math.pi)
    b1 = (17 * C_A ** 2 - (10 * C_A + 6 * C_F) * T_F * flavours) / (24 * math.pi ** 2)
    return -b0 * a ** 2 - b1 * a ** 3


def evolve(a, mu_from, mu_to, flavours, steps=200):
    """Runge-Kutta integration of the two-loop equation in ln(mu^2)."""
    h = (math.log(mu_to ** 2) - math.log(mu_from ** 2)) / steps
    for _ in range(steps):
        k1 = beta(a, flavours)
        k2 = beta(a + h * k1 / 2, flavours)
        k3 = beta(a + h * k2 / 2, flavours)
        k4 = beta(a + h * k3, flavours)
        a = a + h * (k1 + 2 * k2 + 2 * k3 + k4) / 6
    return a


def alpha_s(mu, ctx):
    """Strong coupling at scale mu (GeV): 5 flavours above m_b, 4 above m_c, 3 below."""
    m_b, m_c = ctx.parameters["m_b_msbar_gev"], ctx.parameters["m_c_msbar_gev"]
    a, at = ctx.parameters["alpha_s_mz"], ctx.constants["m_Z"]
    for threshold, flavours in ((m_b, 5), (m_c, 4), (0.0, 3)):
        if mu >= threshold:
            return evolve(a, at, mu, flavours)
        a, at = evolve(a, at, threshold, flavours), threshold


@observable("qcd.alpha_s_running")
def alpha_s_running(inputs, ctx):
    scales = np.atleast_1d(np.asarray(inputs["scale_gev"], dtype=float))
    values = np.array([alpha_s(mu, ctx) for mu in scales])
    # Truncation: the three-loop term of the beta function is of relative size alpha_s/pi
    # compared with the two-loop term, accumulated over the distance run from the Z.
    sigma = values * (values / math.pi) ** 2 * np.abs(np.log(scales / ctx.constants["m_Z"]))
    return {"alpha_s": values}, {"sigma": {"alpha_s": sigma}}


# ---------------------------------------------------------------- e+ e- -> hadrons

def weak_mixing(ctx):
    """sin^2(theta_W) from alpha(M_Z), G_F and M_Z at tree level."""
    m_z = ctx.constants["m_Z"]
    product = math.pi * float(alpha_running(m_z ** 2, ctx)) / (math.sqrt(2) * ctx.constants["G_F"] * m_z ** 2)
    return (1 - math.sqrt(1 - 4 * product)) / 2


def r_parton(sqrt_s, ctx):
    """R at one energy: (value, active flavours, QCD factor pieces)."""
    s = sqrt_s ** 2
    flavours = 3 + (sqrt_s > ctx.parameters["open_charm_threshold_gev"]) + (sqrt_s > ctx.parameters["open_bottom_threshold_gev"])
    m_z, width = ctx.constants["m_Z"], ctx.constants["Gamma_Z"]
    sin2 = weak_mixing(ctx)
    # Z propagator relative to the photon's, G_F scheme; R is normalized to alpha(s).
    chi = ctx.constants["G_F"] * m_z ** 2 / (2 * math.sqrt(2) * math.pi * float(alpha_running(s, ctx))) * s / complex(s - m_z ** 2, m_z * width)
    charge_e, isospin_e = ELECTRON
    vector_e, axial_e = isospin_e - 2 * charge_e * sin2, isospin_e
    total = 0.0
    for charge, isospin in QUARKS[:flavours]:
        vector, axial = isospin - 2 * charge * sin2, isospin
        total += (charge_e * charge) ** 2 + 2 * charge_e * charge * vector_e * vector * chi.real \
            + (vector_e ** 2 + axial_e ** 2) * (vector ** 2 + axial ** 2) * abs(chi) ** 2
    a = alpha_s(sqrt_s, ctx) / math.pi
    second = 365 / 24 - 11 * zeta(3) + flavours * (-11 / 12 + 2 / 3 * zeta(3))
    return COLOURS * total, flavours, a, second * a ** 2


@observable("collider.r_ratio")
def r_ratio(inputs, ctx):
    energies = np.atleast_1d(np.asarray(inputs["sqrt_s_gev"], dtype=float))
    values, sigmas = [], []
    for sqrt_s in energies:
        born, flavours, first, second = r_parton(sqrt_s, ctx)
        values.append(born * (1 + first + second))
        # Left out: higher orders in alpha_s (taken as the size of the last term kept) and the
        # masses of the heaviest open quarks, whose leading tree-level effect on a vector
        # current is (3/8)(threshold^2/s)^2 of that quark's share.
        mass_effect = 0.0
        for key, (charge, _) in (("open_charm_threshold_gev", QUARKS[3]), ("open_bottom_threshold_gev", QUARKS[4])):
            threshold = ctx.parameters[key]
            if sqrt_s > threshold:
                mass_effect += COLOURS * charge ** 2 * 3 / 8 * (threshold / sqrt_s) ** 4
        sigmas.append(math.hypot(born * abs(second), mass_effect))
    return {"r_hadrons": values}, {"sigma": {"r_hadrons": sigmas}}


# ---------------------------------------------------------------- total hadronic cross sections

def total_cross_section_mb(sqrt_s, antiproton, ctx):
    """sigma = H ln^2(s/s_M) + P + R1 (s/s_M)^-eta1 -+ R2 (s/s_M)^-eta2   (- for pp, + for pbar p)

    with H = pi (hbar c)^2 / M^2 and s_M = (2 m_p + M)^2: the form of the PDG
    fits to total cross sections (COMPETE).  M, P, R1, eta1, R2, eta2 are fitted.
    """
    p = ctx.parameters
    gev = ctx.constants["eV"] * 1e9
    proton = ctx.constants["m_p"] * ctx.constants["c"] ** 2 / gev
    hbar_c_squared_mb = (ctx.constants["hbar"] * ctx.constants["c"] / gev) ** 2 * 1e31      # GeV^2 mb
    scale = p["sigma_tot_m_gev"]
    x = np.asarray(sqrt_s, dtype=float) ** 2 / (2 * proton + scale) ** 2
    sign = 1 if antiproton else -1
    return math.pi * hbar_c_squared_mb / scale ** 2 * np.log(x) ** 2 + p["sigma_tot_p_mb"] \
        + p["sigma_tot_r1_mb"] * x ** -p["sigma_tot_eta1"] + sign * p["sigma_tot_r2_mb"] * x ** -p["sigma_tot_eta2"]


@observable("collider.total_cross_section")
def total_cross_section(inputs, ctx):
    if inputs["target"] != "p" or inputs["projectile"] not in ("p", "pbar"):
        raise Abstain("the parametrization is fitted for pp and pbar-p only")
    return {"sigma_tot_mb": total_cross_section_mb(inputs["sqrt_s_gev"], inputs["projectile"] == "pbar", ctx)}


# ---------------------------------------------------------------- W and Higgs masses

def w_mass(ctx):
    """(M_W, uncertainty) in GeV.

    M_W^2 (1 - M_W^2/M_Z^2) = pi alpha / (sqrt(2) G_F (1 - Delta r)),
    Delta r = Delta alpha-hat(M_Z) - rho_t cos^2/sin^2,
    rho_t = 3 G_F m_t^2 / (8 sqrt(2) pi^2),
    with the MS-bar shift of alpha at the Z: the on-shell leptonic (one loop)
    and hadronic (measured) shifts plus (alpha/pi)(100/27 - 1/6 - (7/4) ln(M_Z^2/M_W^2))
    (PDG 2024, Eqs. 10.12, 10.22, 10.23).  Solved by iteration.
    """
    c = ctx.constants
    alpha, m_z = c["alpha"], c["m_Z"]
    born = math.pi * alpha / (math.sqrt(2) * c["G_F"] * m_z ** 2)
    on_shell = sum(alpha / (3 * math.pi) * (math.log(m_z ** 2 / mass ** 2) - 5 / 3) for mass in lepton_masses_gev(ctx)) \
        + ctx.parameters["delta_alpha_had5_mz"]
    rho_top = 3 * c["G_F"] * c["m_t"] ** 2 / (8 * math.sqrt(2) * math.pi ** 2)
    cos2 = (1 + math.sqrt(1 - 4 * born)) / 2
    for _ in range(50):
        ms_bar = on_shell + alpha / math.pi * (100 / 27 - 1 / 6 + 7 / 4 * math.log(cos2))
        delta_r = ms_bar - rho_top * cos2 / (1 - cos2)
        cos2 = (1 + math.sqrt(1 - 4 * born / (1 - delta_r))) / 2
    mass = m_z * math.sqrt(cos2)
    # Left out: the rest of the one-loop bosonic correction, of order alpha / (4 pi sin^2).
    # d M_W / d Delta r = -(M_W / 2) sin^2 / (cos^2 - sin^2).
    sin2 = 1 - cos2
    return mass, mass / 2 * sin2 / (cos2 - sin2) * alpha / (4 * math.pi * sin2)


@observable("particle.mass")
def particle_mass(inputs, ctx):
    if inputs["particle"] == "W":
        mass, sigma = w_mass(ctx)
        return {"mass_gev": mass}, {"sigma": {"mass_gev": sigma}}
    if inputs["particle"] == "H":
        raise Abstain("the Higgs mass is a free parameter of the Standard Model (the quartic coupling is not predicted)")
    raise Abstain("this mass is an input of the Standard Model as implemented here")


# ---------------------------------------------------------------- lepton anomaly

def qed_universal_coefficients(ctx):
    """Coefficients of (alpha/pi)^n, n = 1..5, of the mass-independent QED anomaly."""
    pi, ln2 = math.pi, math.log(2)
    z3, z5 = zeta(3), zeta(5)
    polylog4_half = sum(1 / (2 ** n * n ** 4) for n in range(1, 60))
    two_loop = 197 / 144 + pi ** 2 / 12 + 3 / 4 * z3 - pi ** 2 / 2 * ln2                       # Petermann; Sommerfield 1957
    three_loop = 83 / 72 * pi ** 2 * z3 - 215 / 24 * z5 \
        + 100 / 3 * (polylog4_half + ln2 ** 4 / 24 - pi ** 2 * ln2 ** 2 / 24) \
        - 239 / 2160 * pi ** 4 + 139 / 18 * z3 - 298 / 9 * pi ** 2 * ln2 + 17101 / 810 * pi ** 2 + 28259 / 5184   # Laporta, Remiddi 1996
    return [1 / 2, two_loop, three_loop, ctx.parameters["qed_anomaly_four_loop"], ctx.parameters["qed_anomaly_five_loop"]]


@observable("lepton.anomalous_magnetic_moment")
def anomaly(inputs, ctx):
    if inputs["lepton"] == "mu":          # added by pk-leptons: the muon is answered in modules/leptons_g2.py
        try:
            import leptons_g2
        except ImportError:      # a row that borrows this module without leptons_g2.py (a part not yet re-synced)
            raise Abstain("the muon is answered by status-quo's modules/leptons_g2.py, which this row has not loaded")
        return leptons_g2.muon_anomaly(inputs, ctx)
    if inputs["lepton"] != "e":
        raise Abstain("only the electron and the muon are implemented")
    a = ctx.constants["alpha"] / math.pi
    universal = sum(coefficient * a ** (order + 1) for order, coefficient in enumerate(qed_universal_coefficients(ctx)))
    # A muon loop in the photon propagator: (1/45)(m_e/m_mu)^2 at leading order in the mass ratio.
    muon_loop = (ctx.constants["m_e"] / ctx.constants["m_mu"]) ** 2 / 45 * a ** 2
    # Left out: hadronic, tau and weak loops.  Hadrons are about as heavy as the muon, so the
    # muon loop itself is taken as the size of what is missing.
    return {"anomaly": universal + muon_loop}, {"sigma": {"anomaly": muon_loop}}


# ---------------------------------------------------------------- leptonic decays

@observable("decay.leptonic_rate")
def leptonic_rate(inputs, ctx):
    """Gamma(l -> l' nu nubar (gamma)) in 1/s.

    Gamma = G_F^2 m^5 / (192 pi^3) F(rho) [1 + H1(rho) a + H2(rho) a^2] [1 + (3/5)(m^2 - m_mu^2)/M_W^2],
    rho = (m'/m)^2, a = alpha-hat(m)/pi  (PDG 2024, Eqs. 10.9, 10.10 and 10.44).
    G_F is defined from the muon lifetime by this formula with the muon's own
    propagator factor absorbed, hence the difference of squared masses.
    """
    c, pi = ctx.constants, math.pi
    gev = c["eV"] * 1e9
    muon = c["m_mu"] * c["c"] ** 2 / gev
    parent = inputs["parent_mass_mev"] / 1e3
    daughters = np.atleast_1d(np.asarray(inputs["daughter_mass_mev"], dtype=float)) / 1e3
    rho = (daughters / parent) ** 2
    phase_space = 1 - 8 * rho + 8 * rho ** 3 - rho ** 4 - 12 * rho ** 2 * np.log(rho)
    # alpha at the scale of the decaying lepton: one-loop running through the lighter charged leptons
    lighter = [mass for mass in lepton_masses_gev(ctx) if mass < parent]
    a = 1 / (1 / c["alpha"] - sum(2 / (3 * pi) * math.log(parent / mass) for mass in lighter)) / pi
    h1 = 25 / 8 - pi ** 2 / 2 - (9 + 4 * pi ** 2 + 12 * np.log(rho)) * rho + 16 * pi ** 2 * rho ** 1.5
    h2 = 156815 / 5184 - 518 / 81 * pi ** 2 - 895 / 36 * zeta(3) + 67 / 720 * pi ** 4 + 53 / 6 * pi ** 2 * math.log(2) \
        - 5 / 4 * pi ** 2 * np.sqrt(rho)
    propagator = 1 + 3 / 5 * (parent ** 2 - muon ** 2) / w_mass(ctx)[0] ** 2
    width_gev = c["G_F"] ** 2 * parent ** 5 / (192 * pi ** 3) * phase_space * (1 + h1 * a + h2 * a ** 2) * propagator
    rate = width_gev * gev / c["hbar"]
    # Left out: three-loop QED and the hadronic part of the two-loop term; taken as the two-loop term times a.
    return {"rate_per_s": rate}, {"sigma": {"rate_per_s": rate * np.abs(h2) * a ** 3}}


# ---------------------------------------------------------------- hadron multiplets

@observable("hadron.multiplet_mass")
def multiplet_mass(inputs, ctx):
    """Gell-Mann-Okubo: first-order breaking of flavour SU(3) by an octet operator.

    M^p = a + b Y + c [I(I + 1) - Y^2/4],  Y = baryon number + strangeness,
    with p = 1 for baryons and p = 2 for mesons (whose squared masses are linear
    in the quark masses; b = 0 because a meson family contains its antiparticles).
    The coefficients are solved from the known members, in the least-squares
    sense when there are more members than independent terms (in the decuplet
    the two terms are proportional, which gives the equal-spacing rule).
    """
    baryon = inputs["baryon_number"]
    power = 1 if baryon else 2

    def terms(strangeness, isospin):
        hypercharge = baryon + strangeness
        row = [1.0, isospin * (isospin + 1) - hypercharge ** 2 / 4]
        return row + [hypercharge] if baryon else row

    known = np.asarray(inputs["known_mass_mev"], dtype=float)
    design = np.array([terms(s, i) for s, i in zip(inputs["known_strangeness"], inputs["known_isospin"])])
    coefficients = np.linalg.lstsq(design, known ** power, rcond=None)[0]
    mass = float(np.dot(terms(inputs["strangeness"], inputs["isospin"]), coefficients)) ** (1 / power)
    # Left out: second order in the breaking.  The first-order effect is the spread of the known
    # masses; the second-order one is taken as that spread squared over the mean mass.
    spread = float(np.std(known))
    return {"mass_mev": mass}, {"sigma": {"mass_mev": spread ** 2 / float(np.mean(known))}}
