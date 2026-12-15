"""One case: the 1590 Pantheon+ light curves used for cosmology, with the STAT+SYS covariance."""


def build(ctx):
    shared = ctx.pack_module()
    sample = shared.pantheonplus(ctx)
    meta = {key: sample[key] for key in ("rows_total", "calibrators_kept", "unique_sne")}
    return {"cases": [shared.sn_case(sample, "pantheonplus", meta)]}
