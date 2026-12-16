"""Two cases from NuFIT 6.0 Table 1: the mass splittings, and the mixing angles."""
import yaml


def build(ctx):
    table = yaml.safe_load(open(ctx.data("nufit-6.0/table1.yaml"), encoding="utf-8"))["normal_ordering_ic24_sk"]

    def entry(key, scale=1.0):
        row = table[key]
        return row["value"] * scale, max(row["plus"], row["minus"]) * scale

    dm21, s21 = entry("dm2_21_1e-5_ev2", 1e-5)
    dm31, s31 = entry("dm2_3l_1e-3_ev2", 1e-3)
    angles = {name: entry(name) for name in ("sin2_theta12", "sin2_theta23", "sin2_theta13")}
    return {"cases": [
        {"id": "mass-splittings", "inputs": {"ordering": "normal"},
         "targets": {"dm2_21_ev2": dm21, "dm2_31_ev2": dm31},
         "sigma": {"dm2_21_ev2": s21, "dm2_31_ev2": s31},
         "meta": {"where": "NuFIT 6.0 Table 1, p.5, IC24 with SK atmospheric, normal ordering"}},
        {"id": "mixing-angles", "inputs": {"ordering": "normal"},
         "targets": {name: value for name, (value, _) in angles.items()},
         "sigma": {name: sigma for name, (_, sigma) in angles.items()},
         "meta": {"where": "same table"}},
    ]}
