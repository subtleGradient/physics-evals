"""General relativity, at the level each capability needs."""
import math


def register(T):

    @T.capability("gravity.orbit.periapsis_advance")
    def periapsis_advance(ctx, mu, a, e):
        # Schwarzschild geodesic, first post-Newtonian order: 6 pi mu / (c^2 a (1 - e^2)).
        c = ctx.const["c"]
        return {"advance_per_orbit": 6.0 * math.pi * mu / (c * c * a * (1.0 - e * e))}
