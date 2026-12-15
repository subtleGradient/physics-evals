"""One case: 13 BAO distance ratios from SDSS MGS, BOSS DR12 and eBOSS DR16 (Gaussian summaries)."""


def build(ctx):
    shared = ctx.pack_module()
    block = shared.sdss_eboss(ctx)
    return {"cases": [shared.bao_case(block, "sdss-eboss", {"tracers": block["tracers"]})]}
