"""The second pass over the historical sources, thermal pack (evals/thermal/hist-*).  Owner: pk-eras2.

Classical thermodynamics of the first and second laws; no constant of nature is taken in.

Specific heat of a saturated vapour.  Along the boiling curve the heat of vaporization is L = h1 - h2, the
difference of the enthalpies per unit mass of vapour (1) and liquid (2), each a function of T and p, with p
following the curve.  With dh = cp dT + [v - T (dv/dT)_p] dp (first and second laws),

    dL/dT = (cp)1 - (cp)2 + [(v1 - v2) - T ((dv1/dT)_p - (dv2/dT)_p)] dp/dT,

and with Clausius-Clapeyron, dp/dT = L / (T (v1 - v2)):

    (cp)1 = (cp)2 + dL/dT - L/T + L/(v1 - v2) [(dv1/dT)_p - (dv2/dT)_p].

Every term is a heat per unit mass per degree in whatever unit L is given, so no mechanical equivalent enters.

The mechanical equivalent of heat from a gas (Mayer 1842).  For a gas with p v = R T / m whose energy depends
on temperature only, sound is adiabatic, c^2 = gamma R T / m, so the measured sound gives the ratio of the
specific heats, gamma = m c^2 / (R T).  The first law gives cp - cv = R / m in mechanical units.  With cp
measured in calories, cv = cp / gamma, and the work J equivalent to one calorie follows from

    J (cp - cp / gamma) = R / m,        J = R / (m cp (1 - 1/gamma)).
"""
from pe_theory import Abstain, observable


@observable("phase.vapour_specific_heat")
def vapour_specific_heat(inputs, ctx):
    temperature = inputs["temperature_k"]
    heat = inputs["latent_heat_cal_g"]
    volume_change = inputs["vapour_volume_cm3_g"] - inputs["liquid_volume_cm3_g"]
    if temperature <= 0 or volume_change == 0:
        raise Abstain("the temperature must be positive and the two phases must differ in volume")
    expansion_difference = inputs["vapour_expansion_cm3_g_k"] - inputs["liquid_expansion_cm3_g_k"]
    difference = inputs["latent_heat_slope_cal_g_k"] - heat / temperature + heat / volume_change * expansion_difference
    return {"vapour_specific_heat_cal_g_k": inputs["liquid_specific_heat_cal_g_k"] + difference}


@observable("heat.mechanical_equivalent_from_gas")
def mechanical_equivalent_from_gas(inputs, ctx):
    heat = inputs["specific_heat_constant_pressure_cal_g_k"]
    weight, gas_constant = inputs["molar_mass_g_mol"], inputs["gas_constant_erg_mol_k"]
    sound, temperature = inputs["sound_speed_cm_s"], inputs["temperature_k"]
    if min(heat, weight, gas_constant, sound, temperature) <= 0:
        raise Abstain("the five measured quantities are positive")
    ratio = weight * sound ** 2 / (gas_constant * temperature)           # cp / cv from adiabatic sound
    if ratio <= 1.0:
        raise Abstain("the sound is not faster than isothermal sound: no positive difference of specific heats")
    return {"erg_per_calorie": gas_constant / (weight * heat * (1.0 - 1.0 / ratio))}
