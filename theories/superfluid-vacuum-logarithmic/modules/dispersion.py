"""Zloshchastiev's logarithmic vacuum, linear regime: v/c = 1 - xi E/E_QG with xi = +1.

arXiv:0906.4282, p.5: "under equal conditions the particle with lower energy travels faster ... The
difference in their arrival times is proportional to their energy difference" (Eqs. 16-17), and
"v/c ~ exp(-xi E/E_QG) = 1 - xi E/E_QG + O(E^2/E_QG^2)" (Eq. 19), which integrates to the dispersion
relation c^2 p^2 ~ E^2 (1 + xi E/E_QG) (Eq. 20).  In the eval's form E^2 = p^2 c^2 [1 - s (E/E_s)^n]
this is n = 1, s = +1, E_s = E_QG, and the delay per GeV is (the eval's Eq. 3)

    tau_1 = kappa_1 / (H0 E_QG).

The paper's own example is GRB 080916C (p.5), in flat space; the expansion-weighted distance kappa_1
and H0 are inputs of the eval.  No second-order term is scored: the expansion of Eq. (19) would give
one of order 1e-20 s/GeV^2, far below the data.
"""
from pe_theory import observable


@observable("lorentz.photon_time_of_flight")
def photon_time_of_flight(inputs, ctx):
    hubble_time_s = 1e6 * ctx.constants["pc"] / (inputs["hubble_constant_km_s_mpc"] * 1e3)
    answer = {"lag_linear_s_per_gev": inputs["kappa_1"] * hubble_time_s / ctx.parameters["E_QG_GeV"],
              "lag_quadratic_s_per_gev2": 0.0}
    return {name: answer[name] for name in ctx.outputs}
