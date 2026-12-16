"""Gyroscope precession in the Hayashi-Shirafuji theory, after Mao, Tegmark, Guth and Cabi (2007).

In the Einstein-Hayashi-Shirafuji family the connection is (their Eq. 115)

    Gamma = (1 - sigma) {Christoffel} + sigma (Weitzenbock),

sigma = 0 being general relativity and sigma = 1 the Hayashi-Shirafuji theory, where curvature
vanishes and torsion carries gravity.  The metric of a slowly rotating body is Kerr's to first
order whatever sigma is.  With test bodies on extremals of the metric (their "extremal scheme",
in which the mass parameter is the Newtonian mass), the precession of a gyroscope averaged over a
circular polar orbit is general relativity's times a bias factor (Table VI, p.21; Eqs. 120-121, p.22):

    geodetic:        b_t  = 1 - sigma - (4/3) tau
    frame dragging:  b_mu = (-G/2) (1 - sigma),      G = -2 (Kerr metric, Table IV)

tau measures the departure of the static metric from Schwarzschild's and is zero here.  For
sigma = 1 both factors vanish: the torsion's contribution to the transport of the spin cancels
the metric's, and the gyroscope does not precess.

In the paper's other scheme (bodies on autoparallels of the full connection) the sigma = 1 theory
has no Newtonian limit: "the autoparallel scheme fails totally" (p.10, below Eq. 38).  Not used.

General relativity's two rates are not recomputed here: the Schwarzschild metric and the
Lense-Thirring rate are those of theories/status-quo (modules/gravity.py), borrowed and declared.
"""
from pe_gravity import geodetic_mas_per_yr
from pe_theory import borrow, observable

general_relativity = borrow("status-quo", "modules/gravity.py", only=[])


@observable("gyro.precession")
def precession(inputs, ctx):
    sigma, tau = ctx.parameters["sigma_torsion"], ctx.parameters["tau_metric"]
    kerr_g = -2
    if "frame_dragging_mas_per_yr" in ctx.outputs:
        bias = (-kerr_g / 2) * (1 - sigma)
        return {"frame_dragging_mas_per_yr": bias * general_relativity.frame_dragging(inputs, ctx)}
    bias = 1 - sigma - 4 * tau / 3
    return {"geodetic_mas_per_yr": bias * geodetic_mas_per_yr(general_relativity.schwarzschild, inputs, ctx.constants["c"])}
