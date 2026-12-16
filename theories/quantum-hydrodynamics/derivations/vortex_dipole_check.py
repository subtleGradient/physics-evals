#!/usr/bin/env python3
"""Check the closed forms in theories/status-quo/modules/quantumfluids.py against the equations of motion.

    python3 theories/quantum-hydrodynamics/derivations/vortex_dipole_check.py

Works in units R = 1, Omega_0 = 1; g = b Phi_R / Omega_0 is the only number left.  For several g it
(1) finds the rest point of the pair by bisection on the velocity and compares with 2 sqrt(u),
(2) builds the 4x4 Jacobian of the real equations of motion there by central differences and compares
    its eigenvalues with {0, 0, +-i w}, w = sqrt(2) (1 + g/4)^(3/2).
It uses no data and fits nothing.
"""
import numpy as np


def velocity(state, g):
    """d/dt of (x1, y1, x2, y2) for charges (+1, -1); R = 1, Omega_0 = 1, Phi(r) = (g/b)/r^2."""
    z = np.array([state[0] + 1j * state[1], state[2] + 1j * state[3]])
    charge = np.array([1.0, -1.0])
    out = []
    for k in (0, 1):
        j = 1 - k
        drift = 1j * charge[k] * z[k] / (1.0 - abs(z[k]) ** 2)
        advect = 1j * 0.5 * g * charge[j] * (z[k] - z[j]) / abs(z[k] - z[j]) ** 2
        out.append(drift + advect)
    return np.array([out[0].real, out[0].imag, out[1].real, out[1].imag])


def main():
    worst = 0.0
    for g in (0.05, 0.1476, 0.1993, 0.2955, 0.6, 1.5):
        lo, hi = 1e-6, 1.0 - 1e-6
        for _ in range(200):                       # bisection on the y-velocity of vortex 1 at (x, 0), (-x, 0)
            mid = 0.5 * (lo + hi)
            if velocity([mid, 0.0, -mid, 0.0], g)[1] < 0:
                lo = mid
            else:
                hi = mid
        x = 0.5 * (lo + hi)
        closed_separation = 2.0 * np.sqrt((g / 4.0) / (1.0 + g / 4.0))
        rest = np.array([x, 0.0, -x, 0.0])
        step = 1e-6
        jacobian = np.zeros((4, 4))
        for column in range(4):
            shift = np.zeros(4)
            shift[column] = step
            jacobian[:, column] = (velocity(rest + shift, g) - velocity(rest - shift, g)) / (2.0 * step)
        eigenvalues = np.linalg.eigvals(jacobian)
        numeric = max(abs(eigenvalues.imag))
        closed_frequency = np.sqrt(2.0) * (1.0 + g / 4.0) ** 1.5
        print(f"g = {g:6.4f}: separation {2 * x:.6f} (closed form {closed_separation:.6f}); "
              f"frequency {numeric:.6f} (closed form {closed_frequency:.6f}); "
              f"largest real part {max(abs(eigenvalues.real)):.1e}; smallest |eigenvalue| {min(abs(eigenvalues)):.1e}")
        worst = max(worst, abs(2 * x - closed_separation), abs(numeric - closed_frequency))
    print("largest difference:", worst)
    assert worst < 1e-5


if __name__ == "__main__":
    main()
