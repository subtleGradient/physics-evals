"""Newtonian mechanics and gravitation on the bench (evals/mechanics).  Owner: pk-classic-em.

One law serves every answer here: two point masses attract with G m1 m2 / r^2, G one universal
constant, and bodies respond with F = m a.
"""
import math

from pe_theory import observable


def newton_acceleration(ctx, mass_kg, distance_m):
    """Acceleration towards a point mass (or a uniform sphere, outside it)."""
    return ctx.constants["G"] * mass_kg / distance_m ** 2


@observable("gravity.constant_measured")
def constant_measured(inputs, ctx):
    """G is one constant of nature: every experiment finds the same number, whatever its date,
    duration or apparatus.  The number itself is an input of the theory (ctx.constants)."""
    scale = 1.0e11                                     # the eval asks for G in units of 1e-11 SI
    count = len(inputs["mean_date_year"])
    return {name: [ctx.constants["G"] * scale] * count for name in ctx.outputs}
