"""Adapter: the two water questions of the matter pack put to the Python package iapws.

iapws.IAPWS95 is the IAPWS-95 formulation of the properties of water (one fitted Helmholtz free energy).
The adapter gives it the temperature and the pressure of the eval and reads the property asked; the eval's
other inputs are not used.  The slope of the saturation line is the library's auxiliary saturation equation
(IAPWS95._dPdT_sat), the function the library itself uses.  This row answers for water, whatever state is described.
"""
from iapws import IAPWS95
from pe_theory import Abstain, observable


@observable("fluid.sound_speed")
def sound_speed(inputs, ctx):
    try:
        state = IAPWS95(T=float(inputs["temperature_k"]), P=float(inputs["pressure_pa"]) / 1e6)      # the library takes MPa
        speed = float(state.w)
    except Exception as error:
        raise Abstain(f"outside the range of the IAPWS-95 implementation: {str(error)[:120]}") from None
    if not speed == speed:
        raise Abstain("outside the range of the IAPWS-95 implementation (no state found)")
    return {"sound_speed_m_s": speed}


@observable("phase.coexistence_slope")
def coexistence_slope(inputs, ctx):
    try:
        slope = float(IAPWS95._dPdT_sat(float(inputs["temperature_k"])))                             # MPa/K
    except Exception as error:
        raise Abstain(f"outside the range of the IAPWS-95 implementation: {str(error)[:120]}") from None
    return {"vapour_pressure_slope_pa_k": slope * 1e6}
