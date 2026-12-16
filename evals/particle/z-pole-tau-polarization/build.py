"""Tau polarization at the Z pole: A_tau and A_e of ALEPH (2001), DELPHI (2000) and OPAL (2001).

Read from the HEPData tables by column name; nothing is typed.  The three
experiments ask the same question with the same inputs, so they are combined
here into one case per lepton: the inverse-variance weighted mean, with the
errors (statistical and systematic in quadrature) treated as independent.
The three inputs and the chi-squared of their agreement are kept in meta.
"""
FILES = [("aleph", "aleph_2001_ins555653_table1.json"), ("delphi", "delphi_2000_ins511443_table2.json"), ("opal", "opal_2001_ins554583_table1.json")]
COLUMNS = {"tau": "ASYM(NAME=A-TAU)", "e": "ASYM(NAME=A-ELECTRON)"}


def build(ctx):
    hepdata = ctx.pack_module("_hepdata_json")
    measured = {lepton: [] for lepton in COLUMNS}
    for experiment, name in FILES:
        table = hepdata.load(ctx.data(f"hepdata-tau-polarization/{name}"))
        headers = [header["name"] for header in table["headers"]]
        (energy, cells), = hepdata.rows(table)
        for lepton, column in COLUMNS.items():
            cell = cells[headers.index(column) - 1]          # the first header is the x column
            measured[lepton].append((experiment, float(cell["value"]), hepdata.quadrature(cell), float(energy)))
    cases = []
    for lepton, rows in measured.items():
        weights = [1 / error ** 2 for _, _, error, _ in rows]
        mean = sum(weight * value for weight, (_, value, _, _) in zip(weights, rows)) / sum(weights)
        error = sum(weights) ** -0.5
        cases.append({
            "id": lepton,
            "inputs": {"lepton": lepton, "sqrt_s_gev": rows[0][3]},
            "targets": {"asymmetry_parameter": mean},
            "sigma": {"asymmetry_parameter": error},
            "meta": {"experiments": {name: [value, round(sigma, 5)] for name, value, sigma, _ in rows},
                     "chi2_of_agreement": sum(((value - mean) / sigma) ** 2 for _, value, sigma, _ in rows), "dof_of_agreement": len(rows) - 1},
        })
    probes = [{"inputs": {"lepton": "mu", "sqrt_s_gev": 91.2}, "n": {"asymmetry_parameter": 1}}]
    return {"cases": cases, "probe_inputs": probes}
