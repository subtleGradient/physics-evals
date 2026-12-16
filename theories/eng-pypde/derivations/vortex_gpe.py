#!/usr/bin/env python3
"""Worked example: the flow round a quantized vortex in a superfluid, integrated with py-pde.

Not part of the row (nothing on the board asks for it); it shows that an installed PDE code can hold a
superfluid flow round a vortex, and what comes out.  Run with the engineering virtualenv:

    .venv-eng/bin/python theories/eng-pypde/derivations/vortex_gpe.py

Model: the Gross-Pitaevskii equation in two dimensions, in units of the healing length xi = hbar /
sqrt(m g n0), the bulk density n0 and the time hbar / (g n0):

    i dpsi/dt = -(1/2) laplace(psi) + (|psi|^2 - 1) psi

Method: start from a uniform condensate with the phase of one vortex imprinted (psi = tanh(r) e^{i phi}),
and relax in imaginary time (dpsi/dtau = +(1/2) laplace(psi) - (|psi|^2 - 1) psi), which removes sound and
leaves the stationary vortex.  The box has walls where the normal derivative vanishes.

Read off: the circulation of the velocity field v = Im(conj(psi) grad psi) / |psi|^2 round circles of
several radii (in units of hbar/m; a quantized vortex has exactly 2 pi), the radius at which the density
reaches half the bulk value, and the density at r = 1 and 2 healing lengths.
"""
import sys
import time
import warnings

import numpy as np

sys.modules.setdefault("mpi4py", None)
from pde import PDE, CartesianGrid, ScalarField   # noqa: E402

HALF_WIDTH = 12.0     # healing lengths
POINTS = 96
TAU = 12.0            # imaginary time, units of hbar / (g n0)


def main():
    started = time.time()
    grid = CartesianGrid([[-HALF_WIDTH, HALF_WIDTH]] * 2, [POINTS, POINTS], periodic=False)
    x, y = grid.cell_coords[..., 0], grid.cell_coords[..., 1]
    r, phi = np.hypot(x, y), np.arctan2(y, x)
    start = ScalarField(grid, np.tanh(r) * np.exp(1j * phi), dtype=complex)
    equation = PDE({"psi": "0.5 * laplace(psi) - (psi * conjugate(psi) - 1) * psi"}, bc={"derivative": 0})
    spacing = 2.0 * HALF_WIDTH / POINTS
    with warnings.catch_warnings():
        warnings.simplefilter("ignore")
        end = equation.solve(start, t_range=TAU, dt=0.1 * spacing ** 2, solver="runge-kutta", adaptive=False,
                             backend="numpy", tracker=None)
    psi = end.data
    density = np.abs(psi) ** 2
    gradient_x, gradient_y = np.gradient(psi, spacing, spacing)
    velocity_x = np.imag(np.conj(psi) * gradient_x) / np.maximum(density, 1e-12)
    velocity_y = np.imag(np.conj(psi) * gradient_y) / np.maximum(density, 1e-12)

    from scipy.interpolate import RegularGridInterpolator
    axis = grid.axes_coords[0]
    sample = {name: RegularGridInterpolator((axis, axis), field) for name, field in
              (("vx", velocity_x), ("vy", velocity_y), ("n", density))}
    print(f"grid {POINTS} x {POINTS}, spacing {spacing:.3f} xi, imaginary time {TAU}, {time.time() - started:.0f} s")
    angles = np.linspace(0.0, 2.0 * np.pi, 721)[:-1]
    for radius in (2.0, 4.0, 6.0, 8.0):
        points = np.stack([radius * np.cos(angles), radius * np.sin(angles)], axis=1)
        tangential = -sample["vx"](points) * np.sin(angles) + sample["vy"](points) * np.cos(angles)
        circulation = tangential.mean() * 2.0 * np.pi * radius
        print(f"  circulation at r = {radius:3.1f} xi: {circulation / (2.0 * np.pi):.4f} x 2 pi hbar/m;"
              f"  speed x r = {tangential.mean() * radius:.4f} hbar/m;  density {sample['n'](points).mean():.4f} n0")
    radii = np.linspace(0.05, 6.0, 1200)
    profile = np.array([sample["n"](np.stack([rr * np.cos(angles[::30]), rr * np.sin(angles[::30])], axis=1)).mean() for rr in radii])
    half = radii[np.argmax(profile >= 0.5)]
    print(f"  density reaches half the bulk value at r = {half:.2f} xi; density at r = 1, 2 xi: "
          f"{profile[np.argmin(abs(radii - 1.0))]:.3f}, {profile[np.argmin(abs(radii - 2.0))]:.3f} n0")


if __name__ == "__main__":
    main()
