"""Two cases: the range a Yukawa departure from Newton's law may have, at strength 1 and at strength 8/3.

The Eot-Wash experiments publish, for a departure of a stated strength, the longest range still allowed at 95%
confidence.  The theory is told the strength and the span of gaps and ranges the experiment covered, and returns
the range of its own departure of at least that strength (zero if it has none).
"""
import yaml

MICRO = 1.0e-6
MILLI = 1.0e-3
SIGMAS_IN_LIMIT = 2.0                      # the papers call their 95% limits '2 sigma'
OFF_GRID = [0.01, 100.0, 1.0e4]            # unscored strengths


def build(ctx):
    doc = yaml.safe_load(ctx.data("modified-gravity-tests/short_range.yaml").read_text(encoding="utf-8"))
    lee = {name: entry["value"] for name, entry in doc["lee2020"]["numbers"].items()}
    kapner = {name: entry["value"] for name, entry in doc["kapner2007"]["numbers"].items()}
    numerator, denominator = kapner["one_dimension_strength"]

    def inputs(strength, source):
        return {"strength_alpha": strength,
                "separation_min_m": source["separation_min_um"] * MICRO,
                "separation_max_m": source["separation_max_mm"] * MILLI,
                "range_scan_min_m": lee["ranges_scanned_min_um"] * MICRO,
                "range_scan_max_m": lee["ranges_scanned_max_mm"] * MILLI}

    rows = [
        ("strength-1-lee-2020", 1.0, lee, lee["range_limit_alpha_1_um"],
         {"limit_2007_m": kapner["range_limit_alpha_1_um"] * MICRO}),
        ("strength-8-3-kapner-2007", numerator / denominator, kapner, kapner["one_dimension_size_limit_um"],
         {"toroidal_radius_limit_2020_m": lee["toroidal_radius_limit_um"] * MICRO}),
    ]
    cases = []
    for case_id, strength, source, limit_um, meta in rows:
        limit = limit_um * MICRO
        cases.append({
            "id": case_id,
            "inputs": inputs(strength, source),
            "targets": {"range_m": 0.0},
            "sigma": {"range_m": limit / SIGMAS_IN_LIMIT},
            "meta": dict(meta, limit_95_m=limit),
        })
    probes = [{"inputs": inputs(strength, lee), "n": {"range_m": 1}} for strength in OFF_GRID]
    return {"cases": cases, "probe_inputs": probes}
