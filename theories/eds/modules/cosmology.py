"""Einstein-de Sitter: flat, matter only.  E(z) = (1 + z)^(3/2), no shape parameter.

The Hubble constant is the theory's only number and is needed only where an
absolute expansion rate is asked.
"""
import numpy as np
from pe_cosmology import Background, register


def background(ctx):
    return Background(lambda z: np.sqrt((1 + z) ** 3), omega_k=0.0, h0_km_s_mpc=ctx.parameters["H0_km_s_mpc"])


register(background)
