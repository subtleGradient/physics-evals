"""The strong coupling at the Z mass, given the other two gauge couplings there (PDG review values)."""
import yaml


def build(ctx):
    typed = yaml.safe_load(ctx.data("pdg-rpp-typed/gauge_couplings_mz.yaml").read_text(encoding="utf-8"))["values"]
    z_mass = ctx.pack_module().pdg_summary(ctx)["z_mass"]
    alpha, mixing, strong = (typed[name] for name in ("alpha_inverse_msbar_mz", "sin2_theta_w_msbar_mz", "alpha_s_mz_world_average"))
    return {"cases": [{
        "id": "alpha-s-at-mz",
        "inputs": {"alpha_inverse_mz": alpha["value"], "sin2_theta_w_mz": mixing["value"], "z_mass_gev": round(z_mass["value"], 4)},
        "targets": {"alpha_s_mz": strong["value"]},
        "sigma": {"alpha_s_mz": strong["error"]},
        "meta": {"alpha_inverse_error": alpha["error"], "sin2_theta_w_error": mixing["error"],
                 "pages": {name: typed[name]["page"] for name in typed}},
    }]}
