"""The Peng-Robinson cubic equation of state, from the library "thermo", answering the two questions about water.

Peng-Robinson (1976) is the equation of state inside most process simulators: three numbers per
substance (critical temperature, critical pressure, acentric factor) and an ideal-gas heat capacity.
It was made for hydrocarbons in refineries and gas plants and is known to be poor for the density of
liquids, worst for polar ones such as water.  It is asked here exactly where it is weak, to show what an
engineering model does outside the range it was built for.  Nothing is computed in the adapter: the
library flashes the state and returns the speed of sound; the slope of the vapour-pressure curve is a
central difference of the library's bubble-point pressure.

The requests do not name the fluid; the adapter assumes water (the evals say so in their titles) and
checks only that the density given is within a quarter of the equation's own, since the equation's own
liquid density is 15 % off.
"""
from pe_theory import observable, Abstain

try:
    from thermo import ChemicalConstantsPackage, PRMIX, CEOSLiquid, CEOSGas, FlashPureVLS
except Exception as error:  # the virtualenv is absent
    FlashPureVLS = None
    _WHY = f"library not installed: thermo ({type(error).__name__}); see docs/ENGINEERING.md"

STEP_K = 0.01         # half-width of the central difference along the saturation line
_FLASHER = {}


def _water():
    if FlashPureVLS is None:
        raise Abstain(_WHY)
    if "water" not in _FLASHER:
        constants, correlations = ChemicalConstantsPackage.from_IDs(["water"])
        critical = dict(Tcs=constants.Tcs, Pcs=constants.Pcs, omegas=constants.omegas)
        liquid = CEOSLiquid(PRMIX, HeatCapacityGases=correlations.HeatCapacityGases, eos_kwargs=critical)
        gas = CEOSGas(PRMIX, HeatCapacityGases=correlations.HeatCapacityGases, eos_kwargs=critical)
        _FLASHER["water"] = FlashPureVLS(constants, correlations, gas=gas, liquids=[liquid], solids=[])
    return _FLASHER["water"]


@observable("fluid.sound_speed")
def sound_speed(inputs, ctx):
    state = _water().flash(T=inputs["temperature_k"], P=inputs["pressure_pa"])
    if abs(state.rho_mass() / inputs["density_kg_m3"] - 1.0) > 0.25:
        raise Abstain("out of scope: the adapter knows this question only for water, and the density given is far from the equation's own at this temperature and pressure")
    return {"sound_speed_m_s": state.speed_of_sound_mass()}


@observable("phase.coexistence_slope")
def coexistence_slope(inputs, ctx):
    flasher, temperature = _water(), inputs["temperature_k"]
    try:
        above, below = flasher.flash(T=temperature + STEP_K, VF=0).P, flasher.flash(T=temperature - STEP_K, VF=0).P
    except Exception as problem:
        raise Abstain(f"out of scope: no liquid-vapour coexistence in the equation at this temperature ({type(problem).__name__})")
    return {"vapour_pressure_slope_pa_k": (above - below) / (2.0 * STEP_K)}
