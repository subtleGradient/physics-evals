"""Two-electron atoms: a Hylleraas variational calculation, run here.

Non-relativistic Hamiltonian of two electrons and a nucleus of charge Z, in the
coordinates s = r1 + r2, t = r1 - r2, u = r12 of Hylleraas (1929).  Trial function

    psi = exp(-k s / 2) * sum c_lmn (k s)^l (k t)^(2m) (k u)^n,     l + 2m + n <= OMEGA

(95 terms for OMEGA = 8).  All integrals are elementary:

    int_0^inf ds s^a e^-s int_0^s du u^b int_0^u dt t^c = (a + b + c + 2)! / ((c + 1)(b + c + 2)),

the matrices are assembled in exact rational arithmetic, the linear coefficients come
from the generalized eigenvalue problem and the scale k from minimizing the energy.
For helium this gives E = -2.90372431 hartree (the converged value is -2.90372438).

Nuclear motion: energies scale with the reduced mass, and the mass-polarization term
(mu/M) <p1.p2> is added in first order with the same wave function.

Level of approximation, stated: no relativistic and no radiative corrections.  In the
ionization energy they largely cancel between the atom and the ion; what is left is
about 1e-5 of the ionization energy for helium and grows with Z.  The stated
uncertainty is an estimate made without knowing the answer: the one-electron
relativistic and radiative shift of the ion (computed in atomic.py) times the excess
of the atom's electron density at the nucleus over the ion's, which the wave
function gives.
"""
import math
from fractions import Fraction
from functools import lru_cache

import numpy as np
from pe_theory import Abstain
from scipy.linalg import eigh
from scipy.optimize import minimize_scalar

OMEGA = 8
_CACHE = {}


@lru_cache(maxsize=None)
def _integral(a, b, c):
    return Fraction(math.factorial(a + b + c + 2), (c + 1) * (b + c + 2))


def _integrate(polynomial):
    """Polynomials are {(power of s, power of t, power of u): coefficient}; e^-s is implied."""
    return sum(value * _integral(a, b, c) for (a, c, b), value in polynomial.items() if value)


def _product(p, q):
    result = {}
    for (a1, c1, b1), v1 in p.items():
        for (a2, c2, b2), v2 in q.items():
            key = (a1 + a2, c1 + c2, b1 + b2)
            result[key] = result.get(key, 0) + v1 * v2
    return result


def _sum(*polynomials):
    result = {}
    for polynomial in polynomials:
        for key, value in polynomial.items():
            result[key] = result.get(key, 0) + value
    return result


def _scaled(polynomial, factor):
    return {key: factor * value for key, value in polynomial.items()}


def _derivatives(l, m, n):
    """d/ds, d/dt, d/du of s^l t^m u^n e^(-s/2), as polynomials times e^(-s/2)."""
    d_s = {(l, m, n): Fraction(-1, 2)}
    if l:
        d_s[(l - 1, m, n)] = Fraction(l)
    d_t = {(l, m - 1, n): Fraction(m)} if m else {}
    d_u = {(l, m, n - 1): Fraction(n)} if n else {}
    return d_s, d_t, d_u


def _matrices():
    """Overlap, potential (nuclear and electron-electron parts), kinetic and p1.p2 matrices at k = 1."""
    if "matrices" in _CACHE:
        return _CACHE["matrices"]
    basis = [(l, 2 * m, n) for l in range(OMEGA + 1) for m in range(OMEGA // 2 + 1) for n in range(OMEGA + 1)
             if l + 2 * m + n <= OMEGA]
    size = len(basis)
    weight = {(2, 0, 1): 1, (0, 2, 1): -1}                          # u (s^2 - t^2)
    nuclear = {(1, 0, 1): 4}                                         # 4 s u        (times Z)
    repulsion = {(2, 0, 0): 1, (0, 2, 0): -1}                        # s^2 - t^2
    cross_su = {(1, 0, 2): 1, (1, 2, 0): -1}                         # s (u^2 - t^2)
    cross_tu = {(2, 1, 0): 1, (0, 1, 2): -1}                         # t (s^2 - u^2)
    pp_diag = {(2, 0, 1): 1, (0, 2, 1): 1, (0, 0, 3): -2}            # u (s^2 + t^2 - 2 u^2)
    derivative = [_derivatives(*function) for function in basis]
    names = ("overlap", "nuclear", "repulsion", "kinetic", "p1p2", "density_nucleus")
    out = {name: np.zeros((size, size)) for name in names}
    for i in range(size):
        s_i, t_i, u_i = derivative[i]
        for j in range(i, size):
            s_j, t_j, u_j = derivative[j]
            square = {tuple(x + y for x, y in zip(basis[i], basis[j])): 1}
            ss, tt, uu = _product(s_i, s_j), _product(t_i, t_j), _product(u_i, u_j)
            su = _sum(_product(s_i, u_j), _product(u_i, s_j))
            tu = _sum(_product(t_i, u_j), _product(u_i, t_j))
            values = {
                "overlap": _integrate(_product(square, weight)),
                "nuclear": _integrate(_product(square, nuclear)),
                "repulsion": _integrate(_product(square, repulsion)),
                # (1/2)(|grad_1 psi|^2 + |grad_2 psi|^2) in s, t, u
                "kinetic": _integrate(_sum(_product(_sum(ss, tt, uu), weight), _product(su, cross_su), _product(tu, cross_tu))),
                # grad_1 psi . grad_2 psi in s, t, u
                "p1p2": _integrate(_sum(_product(_sum(ss, _scaled(tt, -1)), pp_diag), _scaled(_product(uu, weight), -1),
                                        _scaled(_product(su, cross_su), -1), _scaled(_product(tu, cross_tu), -1))),
                # psi^2 at r1 = 0 (s = t = u), integrated with s^2: gives <delta(r1)>
                "density_nucleus": Fraction(math.factorial(2 + sum(basis[i]) + sum(basis[j]))),
            }
            for name in names:
                out[name][i, j] = out[name][j, i] = float(values[name])
    _CACHE["matrices"] = out
    return out


def ground_state(z):
    """Energy (hartree, infinite nuclear mass), <p1.p2> and <delta(r1) + delta(r2)> (atomic units) of 1s^2 1S."""
    key = ("ground", round(z, 9))
    if key in _CACHE:
        return _CACHE[key]
    matrix = _matrices()
    norm = 1 / np.sqrt(np.diag(matrix["overlap"]))
    scale = norm[:, None] * norm[None, :]
    overlap = matrix["overlap"] * scale

    def solve(k):
        hamiltonian = (k * k * matrix["kinetic"] - k * (z * matrix["nuclear"] - matrix["repulsion"])) * scale
        energies, vectors = eigh(hamiltonian, overlap, subset_by_index=[0, 0])
        return energies[0], vectors[:, 0] * norm

    best = minimize_scalar(lambda k: solve(k)[0], bounds=(z, 4 * z), method="bounded", options={"xatol": 1e-4})
    k = best.x
    energy, vector = solve(k)
    normalization = vector @ matrix["overlap"] @ vector
    p1p2 = k * k * (vector @ matrix["p1p2"] @ vector) / normalization
    density = 2 * (2 / math.pi) * k ** 3 * (vector @ matrix["density_nucleus"] @ vector) / normalization
    _CACHE[key] = (energy, p1p2, density)
    return _CACHE[key]


def ionization_energy(inputs, ctx, one_electron_level):
    z = inputs["nuclear_charge"]
    if not (round(inputs["n"]) == 1 and round(inputs["l"]) == 0 and round(inputs["multiplicity"]) == 1):
        raise Abstain("only the 1s^2 1S ground level of two-electron atoms is implemented (excited levels need a larger basis)")
    constants = ctx.constants
    energy, p1p2, density = ground_state(z)
    nucleus_over_electron = inputs["nuclear_mass_u"] * constants["m_u"] / constants["m_e"]
    reduced = nucleus_over_electron / (1 + nucleus_over_electron)                 # mu / m_e
    atom = reduced * (energy + reduced / nucleus_over_electron * p1p2)            # hartree
    ion = -reduced * z * z / 2
    hartree_ev = 2 * constants["R_inf"] * constants["h"] * constants["c"] / constants["e"]
    value = (ion - atom) * hartree_ev

    # Truncation: relativistic and radiative shift of the ion's 1s level, times the excess of the
    # atom's electron density at the nucleus over the ion's.
    ion_inputs = dict(inputs, n=1, l=0, j=1 / 2)
    exact_ion, _ = one_electron_level(1, 0, 1 / 2, ion_inputs, constants)         # units of m_e c^2
    shift_ion = exact_ion / constants["alpha"] ** 2 - ion                         # hartree
    sigma = abs(shift_ion) * abs(density * math.pi / z ** 3 - 1) * hartree_ev
    return {"ionization_energy_ev": value}, {"sigma": {"ionization_energy_ev": sigma}}
