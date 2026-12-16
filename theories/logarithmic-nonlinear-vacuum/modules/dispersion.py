"""Vacuum dispersion from a logarithmic term in the wave equation (Zloshchastiev 2009).

The paper's chain (arXiv:0906.4282): a term -(1/beta) ln(|Psi|^2) Psi in the wave equation acts as a
rescaling of the evolution time of each system, with 1/beta proportional to E - E_0, E_0 the energy
of the vacuum (Eqs. 6-14, pp.2-4).  Two particles emitted together then have (Eq. 16, p.5)

    v_1 / v_2 = (E_2 - E_0) / (E_1 - E_0) ,      so   v/c = 1 - xi E / E_QG + O(E^2 / E_QG^2)   (Eq. 19),

with |E_0| = E_QG and xi = -sign(E_0).  For photons from a source at distance L (p.5),

    Delta t = (L / c) Delta E / E_QG .

The paper works in flat space.  For a source at redshift z the same speed law gives

    delay = xi (E / E_QG) kappa_1 / H0 ,      kappa_1 = int_0^z (1 + z') dz' / (H(z')/H0) ,

which is the eval's Eq. (3) with n = 1; kappa_1 and H0 are inputs.  That step is ours (stated:
false in the manifest).  The same expression, with the Planck energy for E_QG, is the row
lqg-linear-dispersion.
"""
from pe_theory import observable


@observable("lorentz.photon_time_of_flight")
def photon_time_of_flight(inputs, ctx):
    metres_per_mpc = 1e6 * ctx.constants["pc"]
    hubble_time_s = metres_per_mpc / (inputs["hubble_constant_km_s_mpc"] * 1e3)
    linear = ctx.parameters["xi_sign"] * inputs["kappa_1"] * hubble_time_s / ctx.parameters["E_QG_GeV"]
    # Eq. (19) continues with (E/E_QG)^2 / 2: about 1e-20 s/GeV^2, nineteen orders below the data.
    answer = {"lag_linear_s_per_gev": linear, "lag_quadratic_s_per_gev2": 0.0}
    return {name: answer[name] for name in ctx.outputs}
