"""One case from NuFIT 6.0 Table 1: the two mass-squared splittings of the normal ordering."""
import yaml


def build(ctx):
    table = yaml.safe_load(open(ctx.data("nufit-6.0/table1.yaml"), encoding="utf-8"))["normal_ordering_ic24_sk"]

    def entry(key, scale):
        row = table[key]
        return row["value"] * scale, max(row["plus"], row["minus"]) * scale

    dm21, s21 = entry("dm2_21_1e-5_ev2", 1e-5)
    dm31, s31 = entry("dm2_3l_1e-3_ev2", 1e-3)
    return {"cases": [{"id": "normal-ordering", "inputs": {"ordering": "normal"},
                       "targets": {"dm2_21_ev2": dm21, "dm2_31_ev2": dm31},
                       "sigma": {"dm2_21_ev2": s21, "dm2_31_ev2": s31},
                       "meta": {"where": "NuFIT 6.0 Table 1, printed p.6, IC24 with SK atmospheric, normal ordering"}}]}
