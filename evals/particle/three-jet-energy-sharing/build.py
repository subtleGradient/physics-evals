"""How three jets share the energy in Z decays (L3 1991): the measurement that gives the spin of the gluon.

One case, six numbers: the mean of |x2 - x3| / x1 (the cosine of the Ellis-Karliner angle) in six bins of
the scaled invariant mass squared of the two less energetic jets.  The table also gives the means of x2
and of x3 in the same bins; for massless jets they carry the same information (x2 + x3 = 2 - x1 and
x1 = 1 - y23), so they are shown in meta and not scored.

Error model (fixed before any theory was run, see README): the published error of each bin, which the
record says includes statistical and systematic uncertainties, uncorrelated between bins.
"""
KINEMATIC_LIMIT = 1.0 / 3.0          # largest possible M23^2/s for three massless jets ordered in energy


def build(ctx):
    hep = ctx.pack_module("_hepdata_json")
    table = hep.load(ctx.data("hepdata-qcd-jets/ins315954_l3_1991_Table-1.json"))
    low, high, value, error, others = [], [], [], [], []
    for row in table["values"]:
        x = row["x"][0]
        if "low" in x:
            low.append(float(x["low"]))
            high.append(float(x["high"]))
        else:                                   # the last bin is printed as "> 0.25"
            text = x["value"].replace("&gt;", ">")
            if not text.startswith(">"):
                raise ValueError(f"unexpected bin label {x['value']!r}")
            low.append(float(text.lstrip("> ")))
            high.append(KINEMATIC_LIMIT)
        mean_x2, mean_x3, mean_cos = row["y"]
        value.append(float(mean_cos["value"]))
        error.append(hep.quadrature(mean_cos))
        others.append({"mean_x2": f"{mean_x2['value']} +- {hep.quadrature(mean_x2)}",
                       "mean_x3": f"{mean_x3['value']} +- {hep.quadrature(mean_x3)}"})
    case = {
        "id": "l3-1991",
        "inputs": {"sqrt_s_gev": 91.2, "y23_lo": low, "y23_hi": high},
        "targets": {"mean_abs_cos_ek": value},
        "sigma": {"mean_abs_cos_ek": error},
        "meta": {"source": "HEPData ins315954 Table 1 ('Data from T 3'), third dependent column",
                 "not_scored_same_events": others},
    }
    probe = {"inputs": {"sqrt_s_gev": 91.2, "y23_lo": [0.03, 0.07, 0.12, 0.22], "y23_hi": [0.07, 0.12, 0.22, 0.3]},
             "n": {"mean_abs_cos_ek": 4}}
    return {"cases": [case], "probe_inputs": [probe]}
