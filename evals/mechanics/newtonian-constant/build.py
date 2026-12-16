"""One case: seventeen measurements of G made between 1980 and 2013, asked together.

The rows are Table II of arXiv:1505.01774.  The two BIPM experiments appear there three times each
(servo method, Cavendish method, and the two combined with their anticorrelated errors); the combined
rows are used and the separate ones dropped, which is the paper's own choice for its fits (seventeen
points: its one-constant fit has 16 degrees of freedom).  The reduction is checked against the paper:
the weighted mean and the chi-squared of one constant are recomputed and stored in the case meta next
to the printed 6.67413 and 335.
"""


def build(ctx):
    shared = ctx.pack_module()
    rows = [row for row in shared.g_rows(ctx) if not (row["id"].startswith("BIPM") and row["id"][-1] in "sc" and not row["id"].endswith("sc"))]
    values = [row["g"] for row in rows]
    sigmas = [row["sigma"] for row in rows]
    weights = [1.0 / sigma ** 2 for sigma in sigmas]
    mean = sum(weight * value for weight, value in zip(weights, values)) / sum(weights)
    chi2 = sum(weight * (value - mean) ** 2 for weight, value in zip(weights, values))
    printed = shared.load(ctx, "g_measurements_2015")["fits"][0]
    return {"cases": [{
        "id": "g-1980-2013",
        "inputs": {
            "mean_date_year": [round(shared.decimal_year(row["average"]), 4) for row in rows],
            "acquisition_span_days": [row["span_days"] for row in rows],
            "method": "; ".join(row["device"] for row in rows),
        },
        "targets": {"g_1e11_si": values},
        "sigma": {"g_1e11_si": sigmas},
        "free_offset": {"g_1e11_si": True},
        "meta": {"experiments": [row["id"] for row in rows],
                 "weighted_mean_recomputed": mean, "weighted_mean_printed": printed["mean"],
                 "chi2_one_constant_recomputed": chi2, "chi2_one_constant_printed": printed["chi2"],
                 "ndf": len(rows) - 1, "birge_ratio": (chi2 / (len(rows) - 1)) ** 0.5},
    }]}
