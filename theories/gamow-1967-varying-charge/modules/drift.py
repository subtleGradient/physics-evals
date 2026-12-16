"""Gamow's variant of Dirac's large-numbers hypothesis (1967): the elementary charge grows with the age of the universe.

Dirac (1937) noticed that the ratio of the electric to the gravitational force between a proton and an
electron, e^2 / (G m_p m_e) ~ 1e39, is of the order of the age of the universe in atomic units, and proposed
that the two stay proportional: G falls as 1/t.  Gamow (1967) pointed out that the same proportionality
holds with G constant if instead e^2 grows as t.  Then, with hbar and c constant,

    alpha = e^2 / (hbar c)  proportional to  t,        alpha-dot / alpha = 1 / t_0 ,

the same at every epoch when expressed as the mean rate between then and now, (alpha_0 - alpha(t)) /
(alpha_0 (t_0 - t)) = 1/t_0.

The age.  The hypothesis takes the age of the universe to be of the order of the Hubble time; the row uses
t_0 = 1/H0 with the H0 handed over by the eval.  (A matter-filled universe has t_0 = 2/(3 H0), which would
make the rate 1.5 times larger.)

All of the history above is recalled from memory; neither paper is on this machine (see the manifest).
"""
from pe_theory import observable


@observable("constants.alpha_drift")
def alpha_drift(inputs, ctx):
    metres_per_mpc = 1.0e6 * ctx.constants["pc"]
    hubble_per_s = inputs["hubble_constant_km_s_mpc"] * 1.0e3 / metres_per_mpc
    return {"alpha_dot_over_alpha_per_yr": hubble_per_s * ctx.constants["julian_year"]}
