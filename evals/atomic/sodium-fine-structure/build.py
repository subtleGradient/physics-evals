"""Fine-structure doublets of neutral sodium: E(n, l, J = l + 1/2) - E(n, l, J = l - 1/2) for the p and d levels (NIST ASD).

Every number is read from the owner's download of the NIST level list; nothing is retyped.  Rules, fixed before
any theory was run:

  a case      a pair of unbracketed rows 2p6 np or 2p6 nd with the two J printed separately and with different
              values (an unresolved doublet, printed as one value for both J, is not a measurement of a splitting)
  target      level(J = l + 1/2) - level(J = l - 1/2), eV; negative when the doublet is inverted
  sigma       quadrature sum of the two printed uncertainties
"""
import math


def build(ctx):
    reader = _load_reader(ctx)
    rows, limit = reader.read_levels(ctx.uploads(reader.SOURCE))
    atomic_mass_u = ctx.pack_module().ame_atomic_mass_u(ctx, int(reader.NUCLEAR_CHARGE), reader.MASS_NUMBER)[0]
    by_shell = {}
    for row in rows:
        if len(row["twice_j"]) == 1:
            by_shell.setdefault((row["l"], row["n"]), {})[row["twice_j"][0]] = row
    cases, probes, skipped, probed_l = [], [], [], set()
    for (l, n), pair in sorted(by_shell.items()):
        if l not in (1, 2) or set(pair) != {2 * l - 1, 2 * l + 1}:
            continue
        upper, lower = pair[2 * l + 1], pair[2 * l - 1]
        name = f"na-{n}{reader.LETTERS[l]}"
        inputs = {"nuclear_charge": reader.NUCLEAR_CHARGE, "core_electrons": reader.CORE_ELECTRONS, "atomic_mass_u": atomic_mass_u,
                  "n": float(n), "l": float(l)}
        if not (upper["measured"] and lower["measured"]):
            if l not in probed_l:                        # one off-grid question per l: its first bracketed doublet
                probes.append({"inputs": inputs, "n": {"splitting_ev": 1}})
                probed_l.add(l)
            continue
        if upper["printed"] == lower["printed"]:
            skipped.append(f"{name}: doublet unresolved in the file")
            continue
        cases.append({
            "id": name,
            "inputs": inputs,
            "targets": {"splitting_ev": upper["level_ev"] - lower["level_ev"]},
            "sigma": {"splitting_ev": math.sqrt(upper["unc_ev"] ** 2 + lower["unc_ev"] ** 2)},
            "meta": {"upper_printed": upper["printed"], "lower_printed": lower["printed"],
                     "unc_upper_ev": upper["unc_ev"], "unc_lower_ev": lower["unc_ev"]},
        })
    return {"cases": cases, "probe_inputs": probes, "skipped": skipped}


def _load_reader(ctx):
    """The reader of atomic/sodium-valence-levels (same file, same rules for flags)."""
    import importlib.util
    path = ctx.local("../sodium-valence-levels/build.py")
    spec = importlib.util.spec_from_file_location("pe_sodium_valence_levels_build", path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module
