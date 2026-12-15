"""One case: the 12 DESI DR1 BAO distance ratios at 7 redshifts with their covariance."""


def build(ctx):
    shared = ctx.pack_module()
    block = shared.bao_gaussian(ctx.data("desi-bao/dr1/desi_2024_gaussian_bao_ALL_GCcomb_mean.txt"),
                                ctx.data("desi-bao/dr1/desi_2024_gaussian_bao_ALL_GCcomb_cov.txt"))
    return {"cases": [shared.bao_case(block, "desi-dr1", {"tracers": "BGS, LRG1, LRG2, LRG3+ELG1, ELG2, QSO, Lya"})]}
