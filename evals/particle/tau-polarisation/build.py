"""The polarisation of tau leptons produced at the Z resonance, as a function of the production angle.

Two cases holding four LEP experiments, all read from the HEPData records under ~/Uploads (no number typed).
ALEPH, DELPHI and OPAL answer one and the same question (the two hemispheres at 91.2 GeV), so they are one
case with six targets, three independent measurements of each hemisphere; a question is asked once.

  L3 1998        the measured polarisation in nine bins of cos(theta), with statistical errors and three named
                 systematic sources per bin
  ALEPH 2001, DELPHI 2000, OPAL 2001
                 each experiment's two fitted numbers A_tau and A_e (statistical and systematic errors), turned
                 into the mean polarisation of the backward and of the forward hemisphere with the angular
                 form that defines them:
                     P(cos) = -[A_tau (1 + cos^2) + 2 A_e cos] / [(1 + cos^2) + 2 A_tau A_e cos]
                 integrated with the cross-section weight, P_F,B = -(A_tau +- 3/4 A_e) / (1 +- 3/4 A_tau A_e).

Error model (stated in eval.yaml and the README before any theory was run): L3's statistical errors are
independent between bins and each named systematic source is fully correlated between the bins; for the other
three, statistical and systematic errors of A_tau and of A_e are added in quadrature, A_tau and A_e are taken as
uncorrelated, and the 2x2 covariance of the two hemispheres follows from the Jacobian of the map above.
DELPHI's own binned table (record ins511443, table 1) is not used: its A_tau and A_e come from the same data.
"""
import json

import numpy as np

DIRECTORY = "05_hepdata-muons-leptons/"
L3 = DIRECTORY + "ins467929_L3_1998_Measurement-of-tau-polarisation-at-LEP/001_Table-1.json"
FITTED = [
    ("ALEPH-2001", DIRECTORY + "ins555653_ALEPH_2001_Measurement-of-the-tau-polarisation-at-LEP/001_Table-1.json"),
    ("DELPHI-2000", DIRECTORY + "ins511443_DELPHI_2000_A-precise-measurement-of-the-tau-polarisation/002_Table-2.json"),
    ("OPAL-2001", DIRECTORY + "ins554583_OPAL_2001_Precision-neutral-current-asymmetry-parameter/001_Table-1.json"),
]
SQRT_S_GEV = 91.2          # the value in every record's qualifier


def hemispheres(a_tau, a_e):
    """(backward, forward) mean polarisation from the two asymmetry parameters."""
    return np.array([-(a_tau - 0.75 * a_e) / (1.0 - 0.75 * a_tau * a_e), -(a_tau + 0.75 * a_e) / (1.0 + 0.75 * a_tau * a_e)])


def fitted_block(name, path):
    """(targets [backward, forward], 2x2 covariance, meta) of one experiment."""
    table = json.loads(path.read_text())
    headers = [header["name"] for header in table["headers"]]
    assert headers[1] == "ASYM(NAME=A-TAU)" and headers[2] == "ASYM(NAME=A-ELECTRON)", headers
    assert table["values"][0]["x"][0]["value"] == str(SQRT_S_GEV)
    values, variances = [], []
    for column in table["values"][0]["y"][:2]:
        values.append(float(column["value"]))
        variances.append(sum(float(error["symerror"]) ** 2 for error in column["errors"]))
    a_tau, a_e = values
    step = 1e-6
    jacobian = np.column_stack([(hemispheres(a_tau + step, a_e) - hemispheres(a_tau - step, a_e)) / (2 * step),
                                (hemispheres(a_tau, a_e + step) - hemispheres(a_tau, a_e - step)) / (2 * step)])
    covariance = jacobian @ np.diag(variances) @ jacobian.T
    return hemispheres(a_tau, a_e), covariance, {"experiment": name, "a_tau": a_tau, "a_e": a_e,
                                                 "sigma_a_tau": variances[0] ** 0.5, "sigma_a_e": variances[1] ** 0.5}


def fitted_case(ctx):
    blocks = [fitted_block(name, ctx.uploads(path)) for name, path in FITTED]
    size = 2 * len(blocks)
    covariance = np.zeros((size, size))
    for index, (_, block, _) in enumerate(blocks):
        covariance[2 * index:2 * index + 2, 2 * index:2 * index + 2] = block
    return {
        "id": "ALEPH-DELPHI-OPAL",
        "inputs": {"sqrt_s_gev": SQRT_S_GEV, "cos_theta_lo": [-1.0, 0.0] * len(blocks), "cos_theta_hi": [0.0, 1.0] * len(blocks)},
        "targets": {"polarisation": np.concatenate([targets for targets, _, _ in blocks]).tolist()},
        "cov": {"polarisation": covariance.tolist()},
        "meta": {"experiments": [meta for _, _, meta in blocks],
                 "order": "backward and forward hemisphere of ALEPH 2001, DELPHI 2000, OPAL 2001",
                 "reduction": "hemisphere means from each experiment's fitted A_tau and A_e"},
    }


def l3_case(path):
    table = json.loads(path.read_text())
    assert table["qualifiers"]["SQRTS(S)"][0]["value"] == "91.2 GEV"
    lows, highs, values, statistical, systematic = [], [], [], [], {}
    for row in table["values"]:
        lows.append(float(row["x"][0]["low"]))
        highs.append(float(row["x"][0]["high"]))
        values.append(float(row["y"][0]["value"]))
        for error in row["y"][0]["errors"]:
            if error["label"] == "stat":
                statistical.append(float(error["symerror"]))
            else:
                systematic.setdefault(error["label"], []).append(float(error["symerror"]))
    covariance = np.diag(np.square(statistical))
    for sizes in systematic.values():
        covariance = covariance + np.outer(sizes, sizes)
    return {
        "id": "L3-1998",
        "inputs": {"sqrt_s_gev": SQRT_S_GEV, "cos_theta_lo": lows, "cos_theta_hi": highs},
        "targets": {"polarisation": values},
        "cov": {"polarisation": covariance.tolist()},
        "meta": {"statistical": statistical, "systematic_sources": sorted(systematic), "reduction": "bins as published"},
    }


def build(ctx):
    cases = [l3_case(ctx.uploads(L3)), fitted_case(ctx)]
    # Unscored: the same question below and above the resonance, where photon-Z interference changes the answer.
    probe_inputs = [{"inputs": {"sqrt_s_gev": energy, "cos_theta_lo": [-1.0, 0.0], "cos_theta_hi": [0.0, 1.0]}, "n": {"polarisation": 2}}
                    for energy in (89.4, 93.0)]
    return {"cases": cases, "probe_inputs": probe_inputs}
