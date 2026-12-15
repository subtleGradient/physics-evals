"""P5: one conserved fluid near equilibrium expands the universe as Lambda plus matter."""
import numpy as np
from pe_cosmology import Background, register


def model(ctx):
    matter = ctx.parameters["Omega_m"]
    return Background(lambda z: np.sqrt(matter * (1.0 + z) ** 3 + 1.0 - matter),
                      omega_k=0.0, h0_km_s_mpc=ctx.parameters["H0_km_s_mpc"])


register(model)
