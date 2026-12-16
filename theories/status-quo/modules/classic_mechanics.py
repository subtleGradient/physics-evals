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


@observable("gravity.earth_mean_density")
def earth_mean_density(inputs, ctx):
    """A seconds pendulum of length L (half-period one second) gives the surface gravity
    g = pi^2 L / (1 s)^2.  A sphere of radius R and mean density rho attracts at its surface with
    g = (4/3) pi G rho R.  Hence rho = 3 g / (4 pi G R) = 3 pi L / (2 G d) with d the diameter.
    A torsion balance that compares a lead sphere's pull with the Earth's measures this ratio.
    Where the question supplies G rho directly (from the gravity of an ellipsoidal, rotating
    Earth), the density is that product over G."""
    if "newton_constant_times_earth_density_per_s2" in inputs:
        density = inputs["newton_constant_times_earth_density_per_s2"] / ctx.constants["G"]
        return {"earth_density_over_water": density / inputs["water_density_kg_m3"]}
    half_period_s = 1.0
    g = math.pi ** 2 * inputs["seconds_pendulum_length_m"] / half_period_s ** 2
    radius = inputs["earth_diameter_m"] / 2.0
    # invert newton_acceleration(mass = (4/3) pi R^3 rho, R) = g for rho
    unit_density_gravity = newton_acceleration(ctx, 4.0 / 3.0 * math.pi * radius ** 3, radius)
    return {"earth_density_over_water": g / unit_density_gravity / inputs["water_density_kg_m3"]}
