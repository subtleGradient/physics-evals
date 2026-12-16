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


@observable("brownian.charge_per_mol")
def brownian_charge_per_mol(inputs, ctx):
    """The Einstein relation on a charged drop, with the drop's size and the gas's viscosity eliminated.

    A particle in a fluid at temperature T, on which a steady force f produces the steady speed f / K, diffuses
    with D = k T / K (the osmotic pressure of a suspension balances the drift: Einstein 1905), whatever the
    particle and whatever K; in one dimension the mean square displacement in the time tau is 2 D tau.  An
    elementary charge e in the field F changes the speed by (v1 + v2)_0 = e F / K.  Eliminating K:

        mean dx^2 = 2 k T (v1 + v2)_0 tau / (e F),    so    R T (v1 + v2)_0 tau * 2 / (F mean dx^2) = R e / k = N e,

    and with (mean |dx|)^2 = (2 / pi) mean dx^2 for a Gaussian displacement the combination asked for,
    (4 / pi) R T (v1 + v2)_0 tau / (F (mean |dx|)^2), is N e: the number of molecules in a mol times the
    elementary charge.  Ions in solution carry whole multiples of the same e, and a gram-equivalent is N
    elementary charges (Faraday's laws), so N e is the electrolytic charge per mol that the question supplies.
    Nothing else enters: the answer is the input.
    """
    charge = inputs["electrolysis_charge_per_mol_esu"]
    if charge <= 0:
        raise Abstain("the electrolytic charge per mol is positive")
    return {"brownian_charge_per_mol_esu": charge}


@observable("ions.drift_pressure_over_diffusion")
def ion_drift_pressure_over_diffusion(inputs, ctx):
    """Drift against diffusion for a dilute gas of ions (Nernst 1888, Townsend 1899, Einstein 1905).

    In a field X the ions settle to a density n(x) in which diffusion cancels drift: D dn/dx = n u X.  In
    equilibrium at temperature T the density follows Boltzmann's law, n proportional to exp(e X x / k T), so
    u / D = e / (k T) for ions of charge e, whatever their size.  The gas itself has P = N k T with N molecules
    per unit volume, so

        u P / D = N e.

    Ions made in a gas by Roentgen rays carry one elementary charge, and so does the hydrogen ion in
    electrolysis; N e is therefore the electrolytic charge for as many hydrogen atoms as the unit volume of
    gas has molecules, which the question supplies.  The answer is the input.  It is the same relation as
    brownian_charge_per_mol above, for a carrier of molecular size.
    """
    charge = inputs["electrolysis_charge_per_cm3_esu"]
    if charge <= 0:
        raise Abstain("the electrolytic charge per unit volume is positive")
    return {"ion_drift_pressure_over_diffusion_esu_cm3": charge}
