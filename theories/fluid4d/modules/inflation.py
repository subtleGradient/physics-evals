"""P7: the next gradient order of the medium's action, l^2 R^2, and its one scalar mode (Starobinsky 1980).

Shared by the cosmology module (the primordial spectrum) and the gravity module (the short-range law): one
length l fixes both.  No observable is registered here.

The term makes the early universe inflate.  On its potential V0 (1 - 1/x)^2, x = exp(sqrt(2/3) phi), the
fluctuations that leave the horizon at the field value x have, to first order in slow roll,

    epsilon = 4 / (3 (x - 1)^2),    eta = -4 (x - 2) / (3 (x - 1)^2),
    n_s = 1 - 6 epsilon + 2 eta,    r = 16 epsilon,

so the tilt and the tensor amplitude follow from the number N of e-folds between that moment and the end of
inflation; to leading order n_s = 1 - 2/N and r = 12/N^2.  (These formulas are machine-checked in
derivations/lean.  Second-order terms, a few parts in 1e4 of the tilt, are not included.)

The relation between x and N is taken from the exact homogeneous solution, integrated here, not from the
slow-roll formula N = (3/4)[(x - ln x) - (x_end - ln x_end)] that versions up to 0.4 used: that formula counts
1.4 to 1.5 e-folds too few to the true end of inflation and overstates the energy density there by a factor
1.8 (derivations/09_efolds_check.py), which together put the tilt 0.001 too high.

N is computed, not typed (version 0.5).  A scale k leaves the horizon when k = a H; from then to the end of
inflation (epsilon = 1) the medium expands by e^N; afterwards the breathing mode oscillates (pressureless on
average) until its energy has become heat at some density rho_reh, and from then on entropy is conserved down
to the black body of today:

    a_exit = k / H_k,            H_k^2 = 8 pi^2 epsilon_k A_s                 (reduced Planck units; A_s measured)
    a_end  = a_reh (rho_reh / rho_end)^(1/3),       rho_end from the exact solution
    a_reh  = (g_today / g_reh)^(1/3) T_today / T_reh,   rho_reh = (pi^2 / 30) g_reh T_reh^4
    N = ln(a_end / a_exit),       solved together with the exact solution's x(N) and epsilon(N).

The one thing the model cannot compute is rho_reh: the breathing mode decays into matter only through the
metric (P4), at a rate that depends on which fields exist, and the model does not say which.  Two bounds are
certain: reheating is not faster than instantaneous (rho_reh = rho_end), and it is over before the
neutron-to-proton ratio freezes, at a temperature of the order of their mass difference.  N is answered as the
middle of that bracket, and the half-width of the bracket is the stated uncertainty; nothing else is in it.
The count of relativistic species is the photons, electrons and neutrinos (N_eff) that the borrowed background
already uses; a hundred more species at reheating would lower N by 0.2.
"""
import functools
import math

import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import brentq

ROOT = math.sqrt(2 / 3)


def potential_shape(x):
    return (1 - 1 / x) ** 2


@functools.lru_cache(maxsize=None)
def background():
    """The exact homogeneous solution in units V0 = 1, from deep on the plateau to the end of inflation.

    Time is counted in e-folds; the state is (phi, dphi/dN); epsilon = (dphi/dN)^2 / 2 exactly, and inflation
    ends where it reaches 1.  Returns arrays ordered by e-folds to the end: that number, x, epsilon, H^2;
    and the energy density at the end."""
    def hubble_squared(phi, velocity):
        return potential_shape(math.exp(ROOT * phi)) / (3 - velocity ** 2 / 2)

    def slope(phi):
        return 2 * ROOT * math.exp(-ROOT * phi) * (1 - math.exp(-ROOT * phi))

    def rhs(n, state):
        phi, velocity = state
        return [velocity, -(3 - velocity ** 2 / 2) * velocity - slope(phi) / hubble_squared(phi, velocity)]

    def end(n, state):
        return state[1] ** 2 / 2 - 1

    end.terminal = True
    start = math.log(400) / ROOT                                    # some 300 e-folds before the end
    velocity = -slope(start) / potential_shape(math.exp(ROOT * start))      # on the slow-roll attractor
    solution = solve_ivp(rhs, [0, 1000], [start, velocity], events=end, dense_output=True, rtol=1e-10, atol=1e-12)
    total = solution.t[-1]
    elapsed = np.linspace(total, 0, 20000)
    phi, velocity = solution.sol(elapsed)
    hubble = potential_shape(np.exp(ROOT * phi)) / (3 - velocity ** 2 / 2)
    return total - elapsed, np.exp(ROOT * phi), velocity ** 2 / 2, hubble, 3 * hubble[0]


def at(efolds_to_end):
    """(x, epsilon, H^2 in units V0 = 1) of the exact solution that many e-folds before the end."""
    to_end, x, epsilon, hubble, _ = background()
    return tuple(float(np.interp(efolds_to_end, to_end, column)) for column in (x, epsilon, hubble))


def tilt_and_tensor_ratio(efolds_to_end):
    x = at(efolds_to_end)[0]
    epsilon = 4 / (3 * (x - 1) ** 2)
    eta = -4 * (x - 2) / (3 * (x - 1) ** 2)
    return {"n_s": 1 - 6 * epsilon + 2 * eta, "r": 16 * epsilon}


def planck_energy(ctx):
    """Reduced Planck energy, joule."""
    constants = ctx.constants
    return math.sqrt(constants["hbar"] * constants["c"] ** 5 / (8 * math.pi * constants["G"]))


def hubble_squared_at_exit(ctx, n):
    """H^2 (reduced Planck units) when a scale left the horizon n e-folds before the end, from the measured amplitude."""
    return 8 * math.pi ** 2 * ctx.parameters["scalar_amplitude_1e9"] / 1e9 * at(n)[1]


def plateau(ctx, n):
    """V0, the height of the potential's plateau (reduced Planck units); it fixes the length l of P7."""
    return hubble_squared_at_exit(ctx, n) / at(n)[2]


def efolds(ctx, k_per_mpc, instant):
    """N for the scale k, for instantaneous reheating or for the latest reheating nucleosynthesis allows."""
    constants, mega = ctx.constants, 1e6
    planck = planck_energy(ctx)
    k = constants["hbar"] * constants["c"] * k_per_mpc / (mega * constants["pc"]) / planck
    temperature_today = constants["k_B"] * constants["T_cmb"] / planck
    freeze_out = (constants["m_n"] - constants["m_p"]) * constants["c"] ** 2 / planck
    neutrinos = ctx.parameters["N_eff"]
    g_today = 2 + 7 / 8 * 2 * neutrinos * 4 / 11              # entropy: photons, and neutrinos colder by (4/11)^(1/3)
    g_early = 2 + 7 / 8 * (4 + 2 * neutrinos)                 # photons, electrons and positrons, neutrinos

    def mismatch(n):
        density_end = plateau(ctx, n) * background()[4]
        density_heat = density_end if instant else math.pi ** 2 / 30 * g_early * freeze_out ** 4
        temperature_heat = (30 * density_heat / (math.pi ** 2 * g_early)) ** (1 / 4)
        a_heat = (g_today / g_early) ** (1 / 3) * temperature_today / temperature_heat
        a_end = a_heat * (density_heat / density_end) ** (1 / 3)
        return n - math.log(a_end * math.sqrt(hubble_squared_at_exit(ctx, n)) / k)

    return brentq(mismatch, 20, 90)


def efolds_bracket(ctx, k_per_mpc):
    """(latest reheating, instantaneous reheating)."""
    return tuple(efolds(ctx, k_per_mpc, instant) for instant in (False, True))


def breathing_mode_range_m(ctx, k_per_mpc):
    """hbar / (M c) of the scalar mode of P7, metres.  On the plateau V0 = (3/4) M^2 in reduced Planck units
    (the R^2 term written as R^2 / 6 M^2), and V0 follows from the measured amplitude at the scale k."""
    latest, earliest = efolds_bracket(ctx, k_per_mpc)
    mass = math.sqrt(4 * plateau(ctx, (latest + earliest) / 2) / 3)
    return ctx.constants["hbar"] * ctx.constants["c"] / (mass * planck_energy(ctx))
