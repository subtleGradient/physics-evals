"""Weak fields around galaxies."""
from pe.sdk import Declined

import medium


def register(T):

    @T.capability("gravity.weak_field.acceleration_relation")
    def acceleration_relation(ctx, g_bar):
        which = medium.law(ctx)
        if which == "river":
            return {"g_obs": 1.0 * g_bar}          # nothing gravitates but the matter that is seen
        if which == "elastic":
            raise Declined("the distribution of the integration-constant component around a galaxy "
                           "has not been computed from the model")
        return {"g_obs": medium.capillary_response(g_bar, ctx.params["a0"], ctx.options["response"])}
