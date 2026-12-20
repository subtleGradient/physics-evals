#!/usr/bin/env python3
"""Checks and term-by-term budgets of the status-quo atomic module.  Not part of the theory.

    python3 theories/standard-model/derivations/atomic_checks.py > theories/standard-model/derivations/atomic_checks.txt

1. Bethe logarithms computed by modules/atomic_bethe.py, with the sum rules they must obey.
2. Budget of the hydrogen 1s level and of the 2s1/2 - 2p1/2 interval, term by term, in MHz.
3. Two-electron ground states: expectation values of the 161-term Hylleraas function and the
   convergence of the energy from OMEGA - 1 to OMEGA; the helium ionization energy.
Nothing here is fitted.  Comparison with measurement is made by the evals, not by this script.
"""
import math
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "sdk" / "python"))
sys.path.insert(0, str(ROOT / "theories" / "standard-model" / "modules"))

import atomic  # noqa: E402
import atomic_bethe  # noqa: E402
import atomic_twoelectron  # noqa: E402
from harness import evalspec  # noqa: E402
from harness.constants import CONSTANTS  # noqa: E402

constants = {name: entry[0] for name, entry in CONSTANTS.items()}
MHZ = 2 * constants["R_inf"] / constants["alpha"] ** 2 * constants["c"] / 1e6     # m_e c^2 / h in MHz

print("1. Bethe logarithms ln k0(n, l)")
for n in (1, 2, 3, 4, 8, 12):
    print("   n = %2d: " % n + "  ".join("%s %+.9f" % ("spdf"[l], atomic_bethe.bethe_logarithm(n, l)) for l in range(min(n, 4))))
print("   sum of Lyman oscillator strengths (must be 1): %.12f" % atomic_bethe._lyman_sum(lambda w: 1.0 + 0 * w))

hydrogen = evalspec.load("atomic/hydrogen-levels").cases[0]["inputs"]
print("\n2. Hydrogen, contributions in MHz (proton mass and radius as given to the theories)")
budget = {}
for label, (n, l, j) in (("1s1/2", (1, 0, 0.5)), ("2s1/2", (2, 0, 0.5)), ("2p1/2", (2, 1, 0.5)), ("2p3/2", (2, 1, 1.5))):
    terms, truncation = atomic.level_terms(n, l, j, 1, hydrogen["nuclear_mass_u"], hydrogen["nuclear_charge_radius_fm"], constants)
    budget[label] = terms
    print("   %s  " % label + "  ".join("%s %.4f" % (name, value * MHZ) for name, value in terms.items()) + "  | stated truncation %.3f" % (truncation * MHZ))
print("   2s1/2 - 2p1/2: %.4f MHz" % ((sum(budget["2s1/2"].values()) - sum(budget["2p1/2"].values())) * MHZ))
print("   2p3/2 - 2p1/2: %.4f MHz" % ((sum(budget["2p3/2"].values()) - sum(budget["2p1/2"].values())) * MHZ))

print("\n3. Two-electron ground states (atomic units, infinite nuclear mass)")
for z in (1, 2, 3, 6):
    state = atomic_twoelectron.ground_state(z)
    print("   Z = %d   (energy with OMEGA - 1: %+.2e higher)" % (z, state["energy_smaller_basis"] - state["energy"]))
    for name in ("energy", "p1p2", "delta_1", "delta_12", "p4", "orbit_orbit", "one_over_r3", "breit_pauli"):
        print("      %-12s %+.9f" % (name, state[name]))
helium = evalspec.load("atomic/helium-ionization").cases[0]["inputs"]


class Context:
    pass


Context.constants = constants
value, extra = atomic_twoelectron.ionization_energy(helium, Context, atomic.level, atomic_bethe)
print("   helium ionization energy: %.9f eV, stated uncertainty %.1e eV" % (value["ionization_energy_ev"], extra["sigma"]["ionization_energy_ev"]))
for label, parity, root in (("1s2s 3S", 1, 0), ("1s2s 1S", 0, 1)):
    excited = atomic_twoelectron.state(2, parity, root)
    print("   helium %s: E = %.9f hartree (OMEGA - 1: %+.1e higher)" % (label, excited["energy"], excited["energy_smaller_basis"] - excited["energy"]))
print("   core polarizabilities of hydrogen 1s (dipole, quadrupole, non-adiabatic): %.9f %.9f %.9f" % atomic_twoelectron.core_polarizabilities(atomic_bethe))
