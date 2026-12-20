# Copied in turn 5 from theories/status-quo/modules/tabletop.py with only the answers this row gives (cathode_rays.mass_to_charge, light.moving_medium_fringe_shift); the docstring is the original module's.
"""Table-top electromagnetism in the status quo (evals/electromagnetism).  Owner: pk-tabletop.

Five short calculations.  Three are kinematics of light quanta and of special relativity and are
derived here in full; one (magnetization by rotation) rests on two adopted results, named below;
one (the sign of contact charge) is equilibrium thermodynamics with an assumption about its
applicability.  For the charge density of a named polymer the status quo has no calculation and
says so.
"""

from pe_theory import observable


# ---------------------------------------------------------------------------------------------
# Light in a moving medium (Fizeau)
# ---------------------------------------------------------------------------------------------
def drag_coefficient(index, dispersion_per_um, wavelength_um):
    """Special relativity, first order in the speed w of the medium.  In the rest frame of the medium
    light of vacuum wavelength L' has phase velocity c/n(L').  The source is at rest in the laboratory,
    so for light travelling with the medium the frequency in the medium's frame is lower by the factor
    (1 - n w/c): L' = L (1 + n w/c) and n(L') = n + (dn/dL) L n w/c.  Adding velocities,
        u = (c/n' + w)/(1 + w/(c n')) = c/n' + w (1 - 1/n'^2) + O(w^2)
          = c/n + w [1 - 1/n^2 - (L/n) dn/dL].
    The bracket is Fresnel's coefficient plus Lorentz's dispersion term (dn/dL < 0 makes it larger)."""
    return 1.0 - 1.0 / index ** 2 - wavelength_um / index * dispersion_per_um


def fringe_shift_on_reversal(length_m, speed_m_s, index, coefficient, wavelength_m, c):
    """Both beams cross the same length of moving medium, one with the flow and one against; the
    difference of their times is l/(u - k w) - l/(u + k w), u = c/n.  Reversing the flow reverses it,
    so the pattern moves by twice that time difference, times c/lambda fringes."""
    u = c / index
    time_difference = length_m / (u - coefficient * speed_m_s) - length_m / (u + coefficient * speed_m_s)
    return 2.0 * time_difference * c / wavelength_m


@observable("light.moving_medium_fringe_shift")
def moving_medium_fringe_shift(inputs, ctx):
    c = ctx.constants["c"]
    index, wavelength = inputs["refractive_index"], inputs["wavelength_m"]
    k = drag_coefficient(index, inputs["dispersion_dn_dlambda_per_um"], wavelength * 1.0e6)
    shifts = [fringe_shift_on_reversal(length, speed, index, k, wavelength, c)
              for length, speed in zip(inputs["column_length_m"], inputs["medium_speed_m_s"])]
    return {"fringe_displacement_on_reversal": shifts}


# ---------------------------------------------------------------------------------------------
# Cathode rays
# ---------------------------------------------------------------------------------------------
G_PER_EMU_PER_KG_PER_C = 1.0e4       # 1 kg/C = 1000 g per 0.1 emu


@observable("cathode_rays.mass_to_charge")
def cathode_ray_mass_to_charge(inputs, ctx):
    """Cathode rays are electrons pulled out of the cathode and the gas: one kind of particle, whatever
    the gas and whatever the cathode.  At Thomson's speeds (a tenth of the speed of light at most)
    the relativistic increase of the mass is under one percent and is neglected."""
    ratio = ctx.constants["m_e"] / ctx.constants["e"] * G_PER_EMU_PER_KG_PER_C
    return {"mass_to_charge_g_per_emu": [ratio for _ in inputs["gas"]]}
