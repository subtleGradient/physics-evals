"""One case, one number: 100 theta_* from Planck 2018, with z_* and Omega_b h^2 of the same fit as inputs."""
import yaml


def build(ctx):
    planck = yaml.safe_load(ctx.data("planck-2018/cmb_summary.yaml").read_text())["planck_2018_vi"]
    return {"cases": [{
        "id": "theta-star",
        "inputs": {"z_star": planck["z_star"]["value"], "omega_b_h2": planck["omega_b_h2"]["value"]},
        "targets": {"theta_star_100": planck["theta_star_100"]["value"]},
        "sigma": {"theta_star_100": planck["theta_star_100"]["sigma"]},
        "meta": {"where": planck["theta_star_100"]["where"],
                 "input_sigma": {"z_star": planck["z_star"]["sigma"], "omega_b_h2": planck["omega_b_h2"]["sigma"]}},
    }]}
