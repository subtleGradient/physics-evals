"""Boiling with the vapour taken as a perfect gas (Planck, Treatise on Thermodynamics, sec. 178 and 182).

The exact relation between the specific heats of two coexisting phases (Planck's eq. 115) is

    (cp)1 - (cp)2 = dL/dT - L/T + L/(v1 - v2) [ (dv1/dT)_p - (dv2/dT)_p ].

Neglect the liquid's volume v2 and its expansion, and put v1 = R T / (m p) for the vapour.  Then
(dv1/dT)_p = R / (m p) = v1 / T, the last term becomes L / T, and it cancels the second:

    (cp)1 - (cp)2 = dL/dT.

So the specific heat of the vapour is that of the liquid plus the change of the heat of vaporization with
temperature, and the measured volumes of the question drop out.
"""
from pe_theory import Abstain, observable


@observable("phase.vapour_specific_heat")
def vapour_specific_heat(inputs, ctx):
    return {"vapour_specific_heat_cal_g_k": inputs["liquid_specific_heat_cal_g_k"] + inputs["latent_heat_slope_cal_g_k"]}


@observable("phase.coexistence_slope")
def coexistence_slope(inputs, ctx):
    raise Abstain("the perfect-gas shortcut replaces the measured volume change by R T / (m p); the question gives the "
                  "volume change and neither the pressure nor the molecular weight, so the shortcut has nothing to add")
