#!/usr/bin/env python3
"""An observation, not a theory: how far each exotic state lies from the nearest threshold of two ordinary
hadrons that together hold its quarks and charge.  Prints the table in the README.

    python3 evals/particle/exotic-hadrons/checks/threshold_table.py
"""
import csv
import itertools
import pathlib

import yaml

DATA = pathlib.Path(__file__).resolve().parents[4] / "data" / "pdg-exotics"


def quarks(text, conjugate=False):
    """Sorted list of quarks; a neutral pion is taken as u ubar."""
    items = text.replace("(u ubar, d dbar)", "u ubar").split()
    if conjugate:
        items = [q[:-3] if q.endswith("bar") else q + "bar" for q in items]
    return sorted(items)


def cancel(items):
    """Remove u ubar and d dbar pairs, which annihilate."""
    items = list(items)
    for flavour in ("u", "d"):
        while flavour in items and flavour + "bar" in items:
            items.remove(flavour)
            items.remove(flavour + "bar")
    return sorted(items)


def main():
    hadrons = list(csv.DictReader(open(DATA / "ordinary_hadrons.csv")))
    states = list(csv.DictReader(open(DATA / "exotic_states.csv")))
    valence = yaml.safe_load((DATA / "valence.yaml").read_text(encoding="utf-8"))["states"]
    both = [(h["name"], quarks(h["quarks"]), int(h["charge"]), float(h["mass_mev"])) for h in hadrons]
    both += [("anti-" + h["name"], quarks(h["quarks"], True), -int(h["charge"]), float(h["mass_mev"])) for h in hadrons
             if quarks(h["quarks"], True) != quarks(h["quarks"])]
    print("| state | mass (MeV) | nearest two-hadron threshold | threshold (MeV) | mass - threshold (MeV) |")
    print("|---|---|---|---|---|")
    for row in sorted(states, key=lambda r: float(r["mass_mev"])):
        want, charge, mass = cancel(quarks(valence[row["pdgid"]]["valence"])), valence[row["pdgid"]]["charge"], float(row["mass_mev"])
        best = None
        for a, b in itertools.combinations_with_replacement(both, 2):
            if a[2] + b[2] == charge and cancel(a[1] + b[1]) == want:
                gap = mass - (a[3] + b[3])
                if best is None or abs(gap) < abs(best[0]):
                    best = (gap, a[0], b[0], a[3] + b[3])
        print(f"| {row['name']} | {row['display']} | {best[1]} + {best[2]} | {best[3]:.2f} | {best[0]:+.2f} |")


if __name__ == "__main__":
    main()
