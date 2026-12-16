"""Newton's estimate of the Earth's mean density (Principia, Book III, Prop. X): five or six times water.

Not a calculation.  Rocks at the surface are about twice as dense as water, ores in mines three to
five times, and the heavier matter 'subsided to the centre'; so the whole is 'probably' five or six
times as dense as water.  The module returns the middle of that range and half its width as sigma.
"""
from pe_theory import observable


@observable("gravity.body_mean_density")
def mean_density(inputs, ctx):
    low = ctx.parameters["density_low_over_water"]
    high = ctx.parameters["density_high_over_water"]
    return {"mean_density_over_water": (low + high) / 2.0}, {"sigma": {"mean_density_over_water": (high - low) / 2.0}}
