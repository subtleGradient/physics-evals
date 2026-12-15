"""One case: the 1829 supernovae of DES-SN5YR (release 1.3) with the collaboration's covariance."""


def build(ctx):
    shared = ctx.pack_module()
    sample = shared.des_sn5yr(ctx)
    meta = {key: sample[key] for key in ("rows_total", "low_z")}
    return {"cases": [shared.sn_case(sample, "des-sn5yr", meta)]}
