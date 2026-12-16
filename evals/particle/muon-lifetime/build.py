"""The muon's lifetime, to be predicted from the W and Z masses rather than from the Fermi constant.

One case: the MuLan measurement.  The uncertainties of the boson masses given in the question are folded into
the target's error with the tree-level exponents of G_F = pi alpha / (sqrt2 M_W^2 (1 - M_W^2/M_Z^2)),
tau proportional to 1/G_F^2 (stated in eval.yaml before any theory was run).
"""
import math

import yaml


def build(ctx):
    typed = yaml.safe_load(ctx.data("muon-lifetime/typed.yaml").read_text())["values"]
    pdg = ctx.pack_module().pdg_summary(ctx)
    life = typed["muon_lifetime"]
    w, z = pdg["w_mass"], pdg["z_mass"]
    cos2 = (w["value"] / z["value"]) ** 2
    ratio = cos2 / (1.0 - cos2)
    exponent_w, exponent_z = 4.0 - 4.0 * ratio, 4.0 * ratio
    relative = math.sqrt((float(life["sigma"]) / float(life["value"])) ** 2
                         + (exponent_w * w["error"] / w["value"]) ** 2 + (exponent_z * z["error"] / z["value"]) ** 2)
    return {"cases": [{
        "id": "muon-mulan",
        "inputs": {"parent_mass_mev": pdg["muon_mass"]["value"], "daughter_mass_mev": pdg["electron_mass"]["value"],
                   "w_mass_gev": w["value"], "z_mass_gev": z["value"]},
        "targets": {"mean_life_s": float(life["value"])},
        "sigma": {"mean_life_s": float(life["value"]) * relative},
        "meta": {"printed": life["printed"][0], "experimental_relative_error": float(life["sigma"]) / float(life["value"]),
                 "exponent_w": exponent_w, "exponent_z": exponent_z, "relative_error_with_inputs": relative,
                 "w_mass_not_in_average_gev": pdg["w_mass_not_in_average"]["value"]},
    }]}
