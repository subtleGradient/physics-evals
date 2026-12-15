"""Standard Model answers for the particle domain, at the level each capability needs.

qcd.alpha_s
    Perturbative QCD running coupling in the MS-bar scheme.  The renormalisation
    group equation is integrated numerically with the three-loop beta function
    (b0, b1, b2 as in the PDG "Quantum Chromodynamics" review, Eq. 9.3),
    starting from one free parameter, alpha_s at the Z mass, with five active
    flavours.  The number of active flavours changes by one at mu = m_q(m_q)
    for charm, bottom and top, with the two-loop matching condition of the same
    review (Eq. 9.4, c20).  Not included: the four-loop term b3 and three-loop
    matching (effect below 0.5% above 2 GeV).  Meaningless below about 1 GeV,
    where the series fails.  Expected accuracy of the running between 90 GeV
    and 2 TeV: 0.1% (it reproduces to that level the pairs alpha_s(m_Z),
    alpha_s(Q) that ATLAS publishes for the same bins).

ee.hadron_ratio
    Quark-parton model with perturbative QCD corrections: colour factor N_c,
    quark charges, QCD series 1 + a + c2 a^2 + c3 a^3 with a = alpha_s/pi
    (PDG QCD review, Eq. 9.8-9.9; the a^4 term is omitted, under 1% at 2 GeV).
    Charm and bottom pairs are produced only above twice the lightest
    open-flavour meson mass (a hadronic fact perturbation theory does not
    supply: two declared masses), with the lowest-order velocity factor
    beta (3 - beta^2)/2 and Schwinger's interpolation of the O(alpha_s) mass
    effect.  Z exchange and photon-Z interference at tree level with on-shell
    sin^2(theta_W) = 1 - (m_W/m_Z)^2, width neglected.  Expected accuracy in the
    continuum: 1-2%.  Not included: resonances (rho, omega, phi, J/psi,
    Upsilon families) and the regions just above each open-flavour threshold,
    where local quark-hadron duality fails; the Z line shape (declined above
    0.85 m_Z); electroweak loops.

hadron.total_cross_section
    There is no first-principles QCD calculation of a total hadronic
    cross-section.  The standard description is a fitted Regge/Froissart form
    (COMPETE collaboration; used by the PDG):
        sigma(s) = H ln^2(s/s_M) + P + R1 (s/s_M)^-eta1 -/+ R2 (s/s_M)^-eta2
    with H = pi (hbar c / M c^2)^2 and s_M = (2 m_p + M)^2 c^4; the last term is
    negative for p p and positive for pbar p.  Six declared parameters, all
    fitted by the harness; only p p and pbar p are answered.

electroweak.higgs_mass
    The Standard Model does not predict the Higgs boson mass: it is a free
    parameter (equivalently the quartic coupling), declared as such.

particle.mass
    Not implemented.  Hadron masses follow from QCD only through lattice
    calculations whose quark-mass inputs are fixed from measured hadron masses;
    lepton and quark masses are free parameters.  No prediction is made.
"""
import math

import numpy as np

from pe.sdk import Declined

PROTON, ANTIPROTON = 2212, -2212      # Particle Data Group Monte Carlo numbers (labels)


# ---------------------------------------------------------------- strong coupling

def _beta_coefficients(nf):
    """MS-bar beta-function coefficients for d alpha_s / d ln(mu^2) = -(b0 a^2 + b1 a^3 + b2 a^4)."""
    b0 = (33.0 - 2.0 * nf) / (12.0 * math.pi)
    b1 = (153.0 - 19.0 * nf) / (24.0 * math.pi ** 2)
    b2 = (2857.0 - 5033.0 / 9.0 * nf + 325.0 / 27.0 * nf * nf) / (128.0 * math.pi ** 3)
    return b0, b1, b2


def _run(a_start, t_start, t_end, nf, steps=64):
    """Integrate the RGE from t_start to t_end (t = ln mu^2; arrays allowed) with classical Runge-Kutta."""
    b0, b1, b2 = _beta_coefficients(nf)

    def slope(a):
        return -(b0 + (b1 + b2 * a) * a) * a * a

    a = np.broadcast_to(np.asarray(a_start, dtype=float), np.shape(t_end)).copy()
    h = (np.asarray(t_end, dtype=float) - t_start) / steps
    with np.errstate(over="ignore", invalid="ignore"):
        for _ in range(steps):
            k1 = slope(a)
            k2 = slope(a + 0.5 * h * k1)
            k3 = slope(a + 0.5 * h * k2)
            k4 = slope(a + h * k3)
            a = a + h * (k1 + 2.0 * k2 + 2.0 * k3 + k4) / 6.0
        a = np.where((a > 0.0) & (a < math.pi), a, np.nan)     # outside: perturbation theory has failed
    return a


def _match_up(a_lower):
    """Coupling with one flavour more at mu = m_h(m_h): PDG QCD review Eq. 9.4 with c10 = 0, c20 = -11/(72 pi^2)."""
    return a_lower * (1.0 - 11.0 / (72.0 * math.pi ** 2) * a_lower ** 2)


def _match_down(a_upper):
    """Inverse of _match_up, by Newton iteration."""
    c20 = -11.0 / (72.0 * math.pi ** 2)
    a_lower = a_upper
    for _ in range(6):
        a_lower = a_lower - (a_lower * (1.0 + c20 * a_lower ** 2) - a_upper) / (1.0 + 3.0 * c20 * a_lower ** 2)
    return a_lower


def alpha_s(ctx, scale):
    """alpha_s at energy scale(s) 'scale' (same unit as the declared masses)."""
    scale = np.asarray(scale, dtype=float)
    m_z, a_z = ctx.params["mZ_c2"], ctx.params["alpha_s_MZ"]
    t = 2.0 * np.log(scale / m_z)                       # ln(mu^2 / m_Z^2)
    t_c, t_b, t_t = (2.0 * math.log(ctx.params[name] / m_z)
                     for name in ("mc_msbar_c2", "mb_msbar_c2", "mt_msbar_c2"))
    a5 = _run(a_z, 0.0, np.clip(t, t_b, t_t), 5)
    a6_start = _match_up(float(_run(a_z, 0.0, np.asarray(t_t), 5)))
    a6 = _run(a6_start, t_t, np.maximum(t, t_t), 6)
    a4_start = _match_down(float(_run(a_z, 0.0, np.asarray(t_b), 5)))
    a4 = _run(a4_start, t_b, np.clip(t, t_c, t_b), 4)
    a3_start = _match_down(float(_run(a4_start, t_b, np.asarray(t_c), 4)))
    a3 = _run(a3_start, t_c, np.minimum(t, t_c), 3)
    return np.where(t >= t_t, a6, np.where(t >= t_b, a5, np.where(t >= t_c, a4, a3)))


# ---------------------------------------------------------------- e+ e- -> hadrons

def _hadron_ratio(ctx, sqrt_s):
    sqrt_s = np.asarray(sqrt_s, dtype=float)
    m_z, m_w = ctx.params["mZ_c2"], ctx.params["mW_c2"]
    if np.any(sqrt_s > 0.85 * m_z):
        raise Declined("Z line shape (width, radiative corrections) is not implemented")
    n_c = ctx.params["n_colors"]
    q_up, q_down = ctx.params["quark_charge_up"], ctx.params["quark_charge_down"]
    sin2 = 1.0 - (m_w / m_z) ** 2                       # on-shell weak mixing angle
    s_ratio = (sqrt_s / m_z) ** 2
    chi = s_ratio / (s_ratio - 1.0) / (4.0 * sin2 * (1.0 - sin2))     # Z propagator over photon propagator
    v_e, a_e = -0.5 + 2.0 * sin2, -0.5                   # electron: T3 = -1/2, charge -1
    lepton = v_e ** 2 + a_e ** 2

    # flavour: (charge, weak isospin, production threshold mass or None for massless)
    flavours = [(q_up, 0.5, None), (q_down, -0.5, None), (q_down, -0.5, None),
                (q_up, 0.5, ctx.params["charm_threshold_mass_c2"]),
                (q_down, -0.5, ctx.params["bottom_threshold_mass_c2"])]
    open_ = [np.ones_like(sqrt_s, dtype=bool) if m is None else sqrt_s > 2.0 * m for _, _, m in flavours]
    nf = sum(o.astype(float) for o in open_)
    a = alpha_s(ctx, sqrt_s) / math.pi
    c2 = 1.9857 - 0.1152 * nf
    c3 = -6.63694 - 1.20013 * nf - 0.00518 * nf * nf
    massless = 1.0 + a + c2 * a ** 2 + c3 * a ** 3
    total = np.zeros_like(sqrt_s)
    charge_sum = np.zeros_like(sqrt_s)
    for (charge, t3, mass), is_open in zip(flavours, open_):
        v_q, a_q = t3 - 2.0 * charge * sin2, t3
        vector = charge ** 2 - 2.0 * charge * v_e * v_q * chi + lepton * v_q ** 2 * chi ** 2
        axial = lepton * a_q ** 2 * chi ** 2
        if mass is None:
            total = total + n_c * (vector + axial) * massless
            charge_sum = charge_sum + charge
            continue
        beta = np.sqrt(np.clip(1.0 - (2.0 * mass / sqrt_s) ** 2, 1.0e-12, 1.0))
        # Schwinger's interpolation: 1 + (4/3) alpha_s f(beta) replaces 1 + alpha_s/pi; f(1) = 3/(4 pi)
        f = math.pi / (2.0 * beta) - (3.0 + beta) / 4.0 * (math.pi / 2.0 - 3.0 / (4.0 * math.pi))
        qcd_vector = massless + a * (4.0 * math.pi / 3.0 * f - 1.0)
        part = n_c * (vector * beta * (3.0 - beta ** 2) / 2.0 * qcd_vector + axial * beta ** 3 * massless)
        total = total + np.where(is_open, part, 0.0)
        charge_sum = charge_sum + np.where(is_open, charge, 0.0)
    return total - 1.240 * charge_sum ** 2 * a ** 3       # singlet ("light-by-light") term, photon exchange


# ---------------------------------------------------------------- registration

def register(T):

    @T.capability("qcd.alpha_s")
    def strong_coupling(ctx, Q):
        return {"alpha_s": alpha_s(ctx, Q)}

    @T.capability("ee.hadron_ratio")
    def hadron_ratio(ctx, sqrt_s):
        return {"R": _hadron_ratio(ctx, sqrt_s)}

    @T.capability("hadron.total_cross_section")
    def total_cross_section(ctx, sqrt_s, projectile, target):
        if int(round(target)) != PROTON or int(round(projectile)) not in (PROTON, ANTIPROTON):
            raise Declined("only p p and pbar p are parametrised")
        sign = -1.0 if int(round(projectile)) == PROTON else 1.0
        c, hbar = ctx.const["c"], ctx.const["hbar"]
        scale = ctx.params["sigtot_M_c2"]
        s_ratio = (np.asarray(sqrt_s, dtype=float) / (2.0 * ctx.const["m_p"] * c * c + scale)) ** 2
        h = math.pi * (hbar * c / scale) ** 2
        sigma = (h * np.log(s_ratio) ** 2 + ctx.params["sigtot_P"]
                 + ctx.params["sigtot_R1"] * s_ratio ** (-ctx.params["sigtot_eta1"])
                 + sign * ctx.params["sigtot_R2"] * s_ratio ** (-ctx.params["sigtot_eta2"]))
        return {"sigma_tot": sigma}

    @T.capability("electroweak.higgs_mass")
    def higgs_mass(ctx, G_F):
        return {"m_H": ctx.params["m_H"]}
