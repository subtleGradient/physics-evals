"""K-alpha X-ray lines of the elements from magnesium to fermium (NIST X-ray Transition Energies,
experimental column "Direct").  One case per element: the energy of K-alpha-1 (K-L3) and the
splitting of the doublet (K-L3 minus K-L2).
"""
import csv
import math


def build(ctx):
    table = {}
    with open(ctx.data("nist-xray-transitions/transitions.csv"), newline="") as handle:
        for row in csv.DictReader(handle):
            if row["transition"] in ("KL2", "KL3") and row["direct_ev"] and not row["blend"]:
                table.setdefault((int(row["z"]), row["symbol"], row["mass_number"]), {})[row["transition"]] = row
    by_element = {}
    for (z, symbol, mass_number), lines in table.items():
        if "KL3" not in lines or "KL2" not in lines:
            continue
        by_element.setdefault((z, symbol), []).append((float(lines["KL3"]["direct_unc_ev"]), mass_number, lines))
    cases = []
    for (z, symbol), entries in sorted(by_element.items()):
        # elements listed isotope by isotope: the entry whose K-alpha-1 is most precise
        _, mass_number, lines = min(entries, key=lambda entry: entry[0])
        upper, lower = lines["KL3"], lines["KL2"]
        alpha1, alpha2 = float(upper["direct_ev"]), float(lower["direct_ev"])
        sigma1, sigma2 = float(upper["direct_unc_ev"]), float(lower["direct_unc_ev"])
        cases.append({
            "id": f"{z:03d}-{symbol}",
            "inputs": {"atomic_number": z},
            "targets": {"k_alpha1_ev": alpha1, "k_alpha_doublet_ev": alpha1 - alpha2},
            "sigma": {"k_alpha1_ev": sigma1, "k_alpha_doublet_ev": math.hypot(sigma1, sigma2)},
            "meta": {"symbol": symbol, "mass_number": mass_number or None, "k_alpha2_ev": alpha2,
                     "k_alpha2_unc_ev": sigma2, "references": [upper["reference"], lower["reference"]],
                     "nist_theory_k_alpha1_ev": float(upper["theory_ev"]),
                     "nist_theory_unc_ev": float(upper["theory_unc_ev"])},
        })
    probes = [{"inputs": {"atomic_number": z}} for z in (5, 101, 110)]
    return {"cases": cases, "probe_inputs": probes}
