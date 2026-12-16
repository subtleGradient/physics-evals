"""The industrial steam tables (IAPWS-IF97) answering the two questions about water.

IF97 is the formulation that steam-turbine and power-plant calculations are contractually done with: a
set of fast polynomial fits, region by region, to the scientific formulation IAPWS-95 (which is itself a
fit to measurements).  It is evaluated here by the Python package "iapws".  The requests do not name the
fluid, so the adapter assumes water (the evals say so in their titles) and declines when the density or
the latent heat given is not water's.
"""
from pe_theory import observable, Abstain

try:
    from iapws import IAPWS97
except Exception as error:  # the virtualenv is absent
    IAPWS97 = None
    _WHY = f"library not installed: iapws ({type(error).__name__}); see docs/ENGINEERING.md"

TOLERANCE = 0.01      # how far an input may be from water's own value before the adapter says "this is not water"
STEP_K = 0.01         # half-width of the central difference along the saturation line


@observable("fluid.sound_speed")
def sound_speed(inputs, ctx):
    if IAPWS97 is None:
        raise Abstain(_WHY)
    state = IAPWS97(T=inputs["temperature_k"], P=inputs["pressure_pa"] / 1e6)       # the package works in MPa
    if abs(state.rho / inputs["density_kg_m3"] - 1.0) > TOLERANCE:
        raise Abstain("out of scope: the adapter knows this question only for water, and the density given is not water's at this temperature and pressure")
    return {"sound_speed_m_s": state.w}


@observable("phase.coexistence_slope")
def coexistence_slope(inputs, ctx):
    if IAPWS97 is None:
        raise Abstain(_WHY)
    temperature = inputs["temperature_k"]
    try:
        liquid, vapour = IAPWS97(T=temperature, x=0), IAPWS97(T=temperature, x=1)
        above, below = IAPWS97(T=temperature + STEP_K, x=0), IAPWS97(T=temperature - STEP_K, x=0)
    except Exception as problem:
        raise Abstain(f"out of scope: no liquid-vapour coexistence of water in IF97 at this temperature ({type(problem).__name__})")
    latent = (vapour.h - liquid.h) * 1e3                                            # kJ/kg to J/kg
    if abs(latent / inputs["latent_heat_j_kg"] - 1.0) > TOLERANCE:
        raise Abstain("out of scope: the adapter knows this question only for water, and the latent heat given is not water's at this temperature")
    return {"vapour_pressure_slope_pa_k": (above.P - below.P) * 1e6 / (2.0 * STEP_K)}
