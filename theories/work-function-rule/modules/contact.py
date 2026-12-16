"""Contact charge against a metal from the difference of work functions.

The rule as its source states it (Zou et al. 2020): a solid with a work function below the metal's
gives up electrons and is left positive; one above it takes electrons and is left negative; one
close to it is hardly charged; a larger difference transfers more.  The simplest law that does all
four is a proportionality,

    charge per area = K (phi_metal - phi_solid),      K > 0,

and K is the one thing the rule does not say.  It is a declared parameter, fitted on the dev split
of the eval (derivations/fit_scale.py), together with the scatter of the fit, which is the rule's
own uncertainty.  The work function of a real surface is known only as a range; the midpoint is
used and half the range is carried into the uncertainty.
"""
import math

from pe_theory import Abstain, observable


@observable("triboelectric.charge_density")
def charge_density(inputs, ctx):
    if "work_function_lo_ev" not in inputs or "counter_work_function_ev" not in inputs:
        raise Abstain("the rule needs the work functions of both materials; none is given for this solid")
    scale, scatter = ctx.parameters["scale_uc_m2_per_ev"], ctx.parameters["scatter_uc_m2"]
    lo, hi = inputs["work_function_lo_ev"], inputs["work_function_hi_ev"]
    answer = scale * (inputs["counter_work_function_ev"] - 0.5 * (lo + hi))
    return ({"charge_density_uc_m2": answer},
            {"sigma": {"charge_density_uc_m2": math.hypot(scatter, scale * 0.5 * abs(hi - lo))}})
