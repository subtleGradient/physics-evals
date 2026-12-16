"""An atom whose electrons do not repel each other, and what a gas of such atoms does to light.

Each electron moves in the field of the bare nucleus of charge Z, in the hydrogen-like ground state
(two electrons fit, with opposite spins).  This is the zeroth order of perturbation theory in the
electrons' repulsion.  The polarizability is then the sum of two hydrogen-like ones,

    alpha(w) = 2 x alpha_H(w / Z^2) / Z^4        (atomic units; static value 2 x 4.5 / Z^4),

and the hydrogen-like dynamic polarizability is computed here from the Kramers-Heisenberg sum over the
p states, bound and continuum, represented by diagonalizing the one-electron Hamiltonian in the basis
r^(k+1) exp(-r) cos(theta), k = 0..15 (all integrals are factorials).  Check: the static value comes out
4.5 for hydrogen.  The index follows from the Lorentz-Lorenz relation, which at gas density is
n - 1 = 2 pi N a0^3 alpha to a part in 10^5.
"""
import math

import numpy as np

from pe_theory import Abstain, observable

BASIS = 16
ZETA = 1.0


def hydrogen_p_states(charge=1.0):
    """(excitation energies from 1s, dipole matrix elements <1s| z |p>) in the basis, atomic units."""
    def integral(power, exponent):           # integral of r^power exp(-exponent r) dr
        return math.factorial(power) / exponent ** (power + 1)
    size = BASIS
    overlap = np.zeros((size, size)); hamiltonian = np.zeros((size, size)); dipole = np.zeros(size)
    for a in range(size):
        for b in range(size):
            # u_a = r^(a+2) exp(-zeta r);  u_a' = ((a+2) r^(a+1) - zeta r^(a+2)) exp(-zeta r)
            overlap[a, b] = integral(a + b + 4, 2 * ZETA)
            kinetic = 0.5 * ((a + 2) * (b + 2) * integral(a + b + 2, 2 * ZETA)
                             - ZETA * (a + b + 4) * integral(a + b + 3, 2 * ZETA)
                             + ZETA ** 2 * integral(a + b + 4, 2 * ZETA))
            centrifugal = 1.0 * integral(a + b + 2, 2 * ZETA)          # l (l + 1) / 2 = 1 for p states
            hamiltonian[a, b] = kinetic + centrifugal - charge * integral(a + b + 3, 2 * ZETA)
        dipole[a] = 2.0 * charge ** 1.5 / math.sqrt(3.0) * integral(a + 4, charge + ZETA)
    scale = np.sqrt(np.diag(overlap))
    overlap, hamiltonian, dipole = overlap / np.outer(scale, scale), hamiltonian / np.outer(scale, scale), dipole / scale
    s, u = np.linalg.eigh(overlap)
    keep = s > 1.0e-12 * s.max()
    x = u[:, keep] / np.sqrt(s[keep])
    energies, y = np.linalg.eigh(x.T @ hamiltonian @ x)
    return energies + 0.5 * charge ** 2, dipole @ (x @ y)


_GAPS, _DIPOLES = hydrogen_p_states()


def hydrogen_polarizability(frequency_au):
    return float(np.sum(2.0 * _GAPS * _DIPOLES ** 2 / (_GAPS ** 2 - frequency_au ** 2)))


@observable("gas.refractivity")
def gas_refractivity(inputs, ctx):
    charge, electrons = float(inputs["nuclear_charge"]), int(inputs["electrons_per_atom"])
    if electrons not in (1, 2):
        raise Abstain("out of scope: only the ground shell (one or two electrons) is worked out here")
    bohr, fine = ctx.constants["a_0"], ctx.constants["alpha"]
    density = float(inputs["number_density_m3"])
    out = []
    for wavelength_um in np.atleast_1d(inputs["wavelength_um"]):
        frequency = 2.0 * math.pi * bohr / (fine * wavelength_um * 1.0e-6)             # hartree
        if frequency / charge ** 2 >= 0.95 * _GAPS.min():
            raise Abstain("the wavelength is at or beyond the atom's first resonance")
        alpha = electrons * hydrogen_polarizability(frequency / charge ** 2) / charge ** 4
        loading = (4.0 * math.pi / 3.0) * density * bohr ** 3 * alpha
        out.append(math.sqrt((1.0 + 2.0 * loading) / (1.0 - loading)) - 1.0)
    return {"refractivity": out}
