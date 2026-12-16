#!/usr/bin/env python3
"""Worked example: sound in the compressible flow into a sink, integrated with py-pde.

Not part of the row (nothing on the board asks for it).  It shows the building block of "river" or
"sink" models of gravity with an installed code: sound carried by a converging flow, and what the flow
equations allow such a flow to be.

Background: steady, spherically symmetric, isothermal inflow of a gas into a sink, with no body force.
Continuity and Bernoulli,

    rho v r^2 = const,        v^2 / 2 + c^2 ln(rho) = const,

give  v^2/2 - ln|v| - 2 ln(r) = 1/2  in units of the sound speed c and of the radius r* at which the
inflow becomes sonic.  For r > r* there is a subsonic branch (used here); for r < r* there is no
solution at all: a barotropic sink flow without a body force cannot be continued inside its sonic
sphere (dv/dr = 2 c^2 v / (r (v^2 - c^2)) diverges there).  That is a statement of the equations, not of
the code, and any fluid model of a horizon has to say what replaces it.

Waves: small disturbances s = rho'/rho0 and u' on that background obey

    ds/dt = -v0 ds/dr - du'/dr + (v0'/v0) u'
    du'/dt = -d(v0 u' + c^2 s)/dr

py-pde integrates these on a radial grid from 1.02 to 9 r* (Runge-Kutta, central differences).  A pulse
released at r = 1.6, where the inflow has Mach number 0.24, splits into an outgoing and an ingoing part
(the ingoing one leaves through the inner edge within half a time unit).  The script prints where the
outgoing peak is at a few times, beside the position of a ray obeying dr/dt = c + v0 (a null curve of the
acoustic metric, integrated with scipy) and beside where the pulse would be in a fluid at rest.

Run of 2026-12-16 UTC (28 s): at t = 1, 2, 3, 4 the peak is at 2.442, 3.367, 4.319, 5.296; the ray at
2.440, 3.366, 4.324, 5.298; in a fluid at rest 2.6, 3.6, 4.6, 5.6.

    .venv-eng/bin/python theories/eng-pypde/derivations/sink_sound.py
"""
import sys
import time
import warnings

import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import brentq

sys.modules.setdefault("mpi4py", None)
from pde import PDE, SphericalSymGrid, ScalarField, FieldCollection   # noqa: E402

INNER, OUTER, POINTS = 1.02, 9.0, 798          # spacing 0.01
START, WIDTH = 1.6, 0.1
TIMES = (1.0, 2.0, 3.0, 4.0)


def inflow_speed(radius):
    """|v0| / c on the subsonic branch at this radius (in units of the sonic radius)."""
    return brentq(lambda v: 0.5 * v * v - np.log(v) - 2.0 * np.log(radius) - 0.5, 1e-12, 1.0)


def inflow_gradient(radius):
    speed = -inflow_speed(radius)
    return 2.0 * speed / (radius * (speed * speed - 1.0))


def peak(radii, values, low, high):
    """Position of the largest |value| between two radii, refined with a parabola through three points."""
    window = np.where((radii > low) & (radii < high))[0]
    index = window[np.argmax(np.abs(values[window]))]
    a, b, c = np.abs(values[index - 1:index + 2])
    return radii[index] + 0.5 * (a - c) / (a - 2.0 * b + c) * (radii[1] - radii[0])


def main():
    started = time.time()
    grid = SphericalSymGrid((INNER, OUTER), POINTS)
    r = grid.axes_coords[0]
    v0 = np.array([-inflow_speed(radius) for radius in r])
    a = np.array([inflow_gradient(radius) for radius in r]) / v0          # v0'/v0
    print(f"background: Mach number {abs(v0[0]):.3f} at r = {r[0]:.2f}, {inflow_speed(START):.3f} at r = {START}, {abs(v0[-1]):.4f} at r = {r[-1]:.1f}")
    equations = PDE({"s": "-v * d_dr(s) - d_dr(u) + a * u", "u": "-d_dr(v * u + s)", "v": "0", "a": "0"},
                    bc={"derivative": 0})
    state = FieldCollection([ScalarField(grid, 1e-3 * np.exp(-0.5 * ((r - START) / WIDTH) ** 2)), ScalarField(grid, 0.0),
                             ScalarField(grid, v0), ScalarField(grid, a)])
    ray = solve_ivp(lambda t, y: [1.0 - inflow_speed(y[0])], (0.0, max(TIMES)), [START], dense_output=True, rtol=1e-10, atol=1e-12)
    spacing = r[1] - r[0]
    now = 0.0
    print("   time   outgoing peak (PDE)   ray dr/dt = c + v0   same pulse in fluid at rest")
    for moment in TIMES:
        with warnings.catch_warnings():
            warnings.simplefilter("ignore")
            state = equations.solve(state, t_range=moment - now, dt=0.1 * spacing, solver="runge-kutta", adaptive=False,
                                    backend="numpy", tracker=None)
        now = moment
        outgoing = peak(r, state[0].data, START + 0.05, OUTER - 0.5)
        print(f"  {moment:5.1f}   {outgoing:12.3f}          {ray.sol(moment)[0]:12.3f}          {START + moment:12.3f}")
    print(f"({time.time() - started:.0f} s)")


if __name__ == "__main__":
    main()
