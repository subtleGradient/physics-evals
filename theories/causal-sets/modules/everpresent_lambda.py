"""The size of the cosmological term in causal set theory: an order of magnitude with a spread.

The argument (Sorkin; Ahmed, Dodelson, Greene and Sorkin 2002, Sec. II; Zwane, Afshordi and Sorkin
2018, Eqs. 2.1-2.4), in units 8 pi G = hbar = c = 1:

    N ~ V +- sqrt(V)             number of elements against four-volume, Poisson
    Delta Lambda x Delta V ~ 1   Lambda and V conjugate
    =>  Delta Lambda ~ 1/sqrt(V)
    <Lambda> = 0                 assumed
    V ~ H^-4                     "roughly the fourth power of the Hubble radius"
    =>  Lambda ~ H^2 = rho_critical / 3

Restoring units, a vacuum mass density of standard deviation  s = coefficient x H0^2 / (8 pi G),
zero mean, Gaussian (the authors drive it with a Gaussian random walk, Ahmed Eq. 5).

The eval asks for the magnitude.  The absolute value of a zero-mean Gaussian has median
Phi^-1(3/4) s = 0.674 s, and 68% of its probability between 0.20 s and 1.41 s.  The answer is the
median; the stated uncertainty is half that range in the logarithm (0.42 dex), handed to the
harness as a linear sigma at the answer (the harness converts back: sigma / (answer ln 10)).
The uncertainty is the theory's own: it is the spread of the distribution the theory postulates,
not an allowance for an effect it leaves out.

Not done here: the authors' simulation (Ahmed Eqs. 3-6), in which V is the volume of the past light
cone, the walk has an amplitude alpha, and Lambda feeds back on the expansion.
"""
import math
from statistics import NormalDist

from pe_theory import observable


def half_normal_quantile(probability):
    """x such that |xi| < x with the given probability, xi a standard normal variable."""
    return NormalDist().inv_cdf((1 + probability) / 2)


@observable("cosmo.dark_energy_density")
def dark_energy_density(inputs, ctx):
    c, gravitation, hbar = ctx.constants["c"], ctx.constants["G"], ctx.constants["hbar"]
    hubble_per_s = inputs["hubble_constant_km_s_mpc"] * 1e3 / (1e6 * ctx.constants["pc"])
    deviation = ctx.parameters["lambda_fluctuation_coefficient"] * hubble_per_s ** 2 / (8 * math.pi * gravitation)
    planck_density = c ** 5 / (hbar * gravitation ** 2)
    one_sigma = math.erf(1 / math.sqrt(2))                       # probability within one standard deviation
    low, high = half_normal_quantile((1 - one_sigma) / 2), half_normal_quantile((1 + one_sigma) / 2)
    answer = half_normal_quantile(1 / 2) * deviation / planck_density
    log_half_range = (math.log10(high) - math.log10(low)) / 2
    return ({"vacuum_density_planck_units": answer},
            {"sigma": {"vacuum_density_planck_units": log_half_range * math.log(10) * answer}})
