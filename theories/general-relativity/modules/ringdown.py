"""The ringing of the black hole left by a binary merger, in general relativity.  Turn 5 (invalidation evals).

The chain:

  1. Two black holes merge into one; by the uniqueness theorems of general relativity (Israel, Carter, Robinson)
     the stationary end state in vacuum is a Kerr black hole, fixed by its mass M_f and spin chi_f.
  2. M_f and chi_f follow from the binary by the field equations; they are computed by numerical relativity and
     summarised here by published fits for spins aligned with the orbit:
       final spin  (Barausse and Rezzolla 2009, ApJL 704, L40):
         chi_f = a + a nu (s4 a + s5 nu + t0) + nu (2 sqrt(3) + t2 nu + t3 nu^2),
         a = (chi_1 + chi_2 q^2) / (1 + q^2), with chi_1 = chi_2 = chi_eff here
       radiated energy (Barausse, Morozova and Rezzolla 2012, ApJ 758, 63):
         E/M = nu (1 - E_isco(a)) + 4 nu^2 [4 p0 + 16 p1 a (a + 1) + E_isco(a) - 1]
  3. The perturbations of a Kerr black hole ring at complex frequencies fixed by M_f and chi_f (Teukolsky
     equation); the fundamental l = m = 2 mode is summarised by the fit of Berti, Cardoso and Will (2006,
     PRD 73, 064030, Table VIII): M_f omega = 1.5251 - 1.1568 (1 - chi_f)^0.1292,
     Q = 0.7000 + 1.4187 (1 - chi_f)^-0.4990, tau = Q / (pi f).

Approximations: the coefficients of the three fits are recalled from memory (the papers are not on this machine);
the fits are good to a per cent or better in their range; precession (chi_p) is ignored; equal aligned spins are
assumed.  Detector-frame masses give detector-frame frequencies (the redshift drops out).
"""
import math

from pe_theory import Abstain, observable

S4, S5, T0, T2, T3 = -0.1229, 0.4537, -2.8904, -3.5171, 2.5763
P0, P1 = 0.04827, 0.01707


def isco_radius(a):
    """Radius of the innermost stable circular orbit of a Kerr black hole, units of GM/c^2 (prograde for a > 0)."""
    z1 = 1 + (1 - a * a) ** (1 / 3) * ((1 + a) ** (1 / 3) + (1 - a) ** (1 / 3))
    z2 = math.sqrt(3 * a * a + z1 * z1)
    return 3 + z2 - math.copysign(math.sqrt((3 - z1) * (3 + z1 + 2 * z2)), a)


def remnant(q, chi):
    """(M_f / M, chi_f) for mass ratio q <= 1 and equal aligned spins chi."""
    if q > 1:
        q = 1 / q
    nu = q / (1 + q) ** 2
    a = (chi + chi * q * q) / (1 + q * q)
    chi_f = a + a * nu * (S4 * a + S5 * nu + T0) + nu * (2 * math.sqrt(3) + T2 * nu + T3 * nu * nu)
    e_isco = math.sqrt(1 - 2 / (3 * isco_radius(a)))
    radiated = nu * (1 - e_isco) + 4 * nu * nu * (4 * P0 + 16 * P1 * a * (a + 1) + e_isco - 1)
    return 1 - radiated, chi_f


@observable("gw.ringdown_fundamental_mode")
def ringdown(inputs, ctx):
    q, chi = inputs["mass_ratio"], inputs["chi_eff"]
    if not (0 < q and abs(chi) < 0.9):
        raise Abstain("outside the range of the fits")
    mass_fraction, chi_f = remnant(q, chi)
    t_f = mass_fraction * inputs["detector_frame_total_mass_msun"] * ctx.constants["GM_sun"] / ctx.constants["c"] ** 3
    m_omega = 1.5251 - 1.1568 * (1 - chi_f) ** 0.1292
    quality = 0.7000 + 1.4187 * (1 - chi_f) ** -0.4990
    f = m_omega / (2 * math.pi * t_f)
    return {"f220_hz": f, "tau220_ms": 1e3 * quality / (math.pi * f)}
