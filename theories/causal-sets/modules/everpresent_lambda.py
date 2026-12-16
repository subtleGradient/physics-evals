"""The causal-set estimate of the cosmological constant (Sorkin 1987-1991; Ahmed, Dodelson, Greene and Sorkin 2002).

Space-time is a locally finite partial order with one element per Planck four-volume.  The number of elements N
is held fixed in the sum over histories, which makes the four-volume V conjugate to the cosmological constant;
a Lorentz-invariant correspondence between N and V is a Poisson process, so V is uncertain by sqrt(V) and

    Delta Lambda ~ 1 / Delta V ~ 1 / sqrt(V)                                  (astro-ph/0209274, Eq. 1)

about a mean that is ASSUMED to be zero (a postulate; the papers say so).  In the form with the units written
out (Surya, arXiv:1903.11544, Eq. 99, p.69): every element contributes +-hbar to the action, the action per
unit volume is the cosmological term, and with the discreteness length equal to the Planck length l_p

    Lambda ~ +- (hbar / l_p^2) / sqrt(V),        i.e. an energy density of +- alpha c^4 / (G sqrt(V)),

where alpha = 1 for exactly +-hbar per element.  V is the four-volume of the past light cone (astro-ph/0209274,
Eq. 3).  This module evaluates it for a matter-dominated expansion a ~ t^(2/3) of age t0 = 2 / (3 H0):

    V = (4 pi / 3) Int_0^t0 c dt' a(t')^3 [c Int_t'^t0 dt'' / a(t'')]^3 = 108 pi B(9, 4) (c t0)^4,

B the Euler beta function, so V H0^4 / c^4 = 0.0339.  The density is then a Gaussian random number of mean zero
and standard deviation alpha H0^2 / (G sqrt(0.0339)), which is 45 alpha times the critical density.  Asked for a
magnitude, the module returns the mean of the absolute value, sd * sqrt(2/pi), and states the spread of the
absolute value, sd * sqrt(1 - 2/pi), as the theory's own uncertainty: the theory predicts a distribution, and
the sign is not predicted.

Not computed: the effect of the cosmological term on its own history (the simulations of the 2002 paper do
this), radiation, and the inhomogeneity of the fluctuations, which is the model's known problem (1903.11544 p.70).
"""
import math

from pe_theory import observable

BETA_9_4 = math.gamma(9) * math.gamma(4) / math.gamma(13)
AGE_TIMES_HUBBLE = 2 / 3                                   # matter-dominated expansion
LIGHT_CONE_VOLUME_IN_HUBBLE_UNITS = 108 * math.pi * BETA_9_4 * AGE_TIMES_HUBBLE ** 4      # V H0^4 / c^4
MEAN_OF_MAGNITUDE = math.sqrt(2 / math.pi)                 # E|x| for a unit Gaussian
SPREAD_OF_MAGNITUDE = math.sqrt(1 - 2 / math.pi)           # standard deviation of |x|


def density_spread_kg_m3(hubble_km_s_mpc, ctx):
    """Standard deviation of the dark-energy density (as a mass density) today."""
    rate = hubble_km_s_mpc * 1e3 / (1e6 * ctx.constants["pc"])
    return ctx.parameters["action_per_element_over_hbar"] * rate ** 2 / (ctx.constants["G"] * math.sqrt(LIGHT_CONE_VOLUME_IN_HUBBLE_UNITS))


@observable("cosmo.dark_energy_density")
def dark_energy_density(inputs, ctx):
    spread = density_spread_kg_m3(inputs["hubble_constant_km_s_mpc"], ctx)
    return ({"dark_energy_density_kg_m3": MEAN_OF_MAGNITUDE * spread},
            {"sigma": {"dark_energy_density_kg_m3": SPREAD_OF_MAGNITUDE * spread}})
