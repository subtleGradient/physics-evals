"""Scalar-tensor-vector gravity below the scale of galaxies: declined, and why.

The law of modules/law.py with the galaxy values of M0 and r0 would give, far inside r0, an extra
acceleration G0 sqrt(M0 M) / (2 r0^2) that is the same at every distance (3.5e-16 m/s^2 for the Sun)
and a boost of 4e-5 in a wide binary.  But the paper does not claim the galaxy values there.  It says
(arXiv:gr-qc/0506021, PDF p.14) that the range must vary, 1/r0 decreasing "from a value for the inner
planets of the solar system, consistent with solar system observations, to a small value corresponding
to r0 for the galaxy fits", that these variations "are required to guarantee consistency with solar
system observations", and it "chooses" the solar-system strength of the Yukawa term to satisfy a bound
(Eq. 71, PDF p.11).  No value and no rule is printed.  With a shorter range at small scales the law
would tend to G_infinity, not G0, inside a binary; with a smaller strength it would not.  The answer to
each question below is therefore whatever the unprinted running makes it.
"""
from pe_theory import Abstain, observable

RUNNING = ("arXiv:gr-qc/0506021 says its two parameters run between the solar system and galaxies (PDF p.14) and prints "
           "values for galaxies, dwarf galaxies and clusters only; ")


@observable("binary.gravity_boost")
def gravity_boost(inputs, ctx):
    raise Abstain(RUNNING + "at thousands of astronomical units the law gives anything between Newton's constant and "
                  "G_infinity depending on the unprinted range")


@observable("orbit.anomalous_acceleration")
def anomalous_acceleration(inputs, ctx):
    raise Abstain(RUNNING + "in the solar system the strength of the Yukawa term is chosen to satisfy the observational "
                  "bound (Eq. 71), which is not a prediction")


@observable("gravity.inverse_square_deviation_range")
def deviation_range(inputs, ctx):
    raise Abstain(RUNNING + "the range of the Yukawa term at laboratory scales is not given")


@observable("gw.potential_delay")
def potential_delay(inputs, ctx):
    raise Abstain("arXiv:gr-qc/0506021 says nothing on gravitational waves; Boran et al. (arXiv:1710.06168) class the "
                  "theory as a dark matter emulator excluded by GW170817, which its author disputes; not decided here")
