"""The colour factors of the strong interaction as fitted to four-jet events at the Z.

One case per distinct question.  DELPHI 1991, ALEPH 1992 and ALEPH 1997 each fitted the same two ratios
(C_A/C_F and T_F/C_F) to different events; they are one case whose targets are the weighted means
(weights 1/sigma^2, error of the mean multiplied by sqrt(chi2/dof) when that exceeds 1), with the three fits
listed in the case's meta.  OPAL 2001 fitted C_A and C_F with T_F fixed, a different pair of numbers, and is the
second case.  Until the review of session 3 (audit-3, batch 4) the three were three cases told apart by a
label input.  The tables are read as the HEPData record gives them.
"""
import math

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


def combine(values, sigmas):
    """Weighted mean of repeated measurements of one quantity -> (mean, error, chi2 about the mean, dof, scale).
    The error is 1/sqrt(sum of weights) times scale = max(1, sqrt(chi2/dof))."""
    weights = [1.0 / sigma ** 2 for sigma in sigmas]
    mean = sum(weight * value for weight, value in zip(weights, values)) / sum(weights)
    chi2 = sum(((value - mean) / sigma) ** 2 for value, sigma in zip(values, sigmas))
    dof = len(values) - 1
    scale = max(1.0, math.sqrt(chi2 / dof)) if dof > 0 else 1.0
    return mean, scale / math.sqrt(sum(weights)), chi2, dof, scale


def build(ctx):
    reader = ctx.pack_module("_hepdata_json")
    fits = []
    for case_id, path, columns in CASES:
        table = reader.read_table(ctx.data(path))
        assert len(table["rows"]) == 1, path
        targets, sigma, printed = {}, {}, {}
        for output, header in columns.items():
            y = table["rows"][0]["y"][table["headers"].index(header) - 1]
            targets[output] = y["value"]
            sigma[output] = reader.total_error(y)
            printed[output] = {"value": y["value"], "errors": y["errors"]}
        fits.append({"analysis": case_id, "source": path, "targets": targets, "sigma": sigma, "printed": printed})
    ratio_fits = [fit for fit in fits if "ca_over_cf" in fit["targets"]]
    other_fits = [fit for fit in fits if "ca_over_cf" not in fit["targets"]]
    targets, sigma, combination = {}, {}, {}
    for output in ("ca_over_cf", "tf_over_cf"):
        mean, error, chi2, dof, scale = combine([fit["targets"][output] for fit in ratio_fits], [fit["sigma"][output] for fit in ratio_fits])
        targets[output], sigma[output] = mean, error
        combination[output] = {"chi2_about_mean": chi2, "dof": dof, "error_scale": scale}
    cases = [{
        "id": "four-jet-ratios-delphi-aleph",
        "inputs": {"quark_colours": QUARK_COLOURS},
        "targets": targets, "sigma": sigma,
        "meta": {"what": "weighted mean (1/sigma^2) of three fits of the same two ratios; error scaled by sqrt(chi2/dof) if above 1",
                 "combination": combination,
                 "analyses": [{key: fit[key] for key in ("analysis", "source", "printed")} | {"value": fit["targets"], "total_error": fit["sigma"]}
                              for fit in ratio_fits]},
    }]
    for fit in other_fits:
        cases.append({
            "id": fit["analysis"],
            "inputs": {"quark_colours": QUARK_COLOURS},
            "targets": fit["targets"], "sigma": fit["sigma"],
            "meta": {"source": fit["source"], "printed": fit["printed"]},
        })
    outputs = sorted({output for _, _, columns in CASES for output in columns})
    probes = [{"inputs": {"quark_colours": n}, "n": {output: 1 for output in outputs}} for n in OFF_GRID]
    return {"cases": cases, "probe_inputs": probes}


if __name__ == "__main__":            # python3 build.py prints the cases
    import sys
    from pathlib import Path
    sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
    from harness.evalspec import BuildContext
    for entry in build(BuildContext(Path(__file__).resolve().parent))["cases"]:
        for name, target in entry["targets"].items():
            extra = entry["meta"].get("combination", {}).get(name)
            print(f"{entry['id']:30s} {name} = {target:.4f} +- {entry['sigma'][name]:.4f}"
                  + (f"   chi2 {extra['chi2_about_mean']:.2f} for {extra['dof']}, scale {extra['error_scale']:.2f}" if extra else ""))
