"""Levels of one electron outside a closed core: a self-consistent field with local exchange (Hartree 1928, Slater 1951).

The consensus calculation of an alkali atom is relativistic many-body theory (a Dirac-Fock core, and coupled
cluster or perturbation theory for the valence electron), good to 1e-4 to 1e-3 of a binding energy.  That is
not done here.  This module is the textbook central-field calculation, with no number fitted to any spectrum:

C   The closed-shell ion (Z nuclear charges, Z - 1 electrons in 1s2 2s2 2p6 for sodium).  Each orbital solves
    the radial Schroedinger equation in the field of the nucleus, of the charge cloud of all the orbitals
    (Hartree) and of a local exchange potential of the electron gas,
        V_x(r) = -a (3/2) (3 rho(r) / pi)^(1/3)        (Hartree atomic units, rho the electron density),
    iterated until the field reproduces itself.  a = 2/3 is the value that follows from the exchange energy
    of the electron gas by variation (Gaspar 1954, Kohn and Sham 1965); a = 1 is Slater's average (1951).
    (Names and years from memory, unchecked; the formula is the textbook one.)
V   The valence electron moves in the field of the nucleus and of that frozen ion, with the exchange
    potential of the ion's density.  Far out the field is that of charge +1.  The level (n, l) is the
    solution with n - l - 1 radial nodes (the filled shells of the same l are the solutions with fewer).
M   The reduced mass of the electron and the ion.
D   Doublets (atomic/sodium-fine-structure): the spin-orbit energy of the valence electron in the same field, to
    first order, E(l + 1/2) - E(l - 1/2) = (l + 1/2) (alpha^2 / 2) <(1/r) dV/dr>.  Always positive.  The same
    rule for the uncertainty.  With the electron terms switched off it returns alpha^2 / 32 Hartree for the 2p
    level of hydrogen (checked when the function was written).

The answer is for a = 2/3.  The stated uncertainty is the change of the answer when a = 1 is used for the ion
and for the valence electron: the one ambiguity of the local-exchange field that can be computed inside it.
It does not cover what is left out: correlation with the core (core polarization), relativity (both J of a
doublet get one answer), the non-local part of exchange.  The rule was fixed before the answers were compared
with the data.

Numerics: Numerov's method for y(x) = u(r) / sqrt(r) on the grid x = ln r, bisection on the number of nodes.
With the electron terms switched off the solver returns the levels of hydrogen (checked when the module was
written: 1s, 3s, 3d to 2e-9, 12s to 3e-7).
"""
import math

from pe_theory import Abstain, observable

STEP = 0.01                       # grid step in ln r
CORE_RADIUS = 30.0                # Bohr radii: the ion's density is below 1e-20 of its peak beyond this
SHELLS = {2: [(1, 0, 2)], 10: [(1, 0, 2), (2, 0, 2), (2, 1, 6)], 18: [(1, 0, 2), (2, 0, 2), (2, 1, 6), (3, 0, 2), (3, 1, 6)]}
_ION = {}
_LEVEL = {}


def grid(nuclear_charge, outer_radius):
    start = math.log(1.0e-5 / nuclear_charge)
    count = int((math.log(outer_radius) - start) / STEP) + 2
    return [math.exp(start + STEP * i) for i in range(count)]


def solve(radius, potential_r2, l, nodes_wanted, lowest, want_function=False):
    """Energy (Hartree, negative) of the state of angular momentum l with that many radial nodes.

    potential_r2[i] = r^2 V(r).  y'' = [(l + 1/2)^2 + 2 r^2 (V - E)] y in x = ln r.  Outward integration; beyond the
    last classical turning point a solution that starts to grow has E below the level, one that crosses zero
    again has E above it."""
    count = len(radius)
    centrifugal = (l + 0.5) ** 2
    twelfth = STEP * STEP / 12.0
    r2 = [r * r for r in radius]

    def shoot(energy, keep=False):
        k = [centrifugal + 2.0 * (v - energy * s) for v, s in zip(potential_r2, r2)]
        last_turn = 0
        for i in range(count - 1, 0, -1):
            if k[i] < 0.0:
                last_turn = i
                break
        y_before, y_now = radius[0] ** (l + 0.5), radius[1] ** (l + 0.5)
        values = [y_before, y_now] if keep else None
        crossings = 0
        for i in range(1, count - 1):
            y_next = (2.0 * y_now * (1.0 + 5.0 * twelfth * k[i]) - y_before * (1.0 - twelfth * k[i - 1])) / (1.0 - twelfth * k[i + 1])
            if (y_next > 0.0) != (y_now > 0.0):
                crossings += 1
                if crossings > nodes_wanted:
                    break
            elif i > last_turn and abs(y_next) > abs(y_now):
                break                                   # growing in the forbidden region: no further node
            if keep:
                values.append(y_next)
            y_before, y_now = y_now, y_next
        return crossings, values

    low, high = lowest, 0.0
    for _ in range(46):
        middle = 0.5 * (low + high)
        if shoot(middle)[0] > nodes_wanted:
            high = middle
        else:
            low = middle
    if not want_function:
        return low, None
    _, values = shoot(low, keep=True)                   # from below: the right nodes, cut where it starts to grow
    weights = [y * y * s for y, s in zip(values, r2)]   # u^2 dr = y^2 r^2 dx
    norm = STEP * (sum(weights) - 0.5 * (weights[0] + weights[-1]))
    density = [w / norm for w in weights] + [0.0] * (count - len(values))       # u^2 r, per unit x
    return low, density


def ion(nuclear_charge, core_electrons, exchange):
    """Self-consistent field of the closed-shell ion.  Returns (radius grid, r^2 times the potential that an
    extra electron feels: nucleus + Hartree + local exchange of the ion's density)."""
    key = (nuclear_charge, core_electrons, exchange)
    if key in _ION:
        return _ION[key]
    shells = SHELLS[core_electrons]
    radius = grid(nuclear_charge, CORE_RADIUS)
    count = len(radius)
    screened = [-(nuclear_charge - core_electrons * (1.0 - math.exp(-2.0 * r))) * r for r in radius]      # a first guess
    potential_r2, energies = screened, None
    for iteration in range(80):
        charge = [0.0] * count                          # electrons per unit x
        found = []
        for n, l, occupation in shells:
            energy, density = solve(radius, potential_r2, l, n - l - 1, -0.5 * nuclear_charge ** 2 - 1.0, want_function=True)
            found.append(energy)
            charge = [c + occupation * d for c, d in zip(charge, density)]
        inside, total = [0.0] * count, 0.0              # electrons within r
        for i in range(1, count):
            total += 0.5 * STEP * (charge[i] + charge[i - 1])
            inside[i] = total
        outside, total = [0.0] * count, 0.0             # integral of charge / r beyond r
        for i in range(count - 2, -1, -1):
            total += 0.5 * STEP * (charge[i] / radius[i] + charge[i + 1] / radius[i + 1])
            outside[i] = total
        fresh = []
        for i, r in enumerate(radius):
            rho = charge[i] / (4.0 * math.pi * r ** 3)  # charge per unit x = 4 pi r^3 rho
            hartree = inside[i] / r + outside[i]
            fresh.append(r * r * (-nuclear_charge / r + hartree - exchange * 1.5 * (3.0 * rho / math.pi) ** (1.0 / 3.0)))
        if energies is not None and max(abs(a - b) for a, b in zip(found, energies)) < 1.0e-8:
            potential_r2 = fresh
            break
        energies = found
        potential_r2 = [0.5 * a + 0.5 * b for a, b in zip(potential_r2, fresh)]
    else:
        raise Abstain("the self-consistent field of the ion did not converge")
    _ION[key] = (radius, potential_r2)
    return _ION[key]


def valence_binding_hartree(nuclear_charge, core_electrons, n, l, exchange):
    key = (nuclear_charge, core_electrons, n, l, exchange)
    if key not in _LEVEL:
        core_radius, core_potential = ion(nuclear_charge, core_electrons, exchange)
        net = nuclear_charge - core_electrons
        radius = grid(nuclear_charge, 4.0 * n * n / net + 40.0)
        potential_r2 = [core_potential[i] if i < len(core_potential) else -net * r for i, r in enumerate(radius)]
        _LEVEL[key] = -solve(radius, potential_r2, l, n - l - 1, -0.5 * nuclear_charge ** 2 - 1.0)[0]
    return _LEVEL[key]


def spin_orbit_splitting_hartree(nuclear_charge, core_electrons, n, l, exchange, alpha):
    """E(J = l + 1/2) - E(J = l - 1/2) of the valence electron in the frozen field of the ion, to first order:
    (l + 1/2) (alpha^2 / 2) <(1/r) dV/dr>  (Hartree atomic units; Thomas's factor 1/2 included)."""
    key = (nuclear_charge, core_electrons, n, l, exchange, "spin-orbit")
    if key not in _LEVEL:
        core_radius, core_potential = ion(nuclear_charge, core_electrons, exchange)
        net = nuclear_charge - core_electrons
        radius = grid(nuclear_charge, 4.0 * n * n / net + 40.0)
        potential_r2 = [core_potential[i] if i < len(core_potential) else -net * r for i, r in enumerate(radius)]
        _, density = solve(radius, potential_r2, l, n - l - 1, -0.5 * nuclear_charge ** 2 - 1.0, want_function=True)
        potential = [v / (r * r) for v, r in zip(potential_r2, radius)]
        mean = 0.0                                      # <(1/r) dV/dr> = integral of (u^2 r) (1/r^2) dV/dx dx
        for i in range(1, len(radius) - 1):
            mean += density[i] * (potential[i + 1] - potential[i - 1]) / (2.0 * radius[i] ** 2)
        _LEVEL[key] = (l + 0.5) * 0.5 * alpha * alpha * mean
    return _LEVEL[key]


def _checked(inputs):
    z, core = int(round(inputs["nuclear_charge"])), int(round(inputs["core_electrons"]))
    n, l = int(round(inputs["n"])), int(round(inputs["l"]))
    if core not in SHELLS or core != z - 1:
        raise Abstain("set up for a neutral atom with one electron outside the closed shells of helium, neon or argon")
    if any(shell_n == n and shell_l == l for shell_n, shell_l, _ in SHELLS[core]) or n <= l:
        raise Abstain("that shell is filled in the core, or does not exist")
    return z, core, n, l


@observable("atom.valence_doublet_splitting")
def valence_doublet(inputs, ctx):
    c = ctx.constants
    z, core, n, l = _checked(inputs)
    if l == 0:
        raise Abstain("an s level is not a doublet")
    hartree_ev = c["m_e"] * (c["c"] * c["alpha"]) ** 2 / c["e"]
    answer = spin_orbit_splitting_hartree(z, core, n, l, 2.0 / 3.0, c["alpha"]) * hartree_ev
    slater = spin_orbit_splitting_hartree(z, core, n, l, 1.0, c["alpha"]) * hartree_ev
    return {"splitting_ev": answer}, {"sigma": {"splitting_ev": abs(answer - slater)}}


@observable("atom.valence_level_binding_energy")
def valence_level(inputs, ctx):
    c = ctx.constants
    z, core, n, l = _checked(inputs)
    hartree_ev = c["m_e"] * (c["c"] * c["alpha"]) ** 2 / c["e"]
    ion_mass = inputs["atomic_mass_u"] * c["m_u"] - c["m_e"]
    scale = hartree_ev * ion_mass / (ion_mass + c["m_e"])
    answer = valence_binding_hartree(z, core, n, l, 2.0 / 3.0) * scale
    slater = valence_binding_hartree(z, core, n, l, 1.0) * scale
    return {"binding_energy_ev": answer}, {"sigma": {"binding_energy_ev": abs(answer - slater)}}
