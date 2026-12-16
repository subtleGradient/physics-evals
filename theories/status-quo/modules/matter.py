"""Thermodynamics and continuum mechanics of ordinary matter in bulk (evals/matter).

No constants and no parameters.  The two fluid answers are identities between measurable response
functions, consequences of the first and second laws for a simple fluid (one whose equilibrium
states are fixed by two variables); the inputs carry all the chemistry.  The viscoelastic answer
is of another kind: a constitutive model (Maxwell's), postulated, and known to be an idealization.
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


@observable("viscoelastic.shear_loss_peak")
def shear_loss_peak(inputs, ctx):
    """Maxwell's model of a viscous liquid: an elastic element of modulus G_inf in series with a
    viscous one of viscosity eta, so that the strain rate is the sum (d sigma/dt)/G_inf + sigma/eta.
    For a strain oscillating at angular frequency w the complex modulus is

        G(w) = G_inf i w tau / (1 + i w tau),   tau = eta / G_inf,

    whose imaginary part G_inf w tau / (1 + w^2 tau^2) is largest at w tau = 1.  In frequency,
    f = 1 / (2 pi tau).  One relaxation time is an assumption, not a result: continuum mechanics
    does not give the spectrum of a liquid, and measured loss peaks are broader than this one.
    """
    times = inputs["viscosity_over_shear_modulus_s"]
    times = times if isinstance(times, list) else [times]
    if any(time <= 0 for time in times):
        raise Abstain("the Maxwell time must be positive")
    return {"shear_loss_peak_frequency_hz": [1.0 / (2.0 * math.pi * time) for time in times]}
