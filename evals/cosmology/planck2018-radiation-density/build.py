"""One case: the effective number of relativistic species at last scattering (Planck 2018 + BAO)."""
import yaml


def build(ctx):
    neff = yaml.safe_load(ctx.data("planck-2018-neff/neff.yaml").read_text())["N_eff_with_bao"]
    planck = yaml.safe_load(ctx.data("planck-2018/cmb_summary.yaml").read_text())["planck_2018_vi"]
    return {"cases": [{
        "id": "n-eff",
        "inputs": {"z_star": planck["z_star"]["value"]},
        "targets": {"n_eff": neff["value"]},
        "sigma": {"n_eff": neff["sigma"]},
        "meta": {"where": neff["where"]},
    }]}
