"""Weber's and Neumann's electrodynamics: forces between charges and currents act at a distance, at once.

The force that one electric particle exerts on another depends on their separation and on its first
and second time derivatives at the same instant.  There is no field between them and nothing that
travels.  An oscillating current therefore induces an electromotive force in a distant conductor in
step with itself: the delay is zero whatever the distance and whatever lies between.
"""
from pe_theory import Abstain, observable


@observable("em.propagation_delay")
def propagation_delay(inputs, ctx):
    return {"arrival_delay_s": 0.0}


@observable("em.light_speed_from_units_ratio")
def light_speed_from_units_ratio(inputs, ctx):
    raise Abstain("out of scope: the theory has a velocity constant in its force law and no light; it gives no relation between the two")
