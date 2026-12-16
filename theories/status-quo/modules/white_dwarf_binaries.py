"""Orbital decay of a binary from its masses: Einstein's quadrupole formula.  Additive module (helper pk-gravity2b, session 3).

Chain, for two point masses m1, m2 (total M) on a circular orbit of separation a and angular frequency n:

  1. Kepler's third law (Newtonian limit of the two-body problem):   n^2 a^3 = G M.
  2. Quadrupole formula (linearized Einstein equations, slow motion):  power = (G / 5 c^5) <d^3Q_ij/dt^3 d^3Q_ij/dt^3>
     with Q_ij the traceless mass quadrupole.  For the circular orbit Q rotates at 2n and
         power = (32/5) G^4 m1^2 m2^2 M / (c^5 a^5).
  3. Orbital energy E = -G m1 m2 / (2 a);  dE/dt = -power  gives  da/dt = -2 a^2 power / (G m1 m2).
  4. P_b proportional to a^(3/2):   dP_b/dt = (3/2) (P_b / a) da/dt.

With masses in seconds (G m / c^3) the four steps combine to  dP_b/dt = -(192 pi / 5) (Mc n)^(5/3),
Mc = (m1 m2)^(3/5) / M^(1/5).  The code follows the steps instead of the closed form.

No dipole term: in general relativity the mass that radiates is the inertial mass whatever the body's
internal binding (strong equivalence principle), so the mass dipole of an isolated pair is constant.  The
answer does not depend on what the companion is.

Truncation, returned as sigma: the next order of the radiation reaction and of the orbit is of relative
size (M n)^(2/3) ~ (v/c)^2 with a coefficient of a few; six times that is stated, as in modules/dynamics.py.
"""
import math

from pe_theory import observable


@observable("binary.orbital_decay_from_masses")
def orbital_decay_from_masses(inputs, ctx):
    unit = ctx.constants["GM_sun"] / ctx.constants["c"] ** 3          # G M_sun / c^3, seconds
    m1, m2 = inputs["pulsar_mass_msun"] * unit, inputs["companion_mass_msun"] * unit
    total = m1 + m2
    period = inputs["orbital_period_d"] * ctx.constants["day"]
    n = 2.0 * math.pi / period
    a = (total / n ** 2) ** (1.0 / 3.0)                               # step 1, light-seconds
    power = 32.0 / 5.0 * m1 ** 2 * m2 ** 2 * total / a ** 5           # step 2, in units of c^5/G
    a_dot = -2.0 * a ** 2 * power / (m1 * m2)                         # step 3
    value = 1.5 * period / a * a_dot                                  # step 4
    k = 3.0 * (total * n) ** (2.0 / 3.0)
    return {"orbital_period_derivative": value}, {"sigma": {"orbital_period_derivative": 2.0 * k * abs(value)}}
