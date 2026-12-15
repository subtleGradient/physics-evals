"""The medium and its three candidate constitutive laws.

State of the medium at each point: a flow velocity v, a material (strain)
metric h, and a signal-speed factor N.  Everything built from the medium's
excitations, which is every ruler and clock, measures

    ds^2 = -N^2 c^2 dt^2 + h_ij (dx^i - v^i dt) (dx^j - v^j dt).

The three laws say which of (N, v, h) are dynamical and what energy they carry.

river      v only.  N = 1, h flat.  Pressureless potential flow in its own
           Newtonian potential:  dv/dt + (v.grad) v = -grad Phi,
           laplacian Phi = 4 pi G rho - Lambda c^2.
elastic    v and h.  N = 1.  Lagrangian density
           (c^4 / 16 pi G) sqrt(h) [ (K_ij K^ij - K^2) / c^2 + R(h) - 2 Lambda ],
           K_ij = (1/2)(d_t h_ij + D_i v_j + D_j v_i): half the rate of change
           of the strain as seen by the flow.  R(h) is the incompatibility of
           the strain.  These are Einstein's equations in unit-lapse form,
           without the Hamiltonian constraint; what the constraint would have
           set to zero is instead conserved along the flow and gravitates as
           pressureless matter.
capillary  N, v and h.  The elastic Lagrangian with N restored, plus a term in
           |grad ln N| chosen so that the total energy the medium stores in a
           gradient of N is quadratic at large gradients (Newton, Einstein) and
           cubic below a0 / c^2.  The crossover is a constitutive function; two
           candidates are the variants capillary-simple and capillary.

Each function below is the solution of one of these laws in one situation.
"""
import numpy as np


def law(ctx):
    return ctx.options["law"]


# -- a single static mass ---------------------------------------------------------------

def inflow_speed_squared(mu, r):
    """Stationary inflow onto a point mass, at rest at infinity.

    river: Bernoulli, v^2 / 2 = mu / r.  elastic and capillary (at accelerations
    far above a0): the same flow solves the full equations outside the mass
    (it is the Painleve-Gullstrand form of the unique static vacuum solution).
    """
    return 2.0 * mu / r


def static_line_element(mu, r, c):
    """Deviations (dA, dB, dC) of the line element of a point mass from flat space.

    With N = 1 and h flat, ds^2 = -c^2 dt^2 + (dr + v dt)^2 + r^2 dOmega^2 for inflow speed v.
    The time T = t - integral v dr / (c^2 - v^2) removes the cross term (machine-checked in
    formal/Theories/ClaudeMedium, which caught a sign slip in an earlier version of this line):
        ds^2 = -(1 - w) c^2 dT^2 + dr^2 / (1 - w) + r^2 dOmega^2,   w = v^2 / c^2.
    r is the areal radius.  Written as deviations so that no precision is lost at small w.
    """
    w = inflow_speed_squared(mu, r) / (c * c)
    return -w, w / (1.0 - w), 0.0 * w


# -- the homogeneous medium ---------------------------------------------------------------

def expansion_rate(z, omega_dilute):
    """H(z)/H0 for a flat, homogeneous medium.

    river: the Hubble flow v = H x in flat space; Bernoulli with zero energy
    gives H^2 = (8 pi G / 3) rho + Lambda c^2 / 3.
    elastic: h = a(t)^2 delta, v = 0; the Euler-Lagrange equation for a is
    2 a'' / a + H^2 = Lambda c^2, whose first integral is H^2 = Lambda c^2 / 3 + C / a^3.
    The constant C is not fixed by the ordinary matter present.
    capillary: N is homogeneous, the gradient energy vanishes, and the
    constraint fixes C to the ordinary matter density.
    In all three, flat space is a declared choice (no large-scale incompatibility).
    """
    z = np.asarray(z, dtype=float)
    return np.sqrt(omega_dilute * (1.0 + z) ** 3 + (1.0 - omega_dilute))


def dilute_density(ctx):
    return ctx.params["Omega_b"] if law(ctx) == "capillary" else ctx.params["Omega_m"]


# -- weak fields around galaxies ------------------------------------------------------------

def capillary_response(g_bar, a0, response):
    """Centripetal acceleration where ordinary matter alone would give g_bar.

    Static weak field, N = 1 + Phi / c^2.  The energy stored in the gradient
    g = |grad Phi| is (a0^2 / 8 pi G) F(g^2 / a0^2), and varying Phi gives
        div( mu(g / a0) grad Phi ) = 4 pi G rho,      mu = F'.
    Where the field is curl-free along the baryonic one (exactly in spherical
    symmetry; to about ten per cent in discs) this is  mu(g / a0) g = g_bar.

    Both candidate functions give g -> g_bar for g_bar >> a0 and
    g -> sqrt(g_bar a0) for g_bar << a0.  They differ in how fast the correction
    dies at high acceleration, which is what the solar system measures:

    simple     mu(x) = x / (1 + x):  g = g_bar + a0 + ...    (a constant extra pull)
    screened   g = g_bar / (1 - exp(-sqrt(g_bar / a0))):      (dies faster than any power)
    """
    g_bar = np.asarray(g_bar, dtype=float)
    if response == "simple":
        return 0.5 * (g_bar + np.sqrt(g_bar * g_bar + 4.0 * g_bar * a0))
    return g_bar / -np.expm1(-np.sqrt(g_bar / a0))


def capillary_excess(g_bar, a0, response):
    """g - g_bar, computed without cancellation where it is tiny."""
    g_bar = np.asarray(g_bar, dtype=float)
    if response == "simple":
        root = np.sqrt(g_bar * g_bar + 4.0 * g_bar * a0)
        return 2.0 * g_bar * a0 / (g_bar + root)              # = (root - g_bar) / 2
    decay = np.exp(-np.sqrt(g_bar / a0))
    return g_bar * decay / (1.0 - decay)
