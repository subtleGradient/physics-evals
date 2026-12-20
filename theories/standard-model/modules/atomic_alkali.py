"""One valence electron outside closed shells: the term values of an alkali atom from the Schroedinger equation.

What is computed (atomic units: energies in Hartree = alpha^2 m c^2, lengths in Bohr radii)
-----------------------------------------------------------------------------------------
1.  The ion (closed subshells 1s2, 1s2 2s2, 1s2 2s2 2p6 or 1s2 ... 3p6; or none) in the Hartree-Fock approximation: one
    Slater determinant of orbitals P_nl(r)/r times spherical harmonics, each orbital an eigenfunction of

        F_l P = [ -1/2 d2/dr2 + l(l+1)/2r^2 - Z/r + V_H(r) ] P - (K_l P)(r) = eps P,

    V_H(r) = sum_c 2(2l_c+1) Y0(c,c; r)/r                      the field of the core's charge cloud,
    (K_l P)(r) = sum_c sum_k (2l_c+1) (l k l_c; 0 0 0)^2 [Y^k(c,P; r)/r] P_c(r)     exchange,
    Y^k(a,b; r)/r = int P_a(r') P_b(r') r_<^k / r_>^(k+1) dr',

    (l k l_c; 0 0 0) a Wigner 3j symbol.  Solved self-consistently.

2.  The valence electron in the field of that frozen core: the same operator F_l for its own l, whose
    eigenvalues above the core's are -(term value) of the levels n l (Koopmans' theorem, exact within the
    approximation for one electron outside a frozen core).

3.  Spin-orbit splitting to first order, with the central field of nucleus and core cloud,

        zeta = (alpha^2 / 2) < (Z - Q(r)) / r^3 >,   Q(r) = core charge inside r,
        E(j = l + 1/2) = eps + l zeta / 2,   E(j = l - 1/2) = eps - (l + 1) zeta / 2.

4.  The nucleus moves: energies are multiplied by M / (M + m).

Numerical method: the radial functions are expanded in B-splines of degree six on breakpoints that
grow geometrically from the nucleus and then run uniformly to the wall of a box; integrals by
Gauss-Legendre quadrature on each interval; the Y^k by integrating the interpolating polynomial of each
interval exactly.  The numbers below (degree, first breakpoint, growth, largest step, box) are the mesh;
the eigenvalues move by less than 1e-8 Hartree when any of them is changed (first breakpoint 0.0015 to
0.004, growth 1.12 to 1.2, degree 7, box 1200; checked when the module was written).  Nothing in this
file is fitted, and the only inputs are Z, the number of core electrons, n, l, j and the nuclear mass.

What is not computed, and is why the answers are not exact: the correlation of the valence electron
with the core (chiefly the polarization of the core by the valence electron, which binds s and p levels
more deeply by a few per cent), relativistic shifts other than spin-orbit (mass-velocity, Darwin), the
exchange part of the spin-orbit interaction and the polarization of the core by it (which decide the sign
of the small d doublets), mass polarization, the size of the nucleus.  No uncertainty is returned: the
approximation has no estimate of the correlation energy it leaves out.
"""
import math

import numpy as np
from scipy.interpolate import BSpline
from scipy.linalg import eigh

from pe_theory import Abstain, observable

try:                                  # many small matrix products: threads of the linear-algebra library only get in each other's way
    from threadpoolctl import threadpool_limits
except ImportError:                   # without it the answers are the same and slower
    threadpool_limits = None

DEGREE = 6
GAUSS_POINTS = 10
FIRST_BREAK = 2e-3            # Bohr radii, times 11/Z
GROWTH = 1.15
LARGEST_STEP = 5.0
BOX = 800.0
CORES = {0: [], 2: [(1, 0)], 4: [(1, 0), (2, 0)], 10: [(1, 0), (2, 0), (2, 1)], 18: [(1, 0), (2, 0), (2, 1), (3, 0), (3, 1)]}
MAX_L = 5
_cache = {}


def three_j_squared(a, b, c):
    """(a b c; 0 0 0)^2 for integers."""
    total = a + b + c
    if total % 2 or c > a + b or c < abs(a - b):
        return 0.0
    g = total // 2
    f = math.factorial
    return (f(total - 2 * a) * f(total - 2 * b) * f(total - 2 * c) / f(total + 1)
            * (f(g) / (f(g - a) * f(g - b) * f(g - c))) ** 2)


class Grid:
    """Breakpoints, Gauss nodes, B-splines on them, and exact in-cell integration of interpolants."""

    def __init__(self, charge):
        breaks = [0.0, FIRST_BREAK * 11.0 / charge]
        while breaks[-1] * (GROWTH - 1.0) < LARGEST_STEP:
            breaks.append(breaks[-1] * GROWTH)
        self.inner_cells = len(breaks) - 1                # the core lives here; beyond it its orbitals are zero
        while breaks[-1] < BOX:
            breaks.append(breaks[-1] + LARGEST_STEP)
        breaks = np.array(breaks)
        x, w = np.polynomial.legendre.leggauss(GAUSS_POINTS)
        half = 0.5 * np.diff(breaks)
        self.cells = len(half)
        self.half = half
        self.r = (breaks[:-1, None] + half[:, None] * (x[None, :] + 1.0)).ravel()
        self.w = (half[:, None] * w[None, :]).ravel()
        knots = np.concatenate([[breaks[0]] * DEGREE, breaks, [breaks[-1]] * DEGREE])
        count = len(knots) - DEGREE - 1
        spline = BSpline(knots, np.eye(count), DEGREE)
        self.b = spline(self.r)[:, 1:-1]                    # drop the two that do not vanish at the ends
        self.db = spline.derivative()(self.r)[:, 1:-1]
        self.overlap = self.b.T @ (self.w[:, None] * self.b)
        self.kinetic = 0.5 * self.db.T @ (self.w[:, None] * self.db)
        self.inverse_r = self.b.T @ ((self.w / self.r)[:, None] * self.b)
        self.inverse_r2 = self.b.T @ ((self.w / self.r ** 2)[:, None] * self.b)
        # A[q, p] = integral from -1 to x_q of the Lagrange polynomial of node p
        powers = np.arange(GAUSS_POINTS)
        vandermonde = x[:, None] ** powers[None, :]
        moments = (x[:, None] ** (powers[None, :] + 1) - (-1.0) ** (powers[None, :] + 1)) / (powers[None, :] + 1)
        self.left = moments @ np.linalg.inv(vandermonde)
        self.right = w[None, :] - self.left
        self.weights = w

    def _shaped(self, f):
        """f on the nodes of the first cells (all of them, or the inner ones), as (cells, points, m) times the half-widths."""
        cells = f.shape[0] // GAUSS_POINTS
        return f.reshape(cells, GAUSS_POINTS, -1) * self.half[:cells, None, None]

    def integrate_from_origin(self, f):
        """int_0^r f dr' at every node on which f is given; f has shape (nodes,) or (nodes, m)."""
        shaped = self._shaped(f)
        totals = np.tensordot(self.weights, shaped, axes=(0, 1))
        before = np.concatenate([np.zeros((1, totals.shape[1])), np.cumsum(totals, axis=0)[:-1]])
        return (np.matmul(self.left, shaped) + before[:, None, :]).reshape(f.shape)

    def integrate_outward(self, f):
        """int_r^(end of the cells on which f is given) f dr' at every node; f is taken to vanish beyond."""
        shaped = self._shaped(f)
        totals = np.tensordot(self.weights, shaped, axes=(0, 1))
        after = np.concatenate([np.cumsum(totals[::-1], axis=0)[::-1][1:], np.zeros((1, totals.shape[1]))])
        return (np.matmul(self.right, shaped) + after[:, None, :]).reshape(f.shape)

    def y_over_r(self, f, k):
        """int f(r') r_<^k / r_>^(k+1) dr' at the nodes on which f is given, f of shape (nodes,) or (nodes, m), zero beyond."""
        r = self.r[:f.shape[0]] if f.ndim == 1 else self.r[:f.shape[0], None]
        return self.integrate_from_origin(f * r ** k) / r ** (k + 1) + self.integrate_outward(f / r ** (k + 1)) * r ** k


class Atom:
    """Frozen Hartree-Fock core of charge Z with the closed shells of CORES[core_electrons].

    The core is solved on the inner cells of the grid (its orbitals are zero beyond); the valence
    electron uses all of it.
    """

    def __init__(self, charge, core_electrons):
        self.charge = charge
        self.shells = CORES[core_electrons]
        self.core_electrons = float(sum(2 * (2 * l + 1) for _, l in self.shells))
        grid = self.grid = Grid(charge)
        self.inner_nodes = grid.inner_cells * GAUSS_POINTS
        self.inside = grid.inner_cells - 1                 # splines that live wholly on the inner cells
        self.touching = grid.inner_cells + DEGREE - 1      # splines that overlap them
        self.one_body = {}
        self.orbitals = {}                                 # (n, l) -> values of P on the inner nodes
        self.core_energies = {}
        self.hartree_matrix = np.zeros_like(grid.overlap)
        self.core_charge_inside = np.zeros_like(grid.r)
        self._solve_core()
        self.valence = {}

    def fock(self, l, size=None):
        """F_l and the overlap in the spline basis: the first 'size' splines (all by default), less the first l.

        The spline number i goes as r^(i+1) at the nucleus; a radial function of angular momentum l goes as
        r^(l+1), so the first l splines are left out (with them the integrands of Y^k are singular at r = 0).
        """
        grid = self.grid
        size = size or grid.overlap.shape[0]
        matrix = (grid.kinetic + 0.5 * l * (l + 1) * grid.inverse_r2 - self.charge * grid.inverse_r)[:size, :size].copy()
        matrix += self.hartree_matrix[:size, :size]
        nodes, columns = self.inner_nodes, min(self.touching, size or self.touching)
        b, w = grid.b[:nodes, l:columns], grid.w[:nodes]
        exchange = np.zeros((columns - l, columns - l))
        for (n_c, l_c), orbital in self.orbitals.items():
            for k in range(abs(l - l_c), l + l_c + 1, 2):
                weight = (2 * l_c + 1) * three_j_squared(l, k, l_c)
                exchange += weight * (b * (w * orbital)[:, None]).T @ grid.y_over_r(orbital[:, None] * b, k)
        matrix[l:columns, l:columns] -= 0.5 * (exchange + exchange.T)
        return matrix[l:size, l:size], grid.overlap[l:size, l:size]

    def _diagonalize(self, l, count, size=None):
        matrix, overlap = self.fock(l, size)
        scale = 1.0 / np.sqrt(np.diag(overlap))          # splines of unit norm: the cells differ in width by a factor 10,000
        energies, vectors = eigh(matrix * np.outer(scale, scale), overlap * np.outer(scale, scale), subset_by_index=[0, count - 1])
        return energies, vectors * scale[:, None]

    def _set_hartree(self, everywhere=False):
        grid, nodes = self.grid, self.inner_nodes
        density = np.zeros(nodes)
        for (n, l), orbital in self.orbitals.items():
            density += 2.0 * (2 * l + 1) * orbital ** 2
        inside = grid.integrate_from_origin(density)
        potential = self.core_electrons / grid.r
        potential[:nodes] = inside / grid.r[:nodes] + grid.integrate_outward(density / grid.r[:nodes])
        self.core_charge_inside = np.full_like(grid.r, self.core_electrons)
        self.core_charge_inside[:nodes] = inside
        if everywhere:
            self.hartree_matrix = grid.b.T @ ((grid.w * potential)[:, None] * grid.b)
        else:                                            # during the iterations only the core's corner is needed
            size, b = self.inside, grid.b[:nodes, :self.inside]
            self.hartree_matrix[:size, :size] = b.T @ ((grid.w[:nodes] * potential[:nodes])[:, None] * b)

    def _solve_core(self):
        grid, nodes, size = self.grid, self.inner_nodes, self.inside
        if not self.shells:                              # no core: a hydrogen-like atom
            self._set_hartree(everywhere=True)
            return
        by_l = {}
        for n, l in self.shells:
            by_l.setdefault(l, []).append(n)
        previous = None
        for iteration in range(300):
            new, energies = {}, {}
            for l, ns in by_l.items():
                values, vectors = self._diagonalize(l, len(ns), size)
                functions = grid.b[:nodes, l:size] @ vectors
                for index, n in enumerate(sorted(ns)):
                    function = functions[:, index]
                    new[(n, l)] = function * np.sign(function[np.argmax(np.abs(function))])
                    energies[(n, l)] = values[index]
            if self.orbitals:                            # damp: mix the new orbitals with the old, renormalize
                for key in new:
                    mixed = 0.5 * (new[key] + self.orbitals[key])
                    new[key] = mixed / math.sqrt(np.sum(grid.w[:nodes] * mixed ** 2))
            self.orbitals = new
            self._set_hartree()
            current = np.array([energies[key] for key in sorted(energies)])
            if previous is not None and np.max(np.abs(current - previous)) < 1e-11:
                break
            previous = current
        else:
            raise RuntimeError("the self-consistent field of the core did not converge")
        self.core_energies = energies
        self._set_hartree(everywhere=True)

    def level(self, n, l):
        """(eigenvalue, <(Z - Q(r)) / r^3>) of the valence level n l, atomic units."""
        if l not in self.valence:
            grid = self.grid
            occupied = sum(1 for _, l_c in self.shells if l_c == l)
            energies, vectors = self._diagonalize(l, occupied + 16)
            functions = grid.b[:, l:] @ vectors
            field = (self.charge - self.core_charge_inside) / grid.r ** 3
            self.valence[l] = (occupied, energies, np.einsum("q,qi->i", grid.w * field, functions ** 2))
        occupied, energies, fields = self.valence[l]
        index = n - l - 1
        if index < occupied or index >= len(energies):
            raise Abstain(f"out of scope: the level n = {n}, l = {l} is in the core or beyond the box of the calculation")
        return energies[index], fields[index]


def atom(charge, core_electrons):
    key = (round(charge, 9), core_electrons)
    if key not in _cache:
        _cache[key] = Atom(charge, core_electrons)
    return _cache[key]


def solved_level(charge, core_electrons, n, l):
    if threadpool_limits is None:
        return atom(charge, core_electrons).level(n, l)
    with threadpool_limits(limits=1):
        return atom(charge, core_electrons).level(n, l)


def level_energy_hartree(inputs, ctx):
    """Energy of the level n l j relative to the ion, Hartree, for an infinitely heavy nucleus."""
    core_electrons = round(inputs["core_electrons"])
    if core_electrons not in CORES:
        raise Abstain("out of scope: closed-subshell cores of 0, 2, 4, 10 or 18 electrons only")
    n, l, j = round(inputs["n"]), round(inputs["l"]), inputs["j"]
    if l > MAX_L or n > 14:
        raise Abstain("out of scope: l above 5 or n above 14 is outside the box and basis of this calculation")
    energy, zeta = solved_level(inputs["nuclear_charge"], core_electrons, n, l)
    if l > 0:
        zeta *= 0.5 * ctx.constants["alpha"] ** 2
        energy += 0.5 * l * zeta if j > l else -0.5 * (l + 1) * zeta
    return energy


def hartree_ev(inputs, ctx):
    constants = ctx.constants
    electron, nucleus = constants["m_e"], inputs["nuclear_mass_u"] * constants["m_u"]
    return constants["alpha"] ** 2 * constants["c"] ** 2 * electron * nucleus / (electron + nucleus) / constants["e"]


@observable("atom.valence_term_value")
def valence_term_value(inputs, ctx):
    return {"term_value_ev": -level_energy_hartree(inputs, ctx) * hartree_ev(inputs, ctx)}


@observable("atom.fine_structure_interval")
def fine_structure_interval(inputs, ctx):
    l = round(inputs["l"])
    if l < 1:
        raise Abstain("an s term has one level")
    upper = level_energy_hartree({**inputs, "j": l + 0.5}, ctx)
    lower = level_energy_hartree({**inputs, "j": l - 0.5}, ctx)
    return {"interval_ev": (upper - lower) * hartree_ev(inputs, ctx)}
