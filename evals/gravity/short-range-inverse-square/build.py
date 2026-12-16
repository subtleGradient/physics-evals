"""Two torsion-balance experiments; one stated point of each exclusion curve.  Off-grid probes at other ranges."""
import yaml

TWO_SIDED_95 = 1.959963984540054        # standard normal quantile of 0.975


def load(ctx):
    return yaml.safe_load(ctx.data("eotwash-short-range/limits.yaml").read_text(encoding="utf-8"))


def limit_of(row):
    if "alpha_abs_max" in row:
        return float(row["alpha_abs_max"])
    numerator, denominator = row["alpha_abs_max_fraction"]
    return numerator / denominator


def rows(ctx, scored_only=True):
    """Every typed point of the two exclusion curves as (experiment, row, limit, sigma).

    Error model (ours, declared in eval.yaml): the published statement is |alpha| <= L at 95%
    confidence at range lambda.  We score alpha = 0 +- L / 1.96."""
    out = []
    for name, experiment in load(ctx).items():
        for row in experiment["limits_95"]:
            if scored_only and not row["scored"]:
                continue
            limit = limit_of(row)
            out.append((name, experiment, row, limit, limit / TWO_SIDED_95))
    return out


def build(ctx):
    cases = []
    for name, experiment, row, limit, sigma in rows(ctx):
        cases.append({
            "id": row["id"],
            "inputs": {"range_m": row["range_m"],
                       "min_separation_m": experiment["separation_m"]["min"],
                       "max_separation_m": experiment["separation_m"]["max"]},
            "targets": {"yukawa_strength": 0.0},
            "sigma": {"yukawa_strength": sigma},
            "meta": {"limit_95": limit, "experiment": name, "where": row["where"]},
        })
    # Questions with no stated answer in the papers' text: other ranges inside and outside the window.
    probes = []
    for range_m in (1.0e-6, 1.0e-5, 1.0e-4, 1.0e-3):
        probes.append({"inputs": {"range_m": range_m, "min_separation_m": 52.0e-6, "max_separation_m": 3.0e-3}})
    return {"cases": cases, "probe_inputs": probes}
