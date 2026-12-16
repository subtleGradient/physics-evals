"""Colour factors of the strong interaction from jets in Z decays: five analyses, one case each.

Every number is read from a vendored HEPData table, except the statistical error of OPAL's C_F,
which the table and the abstract of the same record give differently (see ABSTRACT_OVERRIDE).

Error model (fixed before any theory was run, see README): all published components of one
number in quadrature; the two numbers of one analysis are treated as uncorrelated because no
record gives their correlation.
"""
import math

# One case per question; an analysis is one entry of the arrays of its case.  (Analyses that ask the same
# question of nature have the same inputs, so they cannot be separate cases: a theory gives one answer.)
# case id, measurement label handed to the theory, [(analysis, file, [(output, column index in the table)])], extra inputs
CASES = [
    ("four-jet-angles", "four-jet angular correlations", [
        ("delphi-1991", "ins301659_delphi_1991_Table-1.json", [("ca_over_cf", 0), ("tf_over_cf", 1)]),
        ("aleph-1992", "ins333127_aleph_1992_Table-1.json", [("ca_over_cf", 0), ("tf_over_cf", 1)]),
        # columns of the 1997 table: 0 the coupling alpha_s C_F / 2 pi, 1 C_A/C_F, 2 n_f T_F/C_F, 3 an unexplained 5.67, 4 T_F/C_F
        ("aleph-1997", "ins440051_aleph_1997_Table-1.json", [("ca_over_cf", 1), ("tf_over_cf", 4)]),
    ], {}),
    ("gluon-jet-scaling", "scaling violation of gluon-jet against quark-jet fragmentation", [
        ("delphi-2000", "ins511099_delphi_2000_Table-7.json", [("ca_over_cf", 0)]),
    ], {}),
    # columns of the OPAL table: 0 alpha_s(M_Z), 1 C_A, 2 C_F
    ("four-jet-absolute", "four-jet angular correlations and jet rates, coupling fitted together", [
        ("opal-2001", "ins552446_opal_2001_Table-1.json", [("ca", 1), ("cf", 2)]),
    ], {"tf_normalisation": 0.5}),
]

# The OPAL table prints stat 0.25 for C_F; the abstract stored in the same HEPData record
# (ins552446_opal_2001_record.json, record.abstract) prints "CF = 1.34 +/- 0.13 (stat.) +/- 0.22 (syst.)".
# 0.25 is the statistical error of C_A in both places, so the table entry is taken to be a copying slip
# and the abstract's value is used.  build() checks that the abstract still says so.
ABSTRACT_OVERRIDE = {("opal-2001", "cf", "stat"): 0.13}
ABSTRACT_TEXT = "CF = 1.34 +/- 0.13 (stat.) +/- 0.22 (syst.)"


def build(ctx):
    hep = ctx.pack_module("_hepdata_json")
    record = hep.load(ctx.data("hepdata-qcd-jets/ins552446_opal_2001_record.json"))
    if ABSTRACT_TEXT not in record["record"]["abstract"]:
        raise ValueError("the OPAL abstract no longer carries the C_F errors this eval relies on")
    cases = []
    for case_id, label, analyses, extra in CASES:
        inputs = {"measurement": label, "sqrt_s_gev": [91.2] * len(analyses)}
        inputs.update(extra)
        targets, sigma, printed = {}, {}, {}
        for analysis, name, outputs in analyses:
            table = hep.load(ctx.data(f"hepdata-qcd-jets/{name}"))
            (_, cells), = hep.rows(table)          # every table used here has exactly one row
            for output, column in outputs:
                cell = cells[column]
                parts = []
                for part, size in hep.errors_of(cell):
                    kind = "stat" if part.startswith("stat") else part
                    parts.append((part or "total", ABSTRACT_OVERRIDE.get((analysis, output, kind), size)))
                targets.setdefault(output, []).append(float(cell["value"]))
                sigma.setdefault(output, []).append(math.sqrt(sum(size ** 2 for _, size in parts)))
                printed[f"{analysis}:{output}"] = (f"{cell['value']} " + " ".join(f"+-{size} ({part})" for part, size in parts)
                                                   + f"; {name}; {table.get('location', '')}")
        cases.append({"id": case_id, "inputs": inputs, "targets": targets, "sigma": sigma,
                      "meta": {"analyses": [analysis for analysis, _, _ in analyses], "printed": printed}})
    return {"cases": cases}
