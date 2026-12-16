"""The abelian vector-gluon model: quarks with three charges, a neutral spin-1 force quantum.

Postulates (the model the LEP experiments used as the alternative to SU(3); values from memory):
  P1. Quarks are spin-1/2 and come in three copies ("colours"), as the e+ e- -> hadrons rate requires.
  P2. The force between them is carried by a massless spin-1 quantum that couples to each copy with unit
      charge and carries no charge itself: an abelian gauge theory, like electrodynamics.
      In the usual vocabulary: C_F = 1, C_A = 0, T_F = 3 (one unit for each of the three copies).

Consequences computed here.

qcd.colour_factors
    C_A/C_F = 0 and T_F/C_F = 3.  Only ratios are physical; in the normalisation T_F = t the factors are
    C_A = 0 and C_F = t/3.

collider.three_jet_fraction  (our calculation from P1-P2; no paper is known to us that printed it)
    Lowest order: a three-jet event is quark + antiquark + one quantum.  With x_i = 2 E_i / sqrt(s) and the
    JADE rule for massless partons (a pair ij is resolved when 1 - x_k > y_cut),
        R3 = (C_F alpha / 2 pi) A(y_cut),
        A(y) = integral of (x1^2 + x2^2) / ((1 - x1)(1 - x2)) over 1 - x1 > y, 1 - x2 > y, x1 + x2 - 1 > y,
    the same matrix element as for photon emission.  A is integrated numerically.  The reference
    measurement fixes alpha at the reference energy.  The coupling then runs as in electrodynamics,
    because a neutral quantum is screened and not anti-screened (one loop, beta coefficient from memory):
        d(1/alpha) / d ln(E^2) = -(4/3) T_F n_f / (4 pi) = -n_f / pi     for T_F = 3,
    so the coupling and the three-jet fraction GROW with energy.  Above the energy where the lowest-order
    fraction would pass 100 percent the answer is 100: the model has become strongly coupled and says
    that essentially every event is multi-jet.  No uncertainty is stated: the lowest-order formula is
    known to miss tens of percent of the rate, which shifts the inferred coupling, not the direction.
"""
import math

import numpy as np
from scipy import integrate

from pe_theory import observable

C_F, C_A, T_F = 1.0, 0.0, 3.0
FLAVOURS = 5            # quark species lighter than half the collision energy, for every energy above 10.6 GeV


def lowest_order_shape(ycut):
    """A(y_cut): the three-parton phase-space integral of the vector-emission matrix element (JADE rule)."""
    def integrand(x2, x1):
        return (x1 * x1 + x2 * x2) / ((1.0 - x1) * (1.0 - x2))
    value, _ = integrate.dblquad(integrand, 2.0 * ycut, 1.0 - ycut, lambda x1: 1.0 + ycut - x1, lambda x1: 1.0 - ycut)
    return value


@observable("qcd.colour_factors")
def colour_factors(inputs, ctx):
    count = len(np.atleast_1d(inputs["sqrt_s_gev"]))
    scale = float(inputs.get("tf_normalisation", T_F)) / T_F
    available = {"ca_over_cf": C_A / C_F, "tf_over_cf": T_F / C_F, "ca": C_A * scale, "cf": C_F * scale}
    return {name: [available[name]] * count for name in ctx.outputs if name in available}


@observable("collider.three_jet_fraction")
def three_jet_fraction(inputs, ctx):
    energies = np.atleast_1d(np.asarray(inputs["sqrt_s_gev"], dtype=float))
    reference = float(inputs["reference_sqrt_s_gev"])
    shape = lowest_order_shape(float(inputs["ycut"]))
    alpha_reference = 2.0 * math.pi * float(inputs["reference_three_jet_percent"]) / 100.0 / (C_F * shape)
    slope = (11.0 / 3.0 * C_A - 4.0 / 3.0 * T_F * FLAVOURS) / (4.0 * math.pi)      # negative: the coupling grows
    inverse = 1.0 / alpha_reference + slope * np.log(energies ** 2 / reference ** 2)
    fraction = np.full(len(energies), 100.0)
    running = inverse > 0
    fraction[running] = np.minimum(100.0, 100.0 * C_F * shape / (2.0 * math.pi) / inverse[running])
    return {"three_jet_percent": fraction}
