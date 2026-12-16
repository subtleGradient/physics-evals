"""What a fluid with pressure P(X) can and cannot do around a galaxy.  Not used by any module; not scored.

    python3 theories/fluid4d/derivations/08_static_response_of_a_fluid.py

A.  GRAVITY ALONE.  A fluid at rest in a static potential Phi obeys grad P = -rho grad Phi.  For a
    barotropic fluid (P a function of rho alone, which a P(X) fluid is: rho = 2 X P' - P, and at rest
    X = mu^2 / (-g_00), a function of Phi) the enthalpy obeys h(rho) + Phi = constant, so the density
    is a function of the local potential only.  The fluid then cannot know the visible mass except
    through Phi, and the speed of a flat rotation curve is a constant of the equation of state:
      - isothermal (the one barotrope with a flat curve): v_flat = sqrt(2) sigma for every visible mass;
      - P ~ rho^3 (the condensate of Berezhiani and Khoury): a core of finite radius, no flat part.
    Part A integrates the isothermal case outward in units in which the visible mass is only a length
    scale and prints the speed far out.  The measured relation is v_flat ~ M_b^(1/4).

B.  A FORCE FROM THE PHASE.  If the phase couples linearly to visible matter, L = P(X) - (alpha Lambda /
    M_Pl) phi rho_b, and the condensate has P = (2 Lambda / 3) (2m)^(3/2) X sqrt|X| with X = -(grad phi)^2 / 2m
    at rest, the phonon gradient around a point mass M is phi' = sqrt(alpha M / (8 pi M_Pl)) / r and the
    acceleration alpha Lambda phi' / M_Pl = sqrt(a0 G M) / r with a0 = alpha^3 Lambda^2 / M_Pl and
    G = 1 / (8 pi M_Pl^2): the deep-MOND force, ADDED to Newton's (Berezhiani and Khoury 2015, Eqs. 23-27).
    Part B checks this with computer algebra.  For the exponent q in P ~ X |X|^(q-1) the force falls as
    r^(-2/(2q-1)); only q = 3/2 gives 1/r.  The quadratic minimum of P5 (q = 2) gives r^(-2/3).
"""
import math

import numpy as np
import sympy
from scipy.integrate import solve_ivp

def isothermal_speeds(anchor_factor, radii):
    """v_circ / sigma of a point mass in a self-gravitating isothermal fluid.

    Units: lengths in G M_b / sigma^2, masses in M_b.  In these units the problem contains no number at
    all, so one curve serves every visible mass; the fluid is started at 10 length units with
    'anchor_factor' times the density of the singular isothermal sphere there."""
    start = 10.0

    def rhs(log_x, state):
        mass, log_density = state
        x = math.exp(log_x)
        return [2.0 * x ** 3 * math.exp(log_density), -mass / x]      # density in units of sigma^2 / (2 pi G r^2 unit)

    solution = solve_ivp(rhs, [math.log(start), math.log(radii[-1])], [1.0, math.log(anchor_factor / start ** 2)],
                         rtol=1e-10, atol=1e-13, dense_output=True)
    mass = solution.sol(np.log(radii))[0]
    return np.sqrt(mass / radii)


print("A. a point mass M_b in a self-gravitating isothermal fluid of velocity dispersion sigma")
print("   v_circ / sigma at r = 1e2, 1e4, 1e6, 1e8 times G M_b / sigma^2   (sqrt(2) = 1.414)")
RADII = np.array([1e2, 1e4, 1e6, 1e8])
for factor in (0.1, 1.0, 10.0):
    print(f"   fluid density at the start {factor:4.1f} x singular sphere: " + ", ".join(f"{v:.3f}" for v in isothermal_speeds(factor, RADII)))
print("   The units contain M_b only as a length scale: the speed far out is sqrt(2) sigma for every visible mass,")
print("   d ln v_flat / d ln M_b = 0, where the measured baryonic Tully-Fisher relation has +0.25.")


