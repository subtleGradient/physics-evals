"""The colour factors of the strong interaction as fitted to four-jet events at the Z.

One case per publication.  Each gives two numbers: ratios of the three group constants that weight
the classes of four-parton final states (two radiated gluons; a gluon that splits into two gluons; a gluon
that splits into a quark pair).  The tables are read as the HEPData record gives them.
"""

# case id, file, {output: column header}, what the publication fitted
CASES = [
    ("delphi-1991", "hepdata-qcd-jets/ins301659_DELPHI_1991_Table-1.json",
     {"ca_over_cf": "CONST(N=NC/CF)", "tf_over_cf": "CONST(N=TR/CF)"}),
    ("aleph-1992", "hepdata-qcd-jets/ins333127_ALEPH_1992_Table-1.json",
     {"ca_over_cf": "CONST(N=NC/CF)", "tf_over_cf": "CONST(N=TF/CF)"}),
    ("aleph-1997", "hepdata-qcd-jets/ins440051_ALEPH_1997_Table-1.json",
     {"ca_over_cf": "CONST(NAME=FA(DEF=NC/CF))", "tf_over_cf": "CONST(NAME=TF/CF)"}),
    ("opal-2001", "hepdata-qcd-jets/ins552446_OPAL_2001_Table-1.json",
     {"ca_over_2tf": "CONST(NAME=GROUP-FACTOR,DEF=CA)", "cf_over_2tf": "CONST(NAME=GROUP-FACTOR,DEF=CF)"}),
]
QUARK_COLOURS = 3
OFF_GRID = [2, 4, 5]           # numbers of colours that nature did not choose: asked, not scored


def build(ctx):
    reader = ctx.pack_module("_hepdata_json")
    cases = []
    for case_id, path, columns in CASES:
        table = reader.read_table(ctx.data(path))
        assert len(table["rows"]) == 1, path
        targets, sigma, printed = {}, {}, {}
        for output, header in columns.items():
            y = table["rows"][0]["y"][table["headers"].index(header) - 1]
            targets[output] = y["value"]
            sigma[output] = reader.total_error(y)
            printed[output] = {"value": y["value"], "errors": y["errors"]}
        cases.append({
            "id": case_id,
            "inputs": {"quark_colours": QUARK_COLOURS, "analysis": case_id},
            "targets": targets, "sigma": sigma,
            "meta": {"source": path, "printed": printed},
        })
    outputs = sorted({output for _, _, columns in CASES for output in columns})
    probes = [{"inputs": {"quark_colours": n, "analysis": "off-grid"}, "n": {output: 1 for output in outputs}} for n in OFF_GRID]
    return {"cases": cases, "probe_inputs": probes}
