"""Charge without a unit.

If a body may hold any amount of electricity and may gain or lose any amount, the charges found on one small
body over some hours are real numbers with no preferred spacing.  Divide them by any fixed amount u.  When
the quotients range over several units, nothing distinguishes one part of the interval between two whole
numbers from another, so the distance of a quotient from the nearest whole number is spread evenly between
-1/2 and 1/2, and its mean square is

    integral of x^2 over (-1/2, 1/2) = 1/12.

With N quotients the mean square found in one experiment scatters about 1/12 by sqrt((1/80 - 1/144) / N)
(the fourth moment of the even spread is 1/80); that is the stated uncertainty.  When all the charges are
below one unit the argument does not apply (the quotients are then simply small), and the theory declines.
"""
import math

from pe_theory import Abstain, observable


@observable("charge.drop_ladder_integrality")
def drop_ladder_integrality(inputs, ctx):
    states = inputs["number_of_states"]
    span = inputs["largest_quotient"] - inputs["smallest_quotient"]
    if states < 1:
        raise Abstain("no state of charge was measured")
    if inputs["largest_quotient"] < 1.0 or span < 1.0:
        raise Abstain("the charges do not span one unit: no even spread between whole numbers can be claimed")
    mean_square = 1.0 / 12.0
    scatter = math.sqrt((1.0 / 80.0 - 1.0 / 144.0) / states)
    return {"mean_square_distance_from_whole_numbers": mean_square}, {"sigma": {"mean_square_distance_from_whole_numbers": scatter}}
