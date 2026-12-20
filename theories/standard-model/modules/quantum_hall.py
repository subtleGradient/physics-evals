"""The quantised Hall resistance in two materials (eval electromagnetism/quantum-hall-graphene-gaas-2011).
Additive module (helper pk-cross, session 3).

Postulated, with whose result it is: for non-interacting electrons with the Fermi level in a gap, the Hall
conductance is (e^2 / h) times the sum of the Chern numbers of the filled magnetic Bloch bands (Thouless,
Kohmoto, Nightingale and den Nijs 1982, from the Kubo formula), and it keeps that integer as long as the Fermi
level lies among localized states (Laughlin 1981; Halperin 1982).  Both statements are taken from memory and
are not derived here.

Computed here: the integer itself, for the two kinds of electron sheet, from two different Hamiltonians.

  GaAs-like     a band with a parabolic bottom: electrons hopping on a square lattice in a magnetic field
                (1/8 of a flux quantum per cell; the lowest bands are the Landau levels of a massive particle);
  graphene      electrons hopping on a honeycomb lattice in a magnetic field (written as a brick wall: a
                square lattice with every second vertical bond removed; 1/16 of a flux quantum per hexagon;
                the bands next to zero energy are the Landau levels of massless carriers, two valleys
                included, with the level at zero energy).

For each, the Chern number of the filled bands is computed on a grid of the magnetic Brillouin zone with the
link-variable method of Fukui, Hatsugai and Suzuki (2005; the formula is four lines and is written out below),
which returns an exact integer for any grid fine enough.  Two spin states double it.  Result: one filled
Landau level of the square lattice gives 2, the zero level of the honeycomb gives 2, the next steps are 4 and
6: the two sequences of steps, from two wave equations, with the same unit.  (The honeycomb needs the weaker
field: at 1/8 of a flux quantum per hexagon its first level sits at the van Hove energy and the integer above
it is not 3.)  The Hall
resistance on a step is h / (index e^2) in both, so their ratio on equal steps is exactly 1.

Not computed: disorder and the width of the steps, the electron-electron interaction (which the invariant is
argued to survive), contact and finite-current effects of real devices.
"""
import cmath
import functools
import math

import numpy as np
from pe_theory import Abstain, observable

SQUARE_FLUX_DENOMINATOR = 8     # one flux quantum through this many cells of the square lattice
BRICK_FLUX_DENOMINATOR = 16     # one flux quantum through this many bricks (hexagons) of the honeycomb
GRID = 10                       # points per direction of the magnetic Brillouin zone
SPIN_STATES = 2


def square_lattice():
    """Hopping matrices of the magnetic cell (Q sites in a row) of the square lattice, Landau gauge: the part
    inside the cell, the hops that leave it in x, and (none) in y; the field enters the diagonal through k_y,
    which is returned as the list of phases 2 pi m / Q."""
    q = SQUARE_FLUX_DENOMINATOR
    inside, across = np.zeros((q, q), dtype=complex), np.zeros((q, q), dtype=complex)
    for m in range(q):
        (across if m == q - 1 else inside)[(m + 1) % q, m] = -1.0
    return inside, across, np.zeros((q, q), dtype=complex), 2.0 * math.pi * np.arange(q) / q


def brick_wall():
    """The honeycomb lattice drawn as a brick wall: sites (x, y), horizontal bonds everywhere, vertical bonds
    where x + y is even.  Cell: 2Q sites in x, 2 in y; a vertical hop at column x carries the phase
    exp(2 pi i x / 2Q), so a brick (a hexagon, two cells of the square lattice) holds 1/Q of a flux quantum."""
    width = 2 * BRICK_FLUX_DENOMINATOR
    inside, across_x, across_y = (np.zeros((2 * width, 2 * width), dtype=complex) for _ in range(3))

    def site(x, y):
        return (x % width) + width * (y % 2)

    for x in range(width):
        for y in range(2):
            (across_x if x == width - 1 else inside)[site(x + 1, y), site(x, y)] += -1.0
            if (x + y) % 2 == 0:
                (across_y if y == 1 else inside)[site(x, y + 1), site(x, y)] += -cmath.exp(2j * math.pi * x / width)
    return inside, across_x, across_y, None


@functools.lru_cache(maxsize=None)
def bloch_states(lattice):
    """Eigenvectors on the grid of the magnetic Brillouin zone, columns ordered by energy."""
    inside, across_x, across_y, diagonal_phases = {"square": square_lattice, "brick": brick_wall}[lattice]()
    step = 2.0 * math.pi / GRID
    states = []
    for i in range(GRID):
        row = []
        for j in range(GRID):
            hop = inside + cmath.exp(1j * i * step) * across_x + cmath.exp(1j * j * step) * across_y
            h = hop + hop.conj().T
            if diagonal_phases is not None:
                h = h + np.diag(-2.0 * np.cos(j * step + diagonal_phases))
            row.append(np.linalg.eigh(h)[1])
        states.append(row)
    return states


@functools.lru_cache(maxsize=None)
def chern_number(lattice, filled):
    """Sum of the Chern numbers of the lowest 'filled' bands (Fukui, Hatsugai and Suzuki): with U_x(k), U_y(k) the
    normalized determinants of the overlaps of the filled states at k and at the next grid point, the flux
    through a plaquette is arg[U_x(k) U_y(k + x) / (U_x(k + y) U_y(k))], and the sum over the zone is 2 pi C."""
    states = bloch_states(lattice)

    def link(a, b):
        overlap = np.linalg.det(a[:, :filled].conj().T @ b[:, :filled])
        return overlap / abs(overlap)

    total = 0.0
    for i in range(GRID):
        for j in range(GRID):
            here, right, up, diagonal = states[i][j], states[(i + 1) % GRID][j], states[i][(j + 1) % GRID], states[(i + 1) % GRID][(j + 1) % GRID]
            total += cmath.phase(link(here, right) * link(right, diagonal) / (link(up, diagonal) * link(here, up)))
    return total / (2.0 * math.pi)


def hall_conductance(material, index):
    """Hall conductance in units of e^2 / h on the step of the given index, computed for the material's lattice.

    The step index counts filled Landau levels with their degeneracies; the function maps it to a number of
    filled magnetic bands, computes their Chern number, and returns its size summed over the spin states."""
    if "graphene" in material.lower():
        level, remainder = divmod(index - 2, 4)                  # steps 2, 6, 10, ...: the zero level, then one level each
        if index < 2 or remainder:
            raise Abstain(f"out of scope: single-layer graphene without spin splitting has steps at 2, 6, 10, ...; not {index}")
        if level > 1:
            raise Abstain("out of scope: at the flux used here the honeycomb's levels beyond the first are distorted by the lattice; steps 2 and 6 are computed")
        # In this cell every Landau level is four bands.  Filled: the bands below the zero level, the zero level
        # (which straddles zero energy; half of it belongs to the holes), and 'level' more.
        filled = 2 * BRICK_FLUX_DENOMINATOR + 2 + 4 * level
        return SPIN_STATES * abs(round(chern_number("brick", filled)))
    if index < 1:
        raise Abstain(f"out of scope: no step of index {index}")
    # A parabolic band: spin-up and spin-down Landau levels fill alternately (the lower spin state first).
    levels = ((index + 1) // 2, index // 2)
    return sum(abs(round(chern_number("square", filled))) for filled in levels if filled)


def step_resistance(material, index):
    """Hall resistance in units of h / e^2 on the step 'index' (a real number when the handle is moved: the
    integer is computed at the nearest step and the resistance is h / (index e^2) by the definition of the index)."""
    nearest = int(round(index))
    computed = hall_conductance(material, nearest)
    return 1.0 / (index * computed / nearest)


@observable("hall.plateau_resistance_difference")
def plateau_resistance_difference(inputs, ctx):
    a = step_resistance(inputs["material_a"], inputs["plateau_index_a"])
    b = step_resistance(inputs["material_b"], inputs["plateau_index_b"])
    return {"relative_resistance_difference": a / b - 1.0}
