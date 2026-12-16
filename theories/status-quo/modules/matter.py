"""Equilibrium thermodynamics of ordinary matter in bulk (evals/matter).

No constants, no parameters and no model of any substance: both answers are identities between
measurable response functions, consequences of the first and second laws for a simple fluid
(one whose equilibrium states are fixed by two variables).  The inputs carry all the chemistry.
"""
import math

from pe_theory import Abstain, observable


@observable("phase.coexistence_slope")
def coexistence_slope(inputs, ctx):
    """Clausius-Clapeyron.  Two phases coexist where their Gibbs energies per unit mass are equal,
    g_1(T, p) = g_2(T, p).  Along the line d g_1 = d g_2 with dg = -s dT + v dp, so
    dp/dT = (s_2 - s_1)/(v_2 - v_1), and the heat of the reversible transition at constant T and p
    is L = T (s_2 - s_1):

        dp/dT = L / (T (v_2 - v_1)).
    """
    temperature = inputs["temperature_k"]
    volume_change = inputs["volume_change_m3_kg"]
    if temperature <= 0 or volume_change == 0:
        raise Abstain("no coexistence slope: the temperature must be positive and the two phases must differ in volume")
    return {"vapour_pressure_slope_pa_k": inputs["latent_heat_j_kg"] / (temperature * volume_change)}


@observable("fluid.sound_speed")
def sound_speed(inputs, ctx):
    """Adiabatic sound (Laplace).  Linearized mass and momentum conservation of a fluid without
    dissipation give a wave equation with w^2 = (dp/d rho) taken along the path the fluid elements
    follow; heat has no time to flow over a wavelength, so the path is one of constant entropy.

    Two identities turn that derivative into the given quantities:
        (dp/d rho)_s = (cp/cv) (dp/d rho)_T                      (ratio of the two compressibilities)
        cp - cv = T alpha^2 / (rho kappa_T),  kappa_T = 1/(rho (dp/d rho)_T)   (Mayer's relation, general form)
    hence
        w^2 = cp (cp - cv) / (cv T alpha^2).
    Pressure and density are not needed once alpha is given.  For an ideal gas (alpha = 1/T,
    cp - cv = R/M) this is gamma R T / M.
    """
    temperature, alpha = inputs["temperature_k"], inputs["thermal_expansion_per_k"]
    cp, cv = inputs["cp_j_kg_k"], inputs["cv_j_kg_k"]
    if alpha == 0 or cp <= cv or cv <= 0 or temperature <= 0:
        raise Abstain("the identity is indeterminate here (alpha = 0 with cp = cv, as in water at its density maximum): "
                      "the isothermal compressibility would have to be given")
    return {"sound_speed_m_s": math.sqrt(cp * (cp - cv) / (cv * temperature)) / abs(alpha)}
