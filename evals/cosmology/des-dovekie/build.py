"""One case: the 1820 supernovae of the DES-SN5YR Dovekie re-analysis with the released covariance."""


def build(ctx):
    shared = ctx.pack_module()
    sample = shared.des_dovekie(ctx)
    meta = {key: sample[key] for key in ("rows_total", "low_z")}
    return {"cases": [shared.sn_case(sample, "des-dovekie", meta)]}
