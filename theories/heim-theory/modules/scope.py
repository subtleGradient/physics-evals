"""Heim theory: declined, with the reason.

No source of the theory is on this machine.  The upload folder holds two experimental papers by Tajmar
and collaborators on signals near rotating superconductors and cold rings.
"""
from pe_theory import Abstain, observable

REASONS = {
    "particle.mass": ("Heim's mass formula is not in any source on this machine; the two papers filed under this theory are "
                     "Tajmar's laboratory experiments on rotating rings, which do not state it"),
    "gyro.precession": ("the gyroscope signals reported near rotating cold rings (Tajmar et al., arXiv:0806.2271) are a laboratory "
                       "anomaly; the eval is Gravity Probe B in Earth orbit, for which the papers on this machine give no "
                       "Heim-theory prediction"),
}


def decline(reason):
    def answer(inputs, ctx):
        raise Abstain(reason)
    return answer


for name, reason in REASONS.items():
    observable(name)(decline(reason))
