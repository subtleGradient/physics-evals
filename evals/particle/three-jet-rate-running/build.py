"""The fraction of three-jet events against energy, 22 to 91 GeV, at fixed jet resolution.

For each resolution y_cut the fraction measured by JADE at 34.6 GeV (their most precise point) is given as
an input; asked are the fractions at JADE's other four energies (one case per y_cut) and at the Z as OPAL
measured it with the same algorithm (one more case per y_cut).
"""
import numpy as np

JADE = "hepdata-qcd-jets/ins263579_JADE_1988_Table-2.json"
OPAL = "hepdata-qcd-jets/ins283783_OPAL_1990_Table-1.json"
REFERENCE_GEV = 34.6
PERCENT = 0.01
OFF_GRID_GEV = [14.0, 26.0, 58.0]         # energies at which nothing is scored here (kept below the energy at
                                          # which the abelian row's coupling diverges, so that it can answer)


def build(ctx):
    reader = ctx.pack_module("_hepdata_json")
    jade = reader.read_table(ctx.data(JADE))
    assert jade["headers"] == ["SQRT(S) [GEV]", "SIG(Q=3JET)/SIG(Q=HAD)"], jade["headers"]
    y_cuts = [float(text) for text in jade["qualifiers"]["YCUT"]]
    energies = [row["x"][0]["value"] for row in jade["rows"]]
    reference_row = energies.index(REFERENCE_GEV)
    others = [i for i in range(len(energies)) if i != reference_row]

    opal = reader.read_table(ctx.data(OPAL))
    assert opal["headers"] == ["YCUT", "SIG/SIG(NAME=TOTAL HADRON)"] and opal["qualifiers"]["RE"][1].endswith("3JET"), opal["headers"]
    opal_energy = float(opal["qualifiers"]["SQRT(S)"][0].split()[0])
    opal_three_jet = {row["x"][0]["value"]: row["y"][1] for row in opal["rows"]}

    cases = []
    for column, y_cut in enumerate(y_cuts):
        reference = jade["rows"][reference_row]["y"][column]
        r_ref, s_ref = reference["value"] * PERCENT, reader.total_error(reference) * PERCENT
        inputs = {"y_cut": y_cut, "sqrt_s_ref_gev": REFERENCE_GEV, "r3_ref": round(r_ref, 6)}

        # The error of the reference is common to the targets of a case: it moves each in proportion.
        def covariance(values, errors):
            values, errors = np.array(values), np.array(errors)
            return (np.diag(errors ** 2) + np.outer(values / r_ref, values / r_ref) * s_ref ** 2).tolist()

        values = [jade["rows"][i]["y"][column]["value"] * PERCENT for i in others]
        errors = [reader.total_error(jade["rows"][i]["y"][column]) * PERCENT for i in others]
        cases.append({
            "id": f"jade-ycut-{y_cut:g}",
            "inputs": dict(inputs, sqrt_s_gev=[energies[i] for i in others]),
            "targets": {"r3": values}, "cov": {"r3": covariance(values, errors)},
            "meta": {"source": "HEPData ins263579 Table 2", "published_errors": errors, "reference_error": s_ref},
        })
        z = opal_three_jet[y_cut]
        cases.append({
            "id": f"opal-z-ycut-{y_cut:g}",
            "inputs": dict(inputs, sqrt_s_gev=[opal_energy]),
            "targets": {"r3": [z["value"]]}, "cov": {"r3": covariance([z["value"]], [reader.total_error(z)])},
            "meta": {"source": "HEPData ins283783 Table 1 (target); ins263579 Table 2 (reference)",
                     "published_errors": [reader.total_error(z)], "reference_error": s_ref},
        })
    probes = [{"inputs": dict(cases[8]["inputs"], sqrt_s_gev=OFF_GRID_GEV), "n": {"r3": len(OFF_GRID_GEV)}}]
    return {"cases": cases, "probe_inputs": probes}
