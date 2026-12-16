"""How good was the slow-roll count of e-folds?  Not used by any module; not scored.

    python3 theories/fluid4d/derivations/09_efolds_check.py

Up to its first form in version 0.5 the module took (a) N(x) = (3/4)[(x - ln x) - (x_end - ln x_end)] with x_end where the slow-roll epsilon is 1,
(b) the energy density at the end as (3/2) V(x_end), and (c) the Hubble rate at horizon exit as sqrt(V/3).
This script integrates the exact equations of a scalar field in the potential V0 (1 - exp(-sqrt(2/3) phi))^2
(reduced Planck units, V0 = 1: the amplitude only sets the scale) from deep in slow roll to the true end of
inflation (where the kinetic energy equals V, i.e. the exact epsilon_H = 1), and compares.

What matters for the answer is where on the potential a given scale left the horizon.  The script prints how
many e-folds too early the approximations (a) to (c) put that point.  Too early means a tilt too close to 1,
by about 2 / N^2 per e-fold: 0.001 for the 1.3 e-folds found.  modules/inflation.py now integrates the exact
solution itself (the same equations as below), so this script is the record of why.
"""
import math

import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import brentq

ROOT = math.sqrt(2.0 / 3.0)


def potential(phi):
    return (1.0 - math.exp(-ROOT * phi)) ** 2


def slope(phi):
    return 2.0 * ROOT * math.exp(-ROOT * phi) * (1.0 - math.exp(-ROOT * phi))


def exact(phi_start):
    """Integrate in e-folds: state (phi, dphi/dN).  Returns (N to the end, rho_end, H at the start)."""
    def hubble_squared(phi, velocity):
        return potential(phi) / (3.0 - 0.5 * velocity ** 2)

    def rhs(n, state):
        phi, velocity = state
        h2 = hubble_squared(phi, velocity)
        epsilon = 0.5 * velocity ** 2
        return [velocity, -(3.0 - epsilon) * velocity - slope(phi) / h2]

    def end(n, state):
        return 0.5 * state[1] ** 2 - 1.0            # epsilon_H = 1

    end.terminal = True
    start_velocity = -slope(phi_start) / potential(phi_start)          # slow-roll attractor
    solution = solve_ivp(rhs, [0.0, 200.0], [phi_start, start_velocity], events=end, rtol=1e-10, atol=1e-12)
    phi_end, velocity_end = solution.y[0][-1], solution.y[1][-1]
    h2_end = hubble_squared(phi_end, velocity_end)
    return solution.t[-1], 3.0 * h2_end, math.sqrt(hubble_squared(phi_start, start_velocity))


def slow_roll(phi_start):
    x, x_end = math.exp(ROOT * phi_start), 1.0 + 2.0 / math.sqrt(3.0)
    n = 0.75 * ((x - math.log(x)) - (x_end - math.log(x_end)))
    return n, 1.5 * (1.0 - 1.0 / x_end) ** 2, math.sqrt(potential(phi_start) / 3.0)


print("   N slow-roll   N exact   rho_end slow-roll / exact   H_exit slow-roll / exact   exit point put too early by")
for target in (40.0, 50.0, 60.0):
    x_end = 1.0 + 2.0 / math.sqrt(3.0)
    x = brentq(lambda value: 0.75 * ((value - math.log(value)) - (x_end - math.log(x_end))) - target, x_end, 400.0)
    phi = math.log(x) / ROOT
    n_slow, rho_slow, h_slow = slow_roll(phi)
    n_exact, rho_exact, h_exact = exact(phi)
    # The matching is N = ln(a_end H_exit / k), with a_end ~ rho_end^(-1/4) for instantaneous reheating and
    # ~ rho_end^(-1/3) for late reheating.  The approximate right-hand side is smaller by the logarithm of the
    # density ratio; the approximate left-hand side labels the same field value with fewer e-folds.
    shift_instant = (n_exact - n_slow) + math.log(h_slow / h_exact) - 0.25 * math.log(rho_slow / rho_exact)
    shift_late = (n_exact - n_slow) + math.log(h_slow / h_exact) - math.log(rho_slow / rho_exact) / 3.0
    print(f"   {n_slow:9.2f} {n_exact:9.2f} {rho_slow / rho_exact:16.3f} {h_slow / h_exact:24.5f}"
          f"          instant {shift_instant:+.2f}, late {shift_late:+.2f} e-folds")
print("   (for comparison: the bracket of reheating histories is +-7.1 e-folds wide)")
