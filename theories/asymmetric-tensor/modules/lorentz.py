"""What the manuscripts state about motion through the medium, free fall and gravitational waves.

Each function implements one statement and cites it.  Where the manuscripts are silent the
function abstains.  Nothing here is derived beyond the cited lines.
"""
import math

from pe_theory import observable


@observable("lorentz.light_speed_anisotropy")
def light_speed_anisotropy(inputs, ctx):
    """"the physical coordinate path dynamically compresses by the fraction (L_par = L_0 alpha_s).
    This enforces isotropic acoustic phase invariance (t_par = t_perp), undetectable to internal
    interferometry."  Section 16.1, listed under a scope limitation as a roadmap entry:
    https://github.com/lilalittle/asymmetric-tensor/blob/1e07bee2e765b237301ef8e69491dc4f3957f010/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L2240
    https://github.com/lilalittle/asymmetric-tensor/blob/1e07bee2e765b237301ef8e69491dc4f3957f010/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L2215
    Lean (conclusion from the two assumed scalings): https://github.com/lilalittle/asymmetric-tensor/blob/1e07bee2e765b237301ef8e69491dc4f3957f010/AsymmetricTensor/FutureTargets.lean#L294-L306
    The statement is a null for any speed; no property of the rod's matter enters, so the
    eval's handle is not used."""
    return {name: 0.0 for name in ctx.outputs}


def admittance(beta):
    """alpha_s = sqrt(1 - v^2/c^2), the temporal diagonal under translation:
    https://github.com/lilalittle/asymmetric-tensor/blob/1e07bee2e765b237301ef8e69491dc4f3957f010/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L1429-L1438"""
    return math.sqrt(1.0 - beta * beta)


@observable("lorentz.doppler_two_laser_resonance")
def doppler_two_laser_resonance(inputs, ctx):
    """Time dilation d(tau) = alpha_s dt with alpha_s^2 = 1 - v^2/c^2 ("Continuous temporal
    dilation and the invariant speed of light emerge from this operation"):
    https://github.com/lilalittle/asymmetric-tensor/blob/1e07bee2e765b237301ef8e69491dc4f3957f010/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L1429-L1438
    The manuscripts give no Doppler formula.  The resonance condition is taken from the
    experiment's own paper (arXiv:1409.7951 Eqs. 1-2 with the time-dilation factor left free):
    nu_rest = nu_lab (1 -+ b)/alpha_s.  With the manuscripts' alpha_s the first resonance gives
    b = (1 - k^2)/(1 + k^2), k = nu_1/nu_p."""
    k = inputs["rest_frequency_parallel_mhz"] / inputs["parallel_laser_frequency_mhz"]
    beta = (1.0 - k * k) / (1.0 + k * k)
    return {"antiparallel_laser_frequency_mhz": inputs["rest_frequency_antiparallel_mhz"] * admittance(beta) / (1.0 + beta)}


@observable("lorentz.photon_time_of_flight")
def photon_time_of_flight(inputs, ctx):
    """Source-free vacuum: "(-(1/c^2) d^2/dt^2 + nabla^2) U = 0 ... longitudinal volumetric strain
    (gravity) and transverse rotational strain (electromagnetism) are forced to propagate at the
    identical acoustic phase limit of the continuum (c)":
    https://github.com/lilalittle/asymmetric-tensor/blob/1e07bee2e765b237301ef8e69491dc4f3957f010/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L839-L844
    A d'Alembert equation has omega = c k at every frequency: no lag.  (The fourth-order term
    with the core radius r_c appears in the symmetric, gravitational sector only:
    https://github.com/lilalittle/asymmetric-tensor/blob/1e07bee2e765b237301ef8e69491dc4f3957f010/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L771-L774 )"""
    return {"lag_linear_s_per_gev": 0.0, "lag_quadratic_s_per_gev2": 0.0}


@observable("freefall.eotvos_parameter")
def eotvos_parameter(inputs, ctx):
    """"Because gravity is the pressure gradient of the background metric, inertial density
    cancels with gravitational density.  This derives the Weak Equivalence Principle from
    continuum mechanics; acceleration due to gravity applies independently of internal mass":
    https://github.com/lilalittle/asymmetric-tensor/blob/1e07bee2e765b237301ef8e69491dc4f3957f010/Continuum%20Mechanics/Cheat%20Sheet%20-%20Condensed.tex#L2662
    Section 10.5 of the Preprint and its Lean statement (the conclusion from three assumed equalities):
    https://github.com/lilalittle/asymmetric-tensor/blob/1e07bee2e765b237301ef8e69491dc4f3957f010/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L1472-L1486
    https://github.com/lilalittle/asymmetric-tensor/blob/1e07bee2e765b237301ef8e69491dc4f3957f010/AsymmetricTensor/Applications/Geometry.lean#L269-L275"""
    return {"eotvos_parameter": 0.0}


@observable("gw.polarization_content")
def polarization_content(inputs, ctx):
    """Tensor modes present: the author's statement of 2026-12-16, which replaces the one printed at the pinned commit.

    Printed at 1e07bee: gravitational radiation is the longitudinal compression ("P-wave") of the medium,
    https://github.com/lilalittle/asymmetric-tensor/blob/1e07bee2e765b237301ef8e69491dc4f3957f010/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L825-L830
    https://github.com/lilalittle/asymmetric-tensor/blob/1e07bee2e765b237301ef8e69491dc4f3957f010/Continuum%20Mechanics/Cheat%20Sheet%20-%20Condensed.tex#L3444-L3449
    Withdrawn by the author in issue #132 ("Conceded directly: Calling gravitational radiation a longitudinal
    compression P-wave ... gives only scalar breathing/longitudinal modes, which are ruled out"), who moves the
    radiation to "transverse-traceless Weyl shear h_ij^TT" of a general symmetric perturbation
    S_mu_nu = eta_mu_nu + h_mu_nu, and says the dynamical spin-2 wave equation is still open (#129):
    https://github.com/lilalittle/asymmetric-tensor/issues/132#issuecomment-7763280464
    (ledger: upstream/tom-fixes.tex L140, L259 AMT-04).  Tensor modes are present, so every tensor-less class is 0.
    The statement was made after the author was shown the LIGO-Virgo result; it is a concession, not a prediction."""
    return {name: 0.0 for name in ctx.outputs}
