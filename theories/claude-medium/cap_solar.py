"""A single mass in the medium: orbits, light, clocks, gyroscopes; and what local experiments see."""
import math

import numpy as np

from pe.sdk import Declined, Defer

import medium


def register(T):

    @T.capability("gravity.static_metric")
    def static_metric(ctx, mu, r):
        dA, dB, dC = medium.static_line_element(mu, np.asarray(r, dtype=float), ctx.const["c"])
        return {"dA": dA, "dB": dB, "dC": dC}

    @T.capability("gravity.ppn")
    def ppn(ctx):
        if medium.law(ctx) != "elastic":
            # gamma and beta follow from the static line element (the harness derives them).
            # river: the response to a moving source has not been worked out.
            # capillary: the medium has a physical rest frame through grad N; that its
            # preferred-frame parameters vanish at high acceleration is claimed in the
            # literature for this class of theory and is not derived here.
            raise Declined("preferred-frame parameters not derived for this law")
        # elastic: the equations are Einstein's with a pressureless component added, so where
        # that component is negligible the post-Newtonian limit is general relativity's.
        ctx.assume("the integration-constant component is negligible in the solar system")
        return {"gamma": 1.0, "beta": 1.0, "alpha1": 0.0, "alpha2": 0.0, "alpha3": 0.0, "xi": 0.0}

    @T.capability("gravity.orbit.periapsis_advance")
    def periapsis_advance(ctx, mu, a, e):
        if medium.law(ctx) != "capillary":
            raise Defer("follows from the static line element; let the harness integrate its geodesics")
        c = ctx.const["c"]
        # Geodesics of the static line element, first order in mu / (c^2 a) (the standard result
        # for that line element, typed here because the weak-gradient term has to be added to it).
        ctx.assume("first post-Newtonian advance of the static line element typed, not integrated")
        ctx.assume("isolated Sun: the external field of the Galaxy, which for this class of law "
                   "induces an anomalous quadrupole in the solar system, is neglected")
        advance = 6.0 * math.pi * mu / (c * c * a * (1.0 - e * e))
        if True:
            # The weak-gradient energy adds a central pull g - g_bar.  First-order perturbation
            # of the ellipse by a radial acceleration R (Gauss's planetary equation), per orbit:
            #   d(periapsis) = -(1 / (n^2 a^3 e)) * integral_0^2pi R(r) r^2 cos f df,  R = -(g - g_bar).
            f = np.linspace(0.0, 2.0 * math.pi, 4001)
            r = a * (1.0 - e * e) / (1.0 + e * np.cos(f))
            pull = medium.capillary_excess(mu / r ** 2, ctx.params["a0"], ctx.options["response"])
            integrand = pull * r ** 2 * np.cos(f)
            integral = float(np.sum(0.5 * (integrand[1:] + integrand[:-1]) * np.diff(f)))
            advance += integral / (mu * e)            # n^2 a^3 = mu
        return {"advance_per_orbit": advance}

    @T.capability("gravity.free_fall.composition")
    def composition(ctx, Z1, N1, m1, Z2, N2, m2):
        # Every body is made of excitations of the one medium and follows the one line element.
        return {"eotvos": 0.0 * np.asarray(Z1, dtype=float)}

    @T.capability("gravity.free_fall.self_gravity")
    def self_gravity(ctx, s1, s2):
        if medium.law(ctx) == "river":
            raise Declined("river law: how a body's own inflow falls in another body's flow is not derived")
        # Einstein's equations: gravitational self-energy falls like everything else.
        if medium.law(ctx) == "capillary":
            ctx.assume("at accelerations far above a0 the capillary law reduces to Einstein's equations "
                       "(Blanchet and Marsat 2011); not derived here")
        return {"eotvos": 0.0 * np.asarray(s1, dtype=float)}

    @T.capability("gravity.gyroscope.frame_dragging")
    def frame_dragging(ctx, mu, j, r):
        if medium.law(ctx) == "river":
            # Potential flow has no vorticity: a rotating mass drags nothing.
            return {"rate": 0.0 * mu * j / r ** 3}
        # elastic, capillary: gravitomagnetic field of a spinning body (Lense-Thirring), averaged
        # over a circular polar orbit with the gyroscope axis perpendicular to the body's spin.
        # This is the standard result of Einstein's equations, quoted, not re-derived from the action.
        ctx.assume("Lense-Thirring rate quoted from the Einstein equations this law reduces to")
        c = ctx.const["c"]
        return {"rate": mu * j / (2.0 * c * c * r ** 3)}

    @T.capability("relativity.light_speed_anisotropy")
    def light_speed_anisotropy(ctx, v):
        # Rods, clocks and light are all excitations measuring the same local line element,
        # which is Lorentzian: motion through the medium cannot be detected locally.
        return {"anisotropy": 0.0 * np.asarray(v, dtype=float)}

    @T.capability("relativity.time_dilation")
    def time_dilation(ctx, v):
        c = ctx.const["c"]
        beta2 = (np.asarray(v, dtype=float) / c) ** 2
        return {"deficit": beta2 / (1.0 + np.sqrt(1.0 - beta2))}     # 1 - sqrt(1 - beta^2), no cancellation

    @T.capability("relativity.vacuum_dispersion")
    def vacuum_dispersion(ctx, E):
        # The medium is a continuum with no grain: no length at which light would disperse.
        c = ctx.const["c"]
        return {"delay_per_length": 0.0 * np.asarray(E, dtype=float) / (c * ctx.const["hbar"])}
