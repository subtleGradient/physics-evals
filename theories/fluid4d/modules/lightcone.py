"""What needs only the one light cone (P2, P4), asked by the electromagnetism pack.

The model has no electric charge and no electromagnetic field of its own.  It does say that light is an
excitation on the same cone as everything else, so questions that are kinematics of that cone have an
answer: special relativity's.  Aberration and the delay of a signal are run from the status quo's module.
Light in moving water is written here, because the status quo's version sits in a module of quantum answers
this model does not have; it is the same calculation and is declared as the status quo's.
"""
from pe_theory import borrow, observable

borrow("status-quo", "modules/history_em.py", exclude=["em.force_law_exponent", "em.light_speed_from_units_ratio"])


@observable("light.moving_medium_fringe_shift")
def moving_medium_fringe_shift(inputs, ctx):
    # In the water's rest frame light of index n moves at c/n.  Adding the water's speed w by the composition
    # law of the cone, to first order, and allowing for the Doppler-shifted wavelength in that frame:
    # u = c/n + k w,  k = 1 - 1/n^2 - (L/n) dn/dL.  Two beams, with and against the flow; reversal doubles it.
    c, index, wavelength = ctx.constants["c"], inputs["refractive_index"], inputs["wavelength_m"]
    micrometre = 1e-6
    k = 1 - 1 / index ** 2 - wavelength / micrometre / index * inputs["dispersion_dn_dlambda_per_um"]
    u = c / index
    return {"fringe_displacement_on_reversal": [
        2 * (length / (u - k * w) - length / (u + k * w)) * c / wavelength
        for length, w in zip(inputs["column_length_m"], inputs["medium_speed_m_s"])]}
