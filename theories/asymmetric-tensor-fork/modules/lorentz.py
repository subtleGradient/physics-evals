"""Motion through the medium, free fall and gravitational waves.

The four null statements are kept from the manuscripts as the extraction has them.  Since 0.2 the polarization of
gravitational waves is the manuscripts' own again (scalar), and the isotropy of the electron's inertia is the
author's assertion with no borrowed calculation.
"""
import math

from pe_theory import Abstain, observable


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


@observable("constants.alpha_drift")
def alpha_drift(inputs, ctx):
    """Declined (reviewer's ruling, 15 December; a first version answered zero from the manuscripts' silence).
    alpha is printed as "the ratio of the continuum's transverse shear capacity to its bulk compressive capacity"
    (Cheat Sheet L307), and the medium of this model changes with epoch: its horizon grows and a0 falls.  Whether
    the two capacities keep their ratio while it does is not printed."""
    raise Abstain("out of scope: alpha is printed as the ratio of two capacities of the medium (Cheat Sheet L307), and the medium changes with "
                  "epoch (R_h, a0); whether the ratio stays fixed is not stated (needs the author)")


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
    """The model's own statement, kept since 0.2 (0.1 replaced it by Einstein's two tensor modes, departure F2,
    which is now the row asymmetric-tensor-fork-plus-gr):
    "The Symmetric Wave (Longitudinal Propagation) ... drives the longitudinal geometric strain (metric
    compression and expansion) through the continuum",
    https://github.com/lilalittle/asymmetric-tensor/blob/1e07bee2e765b237301ef8e69491dc4f3957f010/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L825-L830
    "Longitudinal: Operates as propagating P-waves ... Dynamic fluctuations in this compressive field
    propagate as Gravitational Radiation",
    https://github.com/lilalittle/asymmetric-tensor/blob/1e07bee2e765b237301ef8e69491dc4f3957f010/Continuum%20Mechanics/Cheat%20Sheet%20-%20Condensed.tex#L3444-L3449
    A compressional wave of the one scalar alpha_s has no tensor part, for any source.  The other printed
    dynamics, eq. 29 on the printed tensor, allows no wave at all (derivations/FIELD_EQUATION.md, Result 2);
    neither has the two transverse modes that are observed."""
    answer = {name: 0.0 for name in ctx.outputs}
    answer["no_tensor_scalar_only"] = 1.0
    return answer


@observable("lorentz.electron_kinetic_anisotropy")
def electron_kinetic_anisotropy(inputs, ctx):
    """The author's assertion, not a derivation: a defect cannot be driven past the medium's wave speed ("finite
    surface forces cannot accelerate a boundary at the kinematic phase limit (v -> c)",
    https://github.com/lilalittle/asymmetric-tensor/blob/1e07bee2e765b237301ef8e69491dc4f3957f010/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L573 ),
    and that speed is the speed of light (one wave operator).  So matter and light have one limiting speed and the
    electron's kinetic energy is isotropic in a moving laboratory.  The model has no calculation of what a
    different matter speed would do, so the eval's handle is not used (0.1 borrowed the status quo's)."""
    return {name: 0.0 for name in ctx.outputs}
