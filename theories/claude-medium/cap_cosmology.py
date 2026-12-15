"""The homogeneous medium: expansion history."""
import medium


def register(T):

    @T.capability("cosmology.expansion_rate")
    def expansion_rate(ctx, z):
        return {"E": medium.expansion_rate(z, medium.dilute_density(ctx))}

    @T.capability("cosmology.curvature")
    def curvature(ctx):
        return {"Omega_k": 0.0}

    @T.capability("cosmology.bao_ruler")
    def bao_ruler(ctx):
        return {"H0_rd_over_c": ctx.params["H0_rd_over_c"]}

    @T.capability("cosmology.hubble_constant")
    def hubble_constant(ctx):
        return {"H0": ctx.params["H0"]}
