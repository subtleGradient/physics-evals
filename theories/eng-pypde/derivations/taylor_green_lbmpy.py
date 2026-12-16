#!/usr/bin/env python3
"""Check that the installed lattice-Boltzmann code runs and is right: decay of a Taylor-Green vortex.

Not part of any row.  lbmpy (with pystencils) generates and compiles its kernels with gcc and runs a
periodic 64 x 64 D2Q9 single-relaxation-time simulation of an array of counter-rotating vortices.  In a
viscous fluid of kinematic viscosity nu the kinetic energy of this flow decays as exp(-4 nu k^2 t);
the simulated ratio after 400 steps is printed beside that.

    .venv-eng/bin/python theories/eng-pypde/derivations/taylor_green_lbmpy.py

Run of 2026-12-16 UTC: energy ratio 0.5243 simulated, 0.5259 expected (0.3 % apart), 7 s with compilation.
"""
import time

import numpy as np
from lbmpy.enums import Method, Stencil
from lbmpy.scenarios import create_fully_periodic_flow
from lbmpy.stencils import LBStencil

POINTS = 64
RELAXATION_RATE = 1.6          # lattice units; viscosity = (1 / rate - 1/2) / 3
SPEED = 0.01                   # lattice units, far below the lattice speed of sound (0.577)
STEPS = 400


def main():
    started = time.time()
    x, y = np.meshgrid(np.arange(POINTS) + 0.5, np.arange(POINTS) + 0.5, indexing="ij")
    k = 2.0 * np.pi / POINTS
    velocity = np.zeros((POINTS, POINTS, 2))
    velocity[..., 0] = SPEED * np.cos(k * x) * np.sin(k * y)
    velocity[..., 1] = -SPEED * np.sin(k * x) * np.cos(k * y)
    scenario = create_fully_periodic_flow(initial_velocity=velocity, relaxation_rate=RELAXATION_RATE,
                                          stencil=LBStencil(Stencil.D2Q9), method=Method.SRT)
    before = np.sum(scenario.velocity[:, :] ** 2)
    scenario.run(STEPS)
    after = np.sum(scenario.velocity[:, :] ** 2)
    viscosity = (1.0 / RELAXATION_RATE - 0.5) / 3.0
    print(f"kinetic energy ratio after {STEPS} steps: {after / before:.4f} simulated, "
          f"{np.exp(-4.0 * viscosity * k * k * STEPS):.4f} expected ({time.time() - started:.0f} s)")


if __name__ == "__main__":
    main()
