"""One case: the 13 DESI DR2 BAO distance ratios at 7 redshifts with their covariance."""


def build(ctx):
    shared = ctx.pack_module()
    block = shared.bao_gaussian(ctx.data("desi-bao/dr2/desi_gaussian_bao_ALL_GCcomb_mean.txt"),
                                ctx.data("desi-bao/dr2/desi_gaussian_bao_ALL_GCcomb_cov.txt"))
    return {"cases": [shared.bao_case(block, "desi-dr2", {"tracers": "BGS, LRG1, LRG2, LRG3+ELG1, ELG2, QSO, Lya"})]}
