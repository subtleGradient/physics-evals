"""Meson families of rising spin: given the spin-1 and spin-2 members, ask for spin 3 and 4.

Families are the rows 1 3S1, 1 3P2, 1 3D3, 1 3F4 of Table 15.2 of the PDG 2026
quark-model review (names typed in data/pdg-2026-typed/regge_families.yaml);
masses are from the PDG 2025 mass table by Monte Carlo number, charge states
averaged.
"""
import math

import yaml


def build(ctx):
    shared = ctx.pack_module()
    masses = shared.pdg_mass_table(ctx.data("pdg-2025/mass_width_2025.txt"))
    families = yaml.safe_load(ctx.data("pdg-2026-typed/regge_families.yaml").read_text(encoding="utf-8"))["families"]
    cases = []
    for family, block in families.items():
        members = {int(spin): (name, shared.isospin_average(masses, numbers)) for spin, (name, numbers) in block["members"].items()}
        (m1, e1), (m2, e2) = members[1][1], members[2][1]
        asked = sorted(spin for spin in members if spin > 2)
        sigma = []
        for spin in asked:
            mass, error = members[spin][1]
            # errors of the given masses through M_J^2 = M_2^2 + (J - 2)(M_2^2 - M_1^2)
            from_inputs = math.hypot((spin - 1) * m2 * e2, (spin - 2) * m1 * e1) / mass
            sigma.append(math.hypot(error, from_inputs))
        cases.append({
            "id": family,
            "inputs": {"family": family, "known_spin": [1, 2], "known_mass_mev": [m1, m2], "spin": asked},
            "targets": {"mass_mev": [members[spin][1][0] for spin in asked]},
            "sigma": {"mass_mev": sigma},
            "meta": {"members": {spin: name for spin, (name, _) in members.items()},
                     "published_error_mev": [members[spin][1][1] for spin in asked]},
        })
    return {"cases": cases}
