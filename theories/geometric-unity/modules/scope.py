"""Geometric Unity (E. Weinstein): two questions declined with the reason.

The only source on this machine is the critique by Nguyen and Polya (2021), which reconstructs the theory
from a recorded lecture.  It finds no computation that leads to a measurable number.
"""
from pe_theory import Abstain, observable

REASONS = {
    "particle.mass": ("Geometric Unity is presented only in a lecture and has no written field content from which a mass "
                     "follows; the critique finds the central operator ill-defined (Nguyen and Polya 2021, Sec. 3.1)"),
    "orbit.perihelion_advance": ("the theory is 'not quantum' and its classical field equations are not stated in a form that gives a "
                                "metric outside a body (Nguyen and Polya 2021, Secs. 2 and 3.4)"),
}


def decline(reason):
    def answer(inputs, ctx):
        raise Abstain(reason)
    return answer


for name, reason in REASONS.items():
    observable(name)(decline(reason))
