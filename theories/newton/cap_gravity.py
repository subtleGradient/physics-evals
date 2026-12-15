"""Newtonian gravity."""


def register(T):

    @T.capability("gravity.orbit.periapsis_advance")
    def periapsis_advance(ctx, mu, a, e):
        # Bertrand's theorem: bound orbits in a 1/r potential close.
        return {"advance_per_orbit": 0.0}
