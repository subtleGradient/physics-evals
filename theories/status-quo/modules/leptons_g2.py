"""The muon's anomalous magnetic moment in the status quo.  Owner: pk-leptons.  Additive: plain
functions, no observable registered here; the muon branch of lepton.anomalous_magnetic_moment in
modules/particle.py calls muon_anomaly() (as atomic.py calls atomic_bethe.py).

The muon's anomalous magnetic moment
------------------------------------
The Standard Model value is the sum of four pieces (white paper of the Muon g-2 Theory Initiative,
arXiv:2505.21476, Table 1):

  QED        116 584 718.8(2) e-11   five loops; needs the three lepton masses and alpha
  electroweak        154.4(4) e-11   two loops
  hadronic vacuum polarization       lowest order 7132(61) e-11 from lattice QCD (or 6931(40) e-11
                                     from e+e- -> hadrons data in the 2020 edition), with the
                                     next two orders -99.6(1.3) and 12.4(1) e-11
  hadronic light by light  115.5(9.9) e-11

Not one of them is recomputed here to the accuracy of the measurement.  They are results of the
Standard Model obtained by others over decades, typed from the white paper into parameters with
status 'postulated', digits charged, and this cell carries them.  What IS computed here is the
low-order part (derivations/leptons_muon_anomaly.py prints how far it reaches):

  the universal QED series through five loops (modules/particle.py, shared with the electron; it
  does not depend on the mass, so it is not needed at run time),
  the two-loop vacuum-polarization insertions of an electron and a tau loop (one integral each),
  the one-loop electroweak term.

That part gives the answer's dependence on the muon mass that the question states: the typed sum
belongs to the measured muon mass, and the computed part is evaluated at the mass in the question
and at the measured one, the difference being added.  The stated uncertainty is the white paper's,
combined in quadrature: it is the numerical uncertainty of calculations inside the Standard Model
(lattice statistics and systematics, hadronic models), not an allowance for anything outside it.
"""
import math

from scipy import integrate

E11 = 1e-11


def _mev(ctx, name):
    """A lepton mass in MeV from the constants handed out (kg, or GeV for the tau)."""
    c = ctx.constants
    if name == "m_tau":
        return c["m_tau"] * 1e3
    return c[name] * c["c"] ** 2 / c["eV"] / 1e6


def vacuum_polarization_loop(mass_ratio):
    """Coefficient of (alpha/pi)^2 from one loop of a lepton of mass m_loop in the photon line of the
    one-loop vertex; mass_ratio = m_external / m_loop.

    a = (alpha/pi) int_0^1 dx (1 - x) [-Pi(-x^2 m^2/(1 - x))], with the renormalized one-loop
    -Pi(-Q^2) = (2 alpha/pi) int_0^1 dz z(1 - z) ln(1 + z(1 - z) Q^2/m_loop^2).
    Checks (derivations/leptons_muon_anomaly.py): equal masses give 119/36 - pi^2/3; a heavy loop gives
    (1/45) ratio^2; a light loop gives (1/3) ln(ratio) - 25/36 + ...
    """
    def inner(x):
        q2 = x * x / (1.0 - x) * mass_ratio ** 2
        value, _ = integrate.quad(lambda z: z * (1 - z) * math.log1p(z * (1 - z) * q2), 0.0, 1.0, epsabs=0, epsrel=1e-12)
        return 2.0 * (1.0 - x) * value
    total, _ = integrate.quad(inner, 0.0, 1.0, epsabs=0, epsrel=1e-11, limit=200)
    return total


def electroweak_one_loop(mass_mev, ctx):
    """W and Z loops at lowest order: G_F m^2/(8 sqrt2 pi^2) [5/3 + (1 - 4 s^2)^2/3], on-shell s^2 = 1 - M_W^2/M_Z^2."""
    c = ctx.constants
    sin2 = 1.0 - (c["m_W"] / c["m_Z"]) ** 2
    return c["G_F"] * (mass_mev / 1e3) ** 2 / (8 * math.sqrt(2) * math.pi ** 2) * (5 / 3 + (1 - 4 * sin2) ** 2 / 3)


def muon_anomaly_mass_dependent(mass_mev, ctx):
    """The mass-dependent part of the muon anomaly that this repository computes: electron and tau
    loops at two loops, W and Z at one loop.  Returns (total, pieces)."""
    a = ctx.constants["alpha"] / math.pi
    pieces = {
        "electron loop, two loops": vacuum_polarization_loop(mass_mev / _mev(ctx, "m_e")) * a ** 2,
        "tau loop, two loops": vacuum_polarization_loop(mass_mev / _mev(ctx, "m_tau")) * a ** 2,
        "W and Z, one loop": electroweak_one_loop(mass_mev, ctx),
    }
    return sum(pieces.values()), pieces


def muon_anomaly(inputs, ctx):
    """a_mu of the Standard Model; called from the muon branch of lepton.anomalous_magnetic_moment."""
    p = ctx.parameters
    names = ["qed", "ew", "hvp_lo", "hvp_nlo", "hvp_nnlo", "hlbl"]
    typed = sum(p[f"muon_anomaly_{name}_e11"] for name in names) * E11
    sigma = math.sqrt(sum(p[f"muon_anomaly_{name}_sigma_e11"] ** 2 for name in names)) * E11
    measured_mass = _mev(ctx, "m_mu")
    asked_mass = float(inputs.get("lepton_mass_mev", measured_mass))
    shift = 0.0
    if asked_mass != measured_mass:
        shift = muon_anomaly_mass_dependent(asked_mass, ctx)[0] - muon_anomaly_mass_dependent(measured_mass, ctx)[0]
    return {"anomaly": typed + shift}, {"sigma": {"anomaly": sigma}}
