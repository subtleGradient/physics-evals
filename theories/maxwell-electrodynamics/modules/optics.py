# Copied in turn 5 from theories/status-quo/modules/optics.py with only the answers this row gives (dielectric.condensed_dispersion_from_gas, dielectric.liquid_index_from_gas, gas.refractivity_extrapolation); the docstring is the original module's.
"""Optical constants of gases and of the condensed rare gases in the status quo (evals/matter).  Owner: pk-optics2.

Four questions, three pieces of physics.

1.  The atom's response (quantum mechanics).  An atom in a weak field E cos(wt) acquires the dipole
    alpha(w) E cos(wt), and second-order perturbation theory gives (Kramers and Heisenberg 1925; atomic units)

        alpha(w) = sum_n  2 (E_n - E_0) |<n| z_1 + z_2 + ... |0>|^2 / ((E_n - E_0)^2 - w^2),

    the sum running over the states the dipole operator connects to the ground state, continuum included.
    For helium this module COMPUTES the sum: it solves the Schroedinger equation of two electrons and a
    fixed nucleus of charge Z with Coulomb forces, variationally, in a basis of functions of the three
    distances r1, r2, r12 (Hylleraas 1929):

        ground state (1S):    (r1^i r2^j + r1^j r2^i) r12^k exp(-zs (r1 + r2)),            i + j + k <= 6
        dipole states (1P):   z1 r1^i r2^j r12^k exp(-zp (r1 + r2)) + (1 <-> 2),           i + j + k <= 5

    The P-space Hamiltonian is diagonalized in that basis; its eigenvectors are not the physical excited
    states but a discrete set that represents bound states and continuum together, which is all the sum needs
    for w below the first resonance.  Integrals: in perimetric coordinates u = -r1 + r2 + r12,
    v = r1 - r2 + r12, w = r1 + r2 - r12, each running over (0, infinity) independently, the volume element is
    r1 r2 r12 du dv dw (times a constant) and every integrand is a polynomial times exp(-a u - a v - 2 a w),
    so Gauss-Laguerre quadrature with enough points is exact.  Kinetic energy is taken in the gradient form
    (1/2) integral of grad(f).grad(g); for a function z1 f(r1, r2, r12) the average over the orientation of the
    triangle uses <(z.A)(z.B)> = A.B / 3.  Checks printed by theories/status-quo/derivations/
    helium_polarizability_check.py: ground energy -2.903723 hartree (the accepted non-relativistic value is
    -2.903724, from memory), static polarizability 1.38323 a0^3 (accepted 1.38319, from memory), oscillator
    strengths summing to 1.9998 (the Thomas-Reiche-Kuhn rule; exact value 2); and with the repulsion of the
    electrons switched off, -4.000000 hartree and 0.56250 a0^3, which are the closed-form answers.  The two exponents zs = 2.0 and
    zp = 1.6 were chosen by the variational principle (lowest energy; polarizability stationary), not by data.

    The finite mass M of the nucleus is included through the reduced mass: with m/M = m_e / (4 m_u) for
    helium-4 every length grows by (1 + m/M) and every energy shrinks by the same factor, so
    alpha(w) = (1 + m/M)^3 a0^3 alpha_au(w (1 + m/M)), which raises the answer by 4.1 parts in 10^4.  (The
    first version of this module, and the first run on the eval, left this out and stated 5 parts in 10^4
    as uncomputed; see the eval's README for both runs.)  Left out, and covered by the stated uncertainty
    of 1 part in 10^4: the mass-polarization term, relativistic and radiative corrections (together below
    1 part in 10^4, from memory), the difference between 4 m_u and the nuclear mass, and the truncation of
    the basis (3 parts in 10^5).

2.  From the atom to the medium (electromagnetism).  In a medium of N atoms per unit volume each atom is
    polarized by the macroscopic field E plus the field of the other atoms.  Lorentz's construction: cut a
    sphere, large compared with the spacing, round the atom; the matter outside it is a continuum with uniform
    polarization P, whose surface charge on the cavity gives P / (3 epsilon_0) at the centre; the atoms inside
    contribute zero for a cubic lattice and, on average, for a random arrangement.  So p = alpha (E + P / 3 eps0),
    P = N p, and with P = eps0 (n^2 - 1) E:

        (n^2 - 1) / (n^2 + 2) = N alpha / (3 epsilon_0)        (Lorentz-Lorenz; Clausius-Mossotti when static).

    In atomic units of polarizability (alpha_SI = 4 pi epsilon_0 a0^3 alpha_au) the right side is
    (4 pi / 3) N a0^3 alpha_au.

3.  The ASSUMPTION used for the liquid and the solid: condensation leaves alpha(w) of the atom unchanged, so the
    Lorentz-Lorenz function divided by the number density is the same in the gas and in the condensed phase.
    It is an approximation (in a crystal the atom's resonances become excitons at shifted energies, and
    overlapping atoms repel each other's electrons); this repository has no calculation of the electronic
    structure of a liquid or a crystal, so the approximation is what the status quo answers with here.

The gas tables given in the questions are continued to the wavelengths asked about by resonance terms,
n - 1 (or the Lorentz-Lorenz function) = A1 / (B1 - x) + A2 / (B2 - x), x = 1 / wavelength^2, the form the sum in
(1) has; positions and strengths by least squares on the table given in the question.  Two terms are the
least that can stand for a line spectrum and a continuum; the second is dropped when it does not halve the
residual.  Nothing here is fitted to a scored value.
"""
import math

import numpy as np

from pe_theory import Abstain, observable


# ---------------------------------------------------------------------------------------------------------
# 2. From polarizability to index
# ---------------------------------------------------------------------------------------------------------
def lorentz_lorenz(index):
    index = np.asarray(index, dtype=float)
    return (index ** 2 - 1.0) / (index ** 2 + 2.0)


def index_from_lorentz_lorenz(value):
    value = np.asarray(value, dtype=float)
    if np.any(value >= 1.0) or np.any(value <= -0.5):
        raise Abstain("the Lorentz-Lorenz function is outside the range where the index is real and finite")
    return np.sqrt((1.0 + 2.0 * value) / (1.0 - value))


# ---------------------------------------------------------------------------------------------------------
# 3. Continuing a measured dispersion by resonance terms
# ---------------------------------------------------------------------------------------------------------
def _poles(x, y, count):
    """Least squares of y(x) = sum_i A_i / (B_i - x) with A_i > 0 and poles beyond the data; relative residuals.
    Returns (rms relative residual, [(A, B), ...])."""
    edge = x.max()
    candidates = edge * (1.0 + np.logspace(-1.5, 2.5, 90))

    def solve(positions):
        design = np.array([1.0 / (b - x) for b in positions]).T / y[:, None]
        strengths, *_ = np.linalg.lstsq(design, np.ones_like(y), rcond=None)
        residual = design @ strengths - 1.0
        return float(np.sqrt(np.mean(residual ** 2))), strengths

    best = (np.inf, None)
    if count == 1:
        grid = [(b,) for b in candidates]
    else:
        grid = [(b1, b2) for i, b1 in enumerate(candidates) for b2 in candidates[i + 1:]]
    for positions in grid:
        rms, strengths = solve(positions)
        if np.all(strengths > 0) and rms < best[0]:
            best = (rms, positions)
    if best[1] is None:
        return np.inf, []
    # refine each position in turn on a finer local grid, three passes
    positions = list(best[1])
    step = 10.0 ** (4.0 / 89.0)
    for _ in range(3):
        for which in range(count):
            centre = positions[which] - edge
            for offset in centre * np.logspace(-math.log10(step), math.log10(step), 41):
                trial = list(positions)
                trial[which] = edge + offset
                if count == 2 and trial[0] >= trial[1]:
                    continue
                rms, strengths = solve(trial)
                if np.all(strengths > 0) and rms < best[0]:
                    best, positions = (rms, tuple(trial)), trial
        step = step ** 0.2
    rms, strengths = solve(best[1])
    return rms, list(zip(strengths, best[1]))


def continuation(wavelength_um, values):
    """A function of wavelength (micrometres) that continues a positive, normally dispersive table."""
    x = 1.0 / np.asarray(wavelength_um, dtype=float) ** 2
    y = np.asarray(values, dtype=float)
    if len(x) < 5 or np.any(y <= 0):
        raise Abstain("the table is too short or not positive: no resonance terms can be fitted")
    one_rms, one = _poles(x, y, 1)
    two_rms, two = _poles(x, y, 2)
    terms = two if (two and two_rms < 0.5 * one_rms) else one
    if not terms:
        raise Abstain("no sum of resonance terms with positive strengths fits the table")

    def evaluate(at_um):
        xx = 1.0 / np.asarray(at_um, dtype=float) ** 2
        if np.any(xx >= min(b for _, b in terms)):
            raise Abstain("a wavelength asked about lies at or beyond the fitted resonance")
        return sum(a / (b - xx) for a, b in terms)
    return evaluate


@observable("gas.refractivity_extrapolation")
def refractivity_extrapolation(inputs, ctx):
    curve = continuation(inputs["known_wavelength_um"], inputs["known_refractivity"])
    return {"refractivity": np.atleast_1d(curve(inputs["wavelength_um"])).tolist()}


@observable("dielectric.liquid_index_from_gas")
def liquid_index_from_gas(inputs, ctx):
    gas = lorentz_lorenz(1.0 + np.asarray(inputs["gas_refractivity"], dtype=float)) / float(inputs["gas_number_density_m3"])
    per_atom = continuation(inputs["gas_wavelength_um"], gas)          # (4 pi / 3) a0^3 alpha(wavelength), per atom
    loading = per_atom(inputs["wavelength_um"]) * np.asarray(inputs["liquid_number_density_m3"], dtype=float)
    return {"refractive_index": np.atleast_1d(index_from_lorentz_lorenz(loading)).tolist()}


@observable("dielectric.condensed_dispersion_from_gas")
def condensed_dispersion_from_gas(inputs, ctx):
    gas = continuation(inputs["gas_wavelength_um"], lorentz_lorenz(1.0 + np.asarray(inputs["gas_refractivity"], dtype=float)))
    reference = lorentz_lorenz(inputs["reference_index"]) / gas([float(inputs["reference_wavelength_um"])])[0]
    loading = reference * gas(inputs["wavelength_um"])
    return {"refractive_index": np.atleast_1d(index_from_lorentz_lorenz(loading)).tolist()}
