"""Energy sharing in three-jet events at the Z (L3 1991): the mean Ellis-Karliner cosine at a given
energy of the fastest jet.

The table gives, in six bins of the scaled invariant mass of the two slower jets, the means of x2, x3 and
|x2 - x3| / x1 (x_i = 2 E_i / sqrt(s), jets ordered in energy).  The x_i are built to sum to 2, so the first
two columns fix the mean x1 of each bin; that is the input.  The third column is the target.
"""

TABLE = "hepdata-qcd-jets/ins315954_L3_1991_Table-1.json"
OFF_GRID = [0.96, 0.91, 0.86, 0.77]          # energies of the fastest jet at which nothing is scored


def build(ctx):
    reader = ctx.pack_module("_hepdata_json")
    table = reader.read_table(ctx.data(TABLE))
    assert table["headers"][1:] == ["MEAN(N=2*E(P=4)/SQRT(S))", "MEAN(N=2*E(P=5)/SQRT(S))", "MEAN(N=ABS((E(P=4)-E(P=5))/E(P=3)))"], table["headers"]
    sqrt_s = float(table["qualifiers"]["SQRT(S)"][0].split()[0])
    x1, x1_error, cosine, cosine_error = [], [], [], []
    for row in table["rows"]:
        x2, x3, ek = row["y"]
        x1.append(round(2.0 - x2["value"] - x3["value"], 6))
        x1_error.append((reader.total_error(x2) ** 2 + reader.total_error(x3) ** 2) ** 0.5)
        cosine.append(ek["value"])
        cosine_error.append(reader.total_error(ek))
    # The error of the input is carried to the target with the slope the data themselves show between
    # neighbouring bins (no theory's curve is used).
    count = len(x1)
    sigma = []
    for i in range(count):
        lo, hi = max(i - 1, 0), min(i + 1, count - 1)
        slope = (cosine[hi] - cosine[lo]) / (x1[hi] - x1[lo])
        sigma.append((cosine_error[i] ** 2 + (slope * x1_error[i]) ** 2) ** 0.5)
    case = {
        "id": "l3-1991-z-pole",
        "inputs": {"sqrt_s_gev": sqrt_s, "x1_mean": x1},
        "targets": {"mean_cos_ek": cosine},
        "sigma": {"mean_cos_ek": sigma},
        "meta": {"source": "HEPData ins315954 Table 1 (L3, Phys. Lett. B 263 (1991) 551, Table 3)",
                 "published_error_of_target": cosine_error, "error_of_x1_mean": x1_error},
    }
    probes = [{"inputs": {"sqrt_s_gev": sqrt_s, "x1_mean": OFF_GRID}, "n": {"mean_cos_ek": len(OFF_GRID)}}]
    return {"cases": [case], "probe_inputs": probes}
