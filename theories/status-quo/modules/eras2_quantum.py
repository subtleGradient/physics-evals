"""The second pass over the historical sources, quantum pack (evals/quantum/millikan-charge-quantization).  Owner: pk-eras2.

Charge in the status quo is carried by particles.  Every particle that can be isolated carries a whole number
of elementary charges e (the electron -1, the proton +1, nuclei and ions whole numbers; quarks carry thirds and
are confined).  A drop of oil is a collection of such particles, so its total charge is a whole number of e,
and when it catches an ion from the air its charge changes by a whole number of e: by one, for the singly
charged ions that X-rays or radium make in air, which is the smallest change that can be seen.  Every total
divided by the smallest change is therefore a whole number, and its distance from the nearest whole number is
zero in a perfect measurement.

If all the charges asked about are below one unit of the smallest change, the premise of the question
contradicts this (a drop cannot hold less than one e and not zero), and the status quo declines.  No literal
below is a measured number: the answer is the integer zero.
"""
from pe_theory import Abstain, observable


@observable("charge.drop_ladder_integrality")
def drop_ladder_integrality(inputs, ctx):
    if inputs["number_of_states"] < 1:
        raise Abstain("no state of charge was measured")
    if inputs["largest_quotient"] < 1.0:
        raise Abstain("charges all below the smallest change cannot occur if charge comes in units of it")
    return {"mean_square_distance_from_whole_numbers": 0.0}
