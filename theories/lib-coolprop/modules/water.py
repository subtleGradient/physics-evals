"""Adapter: the two water questions of the matter pack put to CoolProp.

CoolProp's fluid 'Water' is the IAPWS-95 formulation (one Helmholtz free energy fitted to the measured
properties of water).  The adapter gives it the temperature and the pressure of the eval and reads the
property asked.  The eval's other inputs (density, heat capacities, expansion coefficient, latent heat,
volume change) are not used: the library has its own.  The questions do not name the fluid; this row
answers for water, whatever state is described.
"""
from CoolProp.CoolProp import PropsSI
from pe_theory import Abstain, observable


@observable("fluid.sound_speed")
def sound_speed(inputs, ctx):
    try:
        speed = PropsSI("speed_of_sound", "T", float(inputs["temperature_k"]), "P", float(inputs["pressure_pa"]), "Water")
    except ValueError as error:
        raise Abstain(f"outside the range of CoolProp's water: {str(error)[:120]}") from None
    return {"sound_speed_m_s": float(speed)}


@observable("phase.coexistence_slope")
def coexistence_slope(inputs, ctx):
    try:
        slope = PropsSI("d(P)/d(T)|sigma", "T", float(inputs["temperature_k"]), "Q", 0, "Water")
    except ValueError as error:
        raise Abstain(f"outside the range of CoolProp's water: {str(error)[:120]}") from None
    return {"vapour_pressure_slope_pa_k": float(slope)}
