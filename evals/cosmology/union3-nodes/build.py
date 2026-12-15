"""One case: the 22 spline-interpolated distance moduli of Union3 with their covariance."""


def build(ctx):
    shared = ctx.pack_module()
    return {"cases": [shared.sn_case(shared.union3(ctx), "union3-nodes", {"supernovae": 2087})]}
