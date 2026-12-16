"""CoolProp answering the questions about water and air.

Nothing is computed here: each function builds the state the request describes and reads one property
from CoolProp's reference equation of state for that fluid (water: IAPWS-95; air: Lemmon et al. 2000).
The requests about water do not name the fluid, so the adapter assumes water (the evals say so in their
titles) and checks that assumption against the inputs; where the inputs are not water's it declines.
"""
from pe_theory import observable, Abstain

try:
    import CoolProp
    from CoolProp.CoolProp import PropsSI, AbstractState
except Exception as error:  # the virtualenv is absent
    CoolProp = None
    _WHY = f"library not installed: CoolProp ({type(error).__name__}); see docs/ENGINEERING.md"

TOLERANCE = 0.01      # how far an input may be from water's own value before the adapter says "this is not water"


def _need():
    if CoolProp is None:
        raise Abstain(_WHY)


@observable("fluid.sound_speed")
def sound_speed(inputs, ctx):
    _need()
    temperature, pressure, density = inputs["temperature_k"], inputs["pressure_pa"], inputs["density_kg_m3"]
    own = PropsSI("D", "T", temperature, "P", pressure, "Water")
    if abs(own / density - 1.0) > TOLERANCE:
        raise Abstain("out of scope: the adapter knows this question only for water, and the density given is not water's at this temperature and pressure")
    return {"sound_speed_m_s": PropsSI("A", "T", temperature, "P", pressure, "Water")}


@observable("phase.coexistence_slope")
def coexistence_slope(inputs, ctx):
    _need()
    temperature = inputs["temperature_k"]
    state = AbstractState("HEOS", "Water")
    if not (state.Ttriple() < temperature < state.T_critical()):
        raise Abstain("out of scope: no liquid-vapour coexistence of water at this temperature")
    state.update(CoolProp.QT_INPUTS, 1.0, temperature)
    vapour_h, vapour_v = state.hmass(), 1.0 / state.rhomass()
    slope = state.first_saturation_deriv(CoolProp.iP, CoolProp.iT)
    state.update(CoolProp.QT_INPUTS, 0.0, temperature)
    latent, volume = vapour_h - state.hmass(), vapour_v - 1.0 / state.rhomass()
    if abs(latent / inputs["latent_heat_j_kg"] - 1.0) > TOLERANCE or abs(volume / inputs["volume_change_m3_kg"] - 1.0) > TOLERANCE:
        raise Abstain("out of scope: the adapter knows this question only for water, and the latent heat or volume change given is not water's at this temperature")
    return {"vapour_pressure_slope_pa_k": slope}


@observable("gas.sound_speed")
def gas_sound_speed(inputs, ctx):
    _need()
    if str(inputs.get("gas", "")).lower() != "air":
        raise Abstain("out of scope: the adapter maps only the label 'air' to a CoolProp fluid")
    return {"sound_speed_m_s": PropsSI("A", "P", inputs["pressure_pa"], "D", inputs["density_kg_m3"], "Air")}
