"""The Casimir force between parallel plates in quantum electrodynamics.  Turn 5 (invalidation evals).

The chain (Casimir 1948):

  1. Each mode of the quantized electromagnetic field has zero-point energy hbar omega / 2.
  2. Between two ideal conductors a gap d apart, the modes normal to the plates are restricted to k_z = n pi / d.
  3. The difference between the zero-point energy with the plates at d and with them far apart, regularized
     (any cut-off above the plasma frequency drops out), is E/A = -pi^2 hbar c / (720 d^3).
  4. The pressure is -d(E/A)/dd = -pi^2 hbar c / (240 d^4): an attraction with K = pi^2 hbar c / 240.

Approximations: ideal conductors (the finite conductivity of a real metal lowers the force by of order 10 % at
half a micrometre; not computed) and zero temperature (the thermal correction at 300 K and 1 micrometre is a few
per cent; not computed).  Hence the answer does not depend on the metal, the gap or the temperature.
"""
import math

from pe_theory import Abstain, observable


@observable("casimir.force_coefficient")
def casimir_coefficient(inputs, ctx):
    if inputs.get("geometry") != "parallel plates":
        raise Abstain("only the parallel-plate geometry is implemented")
    hbar, c = ctx.constants["hbar"], ctx.constants["c"]
    return {"force_coefficient_n_m2": math.pi ** 2 * hbar * c / 240.0}
