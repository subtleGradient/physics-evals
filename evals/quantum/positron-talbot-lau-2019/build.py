"""One case: the fringe contrast of single positrons at 16, 11, 9 and 8 keV divided by the contrast at 14 keV
(Sala et al. 2019, Table 1; data/positron-talbot-lau-2019/sala2019.yaml).

Error model: an allowance of 0.15 on each ratio, ours (eval.yaml, scoring.note).  The errors propagated from the
printed contrast errors, with the correlation through the shared 14 keV value, are in the case's meta.
"""
import numpy as np
import yaml

ALLOWANCE = 0.15
REFERENCE_KEV = 14


def build(ctx):
    typed = yaml.safe_load(ctx.data("positron-talbot-lau-2019/sala2019.yaml").read_text(encoding="utf-8"))
    columns = typed["table1"]["columns"]
    rows = [dict(zip(columns, row)) for row in typed["table1"]["rows"]]
    reference = next(row for row in rows if row["energy_kev"] == REFERENCE_KEV)
    asked = [row for row in rows if row["energy_kev"] != REFERENCE_KEV]
    c0, s0 = reference["contrast_percent"], reference["contrast_error_percent"]
    ratios = np.array([row["contrast_percent"] / c0 for row in asked])
    own = np.array([row["contrast_error_percent"] / row["contrast_percent"] for row in asked])
    printed_cov = np.diag((ratios * own) ** 2) + np.outer(ratios, ratios) * (s0 / c0) ** 2
    periods = typed["grating_periods_um"]
    case = {
        "id": "sala-2019",
        "inputs": {
            "particle": typed["particle"],
            "kinetic_energies_kev": [float(row["energy_kev"]) for row in asked],
            "reference_energy_kev": float(REFERENCE_KEV),
            "grating_periods_um": [periods["d1"]["value"], periods["d2"]["value"]],
            "open_fractions": [typed["open_fraction_nominal"]["value"]] * 2,
            "grating_thickness_nm": float(typed["grating_thickness_nm"]["value"]),
            "grating_separation_mm": typed["grating_separation_mm"]["value"],
            "detector_distance_mm": float(typed["peak_contrast_distance_mm"]["value"]),
            "illumination": "spatially incoherent at the first grating (transverse coherence a few nm); energy spread below 0.1%",
        },
        "targets": {"relative_contrast": ratios.tolist()},
        "sigma": {"relative_contrast": ALLOWANCE},
        "meta": {"printed_sigma": np.sqrt(np.diag(printed_cov)).tolist(), "printed_cov": printed_cov.tolist(),
                 "contrast_percent": {int(row["energy_kev"]): row["contrast_percent"] for row in rows},
                 "fringe_period_um": {int(row["energy_kev"]): row["d3_um"] for row in rows}},
    }
    # Off-grid questions, asked and not scored: lower and higher energies than were measured, and an electron.
    probes = [{"inputs": {**case["inputs"], "kinetic_energies_kev": [5.0, 6.0, 7.0, 12.0, 20.0]}, "n": {"relative_contrast": 5}},
              {"inputs": {**case["inputs"], "particle": "electron"}, "n": {"relative_contrast": 4}}]
    return {"cases": [case], "probe_inputs": probes}
