"""Six cases: measured ionization energies of atoms and ions with one electron outside closed subshells.

    Li I, Be II, B III, C IV     a 2s electron outside 1s2
    B I, C II                    a 2p electron (J = 1/2) outside 1s2 2s2

Rows of the NIST ASD table of ground states and ionization energies (H to C) that carry no bracket or
parenthesis, i.e. that the database gives as measured.  Target and sigma are the table's value and
uncertainty.  The same observable and input names as atomic/sodium-term-values.
"""

SPECIES = [  # (Z, electrons, core electrons, n, l, j)
    (3, 3, 2, 2, 0, 0.5), (4, 3, 2, 2, 0, 0.5), (5, 3, 2, 2, 0, 0.5), (6, 3, 2, 2, 0, 0.5),
    (5, 5, 4, 2, 1, 0.5), (6, 5, 4, 2, 1, 0.5),
]
EXPECTED_GROUND = {3: "2S<1/2>", 5: "2P*<1/2>"}     # by number of electrons


def build(ctx):
    shared = ctx.pack_module()
    table = shared.asd_ionization(ctx)
    cases = []
    for z, electrons, core, n, l, j in SPECIES:
        row = table[(z, electrons)]
        if row["flag"] != "measured" or row["ground_level"] != EXPECTED_GROUND[electrons]:
            raise ValueError(f"unexpected row for Z={z}, {electrons} electrons: {row}")
        nuc = shared.nucleus(ctx, z)
        cases.append({
            "id": row["spectrum"].replace(" ", "-"),
            "inputs": {"nuclear_charge": float(z), "nuclear_mass_u": nuc["mass_u"], "core_electrons": float(core),
                       "n": float(n), "l": float(l), "j": j},
            "targets": {"term_value_ev": row["ionization_energy_ev"]},
            "sigma": {"term_value_ev": row["unc_ev"]},
            "meta": {"reference": row["reference"], "isotope": nuc["isotope"], "mass_source": nuc["mass_source"]},
        })
    template = cases[0]["inputs"]
    probes = [{"inputs": {**template, "n": 3.0, "l": 0.0}},                      # Li I 3s
              {"inputs": {**template, "n": 2.0, "l": 1.0, "j": 1.5}},            # Li I 2p 3/2
              {"inputs": {**cases[3]["inputs"], "nuclear_charge": 7.0, "nuclear_mass_u": 14.0}}]   # N V, mass rounded: not in the table used
    return {"cases": cases, "probe_inputs": probes}
