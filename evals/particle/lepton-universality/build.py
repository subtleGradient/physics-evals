"""Lepton-flavour ratios: pion, kaon, Z, W.  PDG 2025 averages from the API database, by script.

The covariance of the two Z ratios is built from the three published errors of
the family, as if each flavour had an independent error:
var(electron) = (v_mu/e + v_tau/e - v_tau/mu) / 2  (relative variances).
The same construction fails for the W family (it gives the electron a negative
variance, because two of the three errors carry PDG scale factors), so the two
W ratios are scored as independent.
"""
import csv

E, MU, TAU, PION, KAON, Z, W = 11, 13, 15, 211, 321, 23, 24


def _ratios(ctx):
    with open(ctx.data("pdg-2025-lepton-ratios/ratios.csv"), newline="") as handle:
        return {row["key"]: {"value": float(row["value"]), "error": 0.5 * (float(row["error_plus"]) + float(row["error_minus"])),
                             "display": row["display_value_text"], "pdgid": row["pdgid"], "scale_factor": row["scale_factor"]}
                for row in csv.DictReader(handle)}


def _relative_variance(row):
    return (row["error"] / row["value"]) ** 2


def build(ctx):
    rows = _ratios(ctx)
    masses = ctx.pack_module().pdg_mass_table(ctx.data("pdg-2025/mass_width_2025.txt"))
    mass = {number: masses[number][0] for number in (E, MU, TAU, PION, KAON, Z, W)}
    cases = []
    for case_id, parent, number, key in (("pion", "pi+", PION, "pi_e_over_mu"), ("kaon", "K+", KAON, "k_e_over_mu")):
        row = rows[key]
        cases.append({
            "id": case_id,
            "inputs": {"parent": parent, "parent_mass_mev": mass[number], "final_state": "lepton neutrino",
                       "numerator_lepton_mass_mev": [mass[E]], "denominator_lepton_mass_mev": [mass[MU]]},
            "targets": {"ratio": [row["value"]]},
            "sigma": {"ratio": [row["error"]]},
            "meta": {"pdg": row["display"], "pdgid": row["pdgid"]},
        })
    for case_id, parent, number, prefix, final_state in (("z", "Z", Z, "z", "lepton antilepton"), ("w", "W", W, "w", "lepton neutrino")):
        mu_e, tau_e, tau_mu = rows[f"{prefix}_mu_over_e"], rows[f"{prefix}_tau_over_e"], rows[f"{prefix}_tau_over_mu"]
        v_mu_e, v_tau_e, v_tau_mu = _relative_variance(mu_e), _relative_variance(tau_e), _relative_variance(tau_mu)
        if prefix == "z":        # mu/e and tau/e share the electron in the denominator
            first, second = mu_e, tau_e
            shared = 0.5 * (v_mu_e + v_tau_e - v_tau_mu)
            numerators, denominators = [mass[MU], mass[TAU]], [mass[E], mass[E]]
        else:                    # mu/e and tau/mu: mostly different measurements; scored as independent (see docstring)
            first, second = mu_e, tau_mu
            shared = 0.0
            numerators, denominators = [mass[MU], mass[TAU]], [mass[E], mass[MU]]
        off_diagonal = shared * first["value"] * second["value"]
        cases.append({
            "id": case_id,
            "inputs": {"parent": parent, "parent_mass_mev": mass[number], "final_state": final_state,
                       "numerator_lepton_mass_mev": numerators, "denominator_lepton_mass_mev": denominators},
            "targets": {"ratio": [first["value"], second["value"]]},
            "cov": {"ratio": [[first["error"] ** 2, off_diagonal], [off_diagonal, second["error"] ** 2]]},
            "meta": {"pdg": [first["display"], second["display"]], "pdgid": [first["pdgid"], second["pdgid"]],
                     "correlation": off_diagonal / (first["error"] * second["error"]),
                     "third_ratio_not_scored": (tau_mu if prefix == "z" else tau_e)["display"],
                     "electron_variance_from_three_errors": 0.5 * (v_mu_e + v_tau_e - v_tau_mu)},
        })
    return {"cases": cases}
