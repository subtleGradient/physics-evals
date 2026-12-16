"""One case from NuFIT 6.0 Table 1: the three mixing angles of the normal ordering."""
import yaml

# sin^2 theta23: the fit is bimodal across the octants; a third of the printed 3-sigma range (0.435 to 0.585)
# replaces the one-sided 1-sigma error (eval.yaml, scoring note).
THETA23_SIGMA = (0.585 - 0.435) / 3.0


def build(ctx):
    table = yaml.safe_load(open(ctx.data("nufit-6.0/table1.yaml"), encoding="utf-8"))["normal_ordering_ic24_sk"]

    def entry(key):
        row = table[key]
        return row["value"], max(row["plus"], row["minus"])

    angles = {name: entry(name) for name in ("sin2_theta12", "sin2_theta23", "sin2_theta13")}
    sigma = {name: s for name, (_, s) in angles.items()}
    sigma["sin2_theta23"] = THETA23_SIGMA
    return {"cases": [{"id": "normal-ordering", "inputs": {"ordering": "normal"},
                       "targets": {name: value for name, (value, _) in angles.items()},
                       "sigma": sigma,
                       "meta": {"where": "NuFIT 6.0 Table 1, printed p.6, IC24 with SK atmospheric, normal ordering",
                                "theta23_3sigma_range": [0.435, 0.585]}}]}
