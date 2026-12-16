"""What the manuscripts state about motion through the medium, free fall and gravitational waves.

Fork of theories/asymmetric-tensor/modules/lorentz.py.  One function differs and says so (FORK):
gw.polarization_content.  The rest is the original: each function implements one statement and
cites it.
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
    """FORK.  The original answers "scalar only": the Preprint labels the symmetric sector's wave
    "Longitudinal Propagation" and the Cheat Sheet calls gravitational radiation the P-wave of the
    medium (Preprint L825-L830, Cheat Sheet L3444-L3449), and that answer is excluded at 9 sigma.

    The fork reads the same sector by its own field equation instead of its label.  The Preprint
    states that on macroscopic scales the curvature is the incompatibility of the symmetric sector,
    G_mu_nu ~ Inc(S_mu_nu) (L404), and that in a source-free vacuum box S_mu_nu = 0 (L839-L844);
    the static limit of that sector is the Schwarzschild metric (modules/gravity.py).  The linearized
    Einstein tensor IS the four-dimensional incompatibility operator of the strain h_mu_nu (Kroner's
    correspondence), so the vacuum equation of the symmetric sector is linearized general relativity's.
    Its longitudinal and breathing components are a compatible strain - the symmetrised gradient of a
    displacement, removable by a change of coordinates, with zero incompatibility and zero curvature -
    and do not propagate; what propagates is the incompatible, transverse-traceless part: two tensor
    polarizations, as in general relativity.  The fork keeps the division of the tensor (symmetric =
    gravity, antisymmetric = electromagnetism); it drops the word "longitudinal" for the radiative
    part of the symmetric sector.  The author prints the opposite word, so this cell is declared
    stated: false and shows as implied.  The manuscripts do not print this consequence."""
    return {name: 0.0 for name in ctx.outputs}
