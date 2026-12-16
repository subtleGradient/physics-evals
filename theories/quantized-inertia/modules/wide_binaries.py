"""Quantised inertia on wide binaries: the printed prediction of McCulloch and Lucio (arXiv:1908.01434).
Additive module (fixer-2, session 3, at the request of the reviewer audit-rows-b: the row's own claims block
names wide binaries as the measurement that decides it, and the row had no answer on the two evals).

Adopted as printed (status: postulated), Eq. (13), p.4, for two stars of mass M each at separation d:

    (Delta v_QI)^2 = G M / d + sqrt( G^2 M^2 / d^2 + 8 G M c^2 / Theta ),

against Newton's (Delta v_N)^2 = 2 G M / d (Eq. 5, p.3).  Delta v is the relative speed on a circular orbit, so
the acceleration that holds the pair is (Delta v)^2 / d in both cases and the ratio the evals ask for is

    (Delta v_QI / Delta v_N)^2 = [1 + sqrt(1 + 8 a_QI / g_N)] / 2,      a_QI = 2 c^2 / Theta,

with g_N = G M_total / d^2 = 2 G M / d^2 the eval's input (8 G M c^2 / Theta divided by G^2 M^2 / d^2 is
8 c^2 d^2 / (G M Theta) = 16 c^2 / (Theta g_N) = 8 a_QI / g_N).  The paper's own chain to Eq. (13) is its
Eqs. (10)-(12): the inertial law of this row with the total acceleration taken as 2 v^2 / d + 2 c^2 / Theta.

What is assumed beyond the print: equal masses (the paper's case; the evals give only G M_total / d^2).
The formula has no external-field term: the paper adds one to its MOND formula only (Eq. 7, p.3).  The answer
therefore does not depend on the eval's external field.  Nothing is fitted; Theta is the row's printed number.
"""
import numpy as np
from pe_theory import observable


@observable("binary.internal_acceleration_ratio")
def internal_acceleration_ratio(inputs, ctx):
    minimum = 2.0 * ctx.constants["c"] ** 2 / ctx.parameters["theta_m"]          # a_QI = 2 c^2 / Theta
    newtonian = np.atleast_1d(np.asarray(inputs["internal_newtonian_acceleration_m_s2"], dtype=float))
    ratio = 0.5 * (1.0 + np.sqrt(1.0 + 8.0 * minimum / newtonian))
    return {"log10_acceleration_ratio": [float(value) for value in np.log10(ratio)]}
