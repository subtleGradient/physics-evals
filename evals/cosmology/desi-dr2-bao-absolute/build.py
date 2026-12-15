"""One case: the 13 DESI DR2 BAO distance ratios, absolute, with z_drag and Omega_b h^2 as inputs."""
import yaml


def build(ctx):
    shared = ctx.pack_module()
    planck = yaml.safe_load(ctx.data("planck-2018/cmb_summary.yaml").read_text())["planck_2018_vi"]
    block = shared.bao_gaussian(ctx.data("desi-bao/dr2/desi_gaussian_bao_ALL_GCcomb_mean.txt"),
                                ctx.data("desi-bao/dr2/desi_gaussian_bao_ALL_GCcomb_cov.txt"))
    case = shared.bao_case(block, "desi-dr2-absolute")
    del case["free_offset"]
    case["inputs"]["z_drag"] = planck["z_drag"]["value"]
    case["inputs"]["omega_b_h2"] = planck["omega_b_h2"]["value"]
    return {"cases": [case]}
