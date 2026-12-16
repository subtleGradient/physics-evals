"""Muon and tau pairs above the Z: cross sections and forward-backward asymmetries of the non-radiative samples.

Six cases, one per experiment and lepton, read from the HEPData records under ~/Uploads (no number typed):

  DELPHI 2006 (ins699726)  tables 10 and 20: twelve energies from 130 to 207 GeV, cross section and asymmetry
  L3 2006     (ins704275)  tables 4, 6 (cross sections) and 10, 12 (asymmetries): seven energies, 192 to 208 GeV
  OPAL 2004   (ins628491)  tables 3, 4 and 8, 9, the column with s'/s > 0.7225: seven energies, 189 to 207 GeV

The inclusive samples of the same tables (radiative return to the Z included) contain these events and are not
used.  Error model (stated in eval.yaml before any theory was run): statistical errors independent between
energies; the systematic error of a table fully correlated between its energies.
"""
import json

import numpy as np

DIRECTORY = "05_hepdata-muons-leptons/"
DELPHI = DIRECTORY + "ins699726_DELPHI_2006_Measurement-and-interpretation-of-fermion-pai/"
L3 = DIRECTORY + "ins704275_L3_2006_Measurement-of-hadron-and-lepton-pair-product/"
OPAL = DIRECTORY + "ins628491_OPAL_2004_Tests-of-the-standard-model-and-constraints-o/"
CUT = 0.7225          # s'/s; sqrt gives the 0.85 of the DELPHI and L3 tables

# (case id, lepton, [(file, column of the table, quantity)])
CASES = [
    ("DELPHI-2006-mu", "mu", [(DELPHI + "010_Table-10.json", 0, "sigma_pb"), (DELPHI + "010_Table-10.json", 1, "afb")]),
    ("DELPHI-2006-tau", "tau", [(DELPHI + "020_Table-20.json", 0, "sigma_pb"), (DELPHI + "020_Table-20.json", 1, "afb")]),
    ("L3-2006-mu", "mu", [(L3 + "004_Table-4.json", 0, "sigma_pb"), (L3 + "010_Table-10.json", 0, "afb")]),
    ("L3-2006-tau", "tau", [(L3 + "006_Table-6.json", 0, "sigma_pb"), (L3 + "012_Table-12.json", 0, "afb")]),
    ("OPAL-2004-mu", "mu", [(OPAL + "003_Table-3.json", 1, "sigma_pb"), (OPAL + "008_Table-8.json", 1, "afb")]),
    ("OPAL-2004-tau", "tau", [(OPAL + "004_Table-4.json", 1, "sigma_pb"), (OPAL + "009_Table-9.json", 1, "afb")]),
]
REACTION = {"mu": "MU+ MU-", "tau": "TAU+ TAU-"}
HEADER = {"sigma_pb": "SIG [PB]", "afb": "ASYM"}


def check_selection(table, column, lepton, quantity):
    """The column must be the non-radiative sample of the right reaction and quantity."""
    qualifiers = table["qualifiers"]
    assert REACTION[lepton] in qualifiers["RE"][0]["value"], qualifiers["RE"]
    headers = table["headers"]          # OPAL's tables carry one header for their two columns
    assert headers[min(1 + column, len(headers) - 1)]["name"].startswith(HEADER[quantity]), headers
    if "SPRIME/S" in qualifiers:                       # OPAL: one qualifier per column
        assert qualifiers["SPRIME/S"][column]["value"].endswith("0.7225"), qualifiers["SPRIME/S"]
    elif "SQRT(SPRIME)/SQRT(S)" in qualifiers:         # L3
        assert qualifiers["SQRT(SPRIME)/SQRT(S)"][0]["value"] == "0.85 TO 1.0"
    else:                                              # DELPHI
        assert qualifiers["M(P=3_4)/SQRT(S)"][0]["value"].endswith("0.85")


def read_column(path, column, lepton, quantity):
    table = json.loads(path.read_text())
    check_selection(table, column, lepton, quantity)
    energies, values, statistical, systematic = [], [], [], []
    for row in table["values"]:
        entry = row["y"][column]
        errors = {error["label"]: float(error["symerror"]) for error in entry["errors"]}
        energies.append(float(row["x"][0]["value"]))
        values.append(float(entry["value"]))
        statistical.append(errors["stat"])
        systematic.append(errors["sys"])
    covariance = np.diag(np.square(statistical)) + np.outer(systematic, systematic)
    return energies, values, covariance


def build(ctx):
    cases = []
    for case_id, lepton, columns in CASES:
        targets, covariances, energies = {}, {}, None
        for relative, column, quantity in columns:
            these, values, covariance = read_column(ctx.uploads(relative), column, lepton, quantity)
            assert energies is None or these == energies, (case_id, these, energies)
            energies = these
            targets[quantity] = values
            covariances[quantity] = covariance.tolist()
        cases.append({
            "id": case_id,
            "inputs": {"sqrt_s_gev": energies, "final_lepton": lepton, "min_sprime_over_s": CUT},
            "targets": targets,
            "cov": covariances,
            "meta": {"tables": [relative.split("/")[-1] for relative, _, _ in columns]},
        })
    # Unscored: an energy between the Z and LEP2 that no experiment ran at, and one above.
    probe_inputs = [{"inputs": {"sqrt_s_gev": [110.0, 250.0], "final_lepton": lepton, "min_sprime_over_s": CUT},
                     "n": {"sigma_pb": 2, "afb": 2}} for lepton in ("mu", "tau")]
    return {"cases": cases, "probe_inputs": probe_inputs}
