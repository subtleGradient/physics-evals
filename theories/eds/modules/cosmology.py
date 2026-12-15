"""Einstein-de Sitter: flat, matter only.  E(z) = (1 + z)^(3/2), no shape parameter.

The Hubble constant is the theory's only number and is needed only where an
absolute expansion rate is asked.
"""
import numpy as np
from pe_cosmology import Background, register
from pe_theory import observable


def background(ctx):
    return Background(lambda z: np.sqrt((1 + z) ** 3), omega_k=0.0, h0_km_s_mpc=ctx.parameters["H0_km_s_mpc"])


register(background)


@observable("cosmo.primordial_spectrum")
def primordial_spectrum(inputs, ctx):
    """Scale-invariant initial fluctuations (Harrison 1970; Zel'dovich 1972), the assumption that went
    with this model: equal power per logarithmic interval of scale, n_s = 1 exactly, and no tensor modes."""
    answer = {"n_s": 1, "r": 0}
    return {name: answer[name] for name in ctx.outputs}
