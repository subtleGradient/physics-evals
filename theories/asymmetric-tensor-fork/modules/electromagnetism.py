"""Electromagnetism in the fork: the antisymmetric part of the tensor, one wave speed, and charged defects.

Chain E of modules/defect.py (Coulomb's force between defects, the author's two vacuum equations, and the relativity
principle R) is the Maxwell-Lorentz theory.  It would answer every eval of classical electrodynamics, and those
answers would be Maxwell's and Lorentz's typed in.  By the lead's decision on the reviewer's finding (session 3),
this module answers only where a statement of the model is what the eval tests:

  K1's one wave speed          the speed of light from the ratio of the electrical units
  K3's two factors and R       Fizeau's drag; Kaufmann's curve (momentum m v / alpha_s, not Abraham's)
  a medium that does not turn  Sagnac's beat from the Earth's rotation
  K6's circulating electrons   Faraday rotation (the orbital value; it fails)
  K6 with K7                   the gyromagnetic factor (the fork's own counting; it fails)

The numbers of the first four are special relativity's or classical electron theory's, and the manifest says so.
Cathode rays, circuits, the cyclotron and the neutrality of matter are declined (modules/out_of_scope.py).

Predictions were written before any of these evals was opened: ../LEDGER.md.
"""
import math

import numpy as np
from pe_theory import observable

import defect
from medium import admittance, compose


@observable("light.speed_from_unit_ratio")
def speed_from_unit_ratio(inputs, ctx):
    """The force between two moving charges differs from Coulomb's by terms in v v' / c^2, where c is the speed in R,
    which is the one wave speed of K1 (https://github.com/lilalittle/asymmetric-tensor/blob/1e07bee2e765b237301ef8e69491dc4f3957f010/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L839-L844).
    So the number of electrostatic units in an electromagnetic unit is that speed: light travels at the ratio of the units."""
    return {"light_speed_m_s": np.asarray(inputs["units_ratio_m_s"], dtype=float)}


@observable("light.drag_coefficient")
def drag_coefficient(inputs, ctx):
    """Light has the speed c/n in water at rest.  In water moving at w its speed in the laboratory is the composition
    of the two (medium.compose): x = (u - c/n) / w = (1 - 1/n^2) / (1 + w / (n c)).  The index n is an input; the
    dispersion term of Lorentz, -(lambda / n) dn/d lambda, needs the dispersion of water, which the question does not give."""
    inner = 1.0 / math.sqrt(inputs["refractive_index_squared"])
    frame = np.asarray(inputs["medium_speed_m_s"], dtype=float) / ctx.constants["c"]
    return {"drag_coefficient": (compose(inner, frame) - inner) / frame}


@observable("light.sagnac_beat_frequency")
def sagnac_beat_frequency(inputs, ctx):
    """Light travels at c in the medium, and the medium does not turn with the Earth (the frame dragging of F2 is
    1e-9 of the rotation).  Two beams round a loop of area A that turns at Omega about its normal differ by
    4 A Omega / c^2 in time, which for a ring laser is the beat (4 A / (L lambda)) Omega sin(latitude)."""
    rate_through_ring = inputs["earth_rotation_rate_rad_s"] * math.sin(inputs["latitude_rad"])
    return {"beat_frequency_hz": inputs["ring_scale_factor_hz_per_rad_s"] * rate_through_ring}


@observable("electron.speed_from_magnetic_rigidity")
def speed_from_magnetic_rigidity(inputs, ctx):
    """Kaufmann.  B rho is the momentum per unit charge; the momentum of a defect is m c beta / alpha_s (defect.py),
    so beta follows.  This is the Lorentz-Einstein curve, not Abraham's rigid electron."""
    momentum = np.asarray(inputs["magnetic_rigidity_t_m"], dtype=float) / defect.rigidity_per_momentum(ctx)
    return {"speed_over_c": defect.speed_from_momentum(momentum)}


@observable("magnetooptic.verdet_constant")
def verdet_constant(inputs, ctx):
    """Larmor's theorem for the circulating electrons of K6: in a field B every orbit precesses at e B / 2 m, so the
    two circular polarizations see the dispersion curve shifted by that frequency each way, and the plane of
    polarization turns by V B per unit length with V = (e / 2 m c) lambda |dn / d lambda| (H. Becquerel 1897).
    The measured dispersion formula is an input.  This is the orbital value (g' = 1) and is classical electron theory's."""
    wavelength = np.asarray(inputs["wavelength_m"], dtype=float)[:, None]
    strength = np.asarray(inputs["sellmeier_strengths"], dtype=float)[None, :]
    resonance = np.asarray(inputs["sellmeier_resonance_wavelengths_m"], dtype=float)[None, :]
    gap = wavelength ** 2 - resonance ** 2
    index = np.sqrt(1.0 + np.sum(strength * wavelength ** 2 / gap, axis=1))
    slope = -np.sum(strength * wavelength * resonance ** 2 / gap ** 2, axis=1) / index          # dn / d lambda
    larmor_per_tesla = ctx.constants["e"] / (2.0 * ctx.constants["m_e"])
    return {"verdet_rad_per_t_m": larmor_per_tesla / ctx.constants["c"] * wavelength[:, 0] * np.abs(slope)}


@observable("magnet.gyromagnetic_g_factor")
def gyromagnetic_g_factor(inputs, ctx):
    """Moment over angular momentum of a magnetic electron, in units of e / 2m.  K6: every bound electron circulates
    with at least hbar, moment one Bohr magneton (g = 1).  K7: its core has hbar / 2 and 1 + alpha / 2 pi Bohr magnetons.
    Magnetized means aligned (Preprint Sec. 13.3), so g' = (1 + 1 + alpha / 2 pi) / (1 + 1/2), near 4/3, for every
    material: the fork has no theory of a solid that would say otherwise.  (The ledger first answered 2 with a borrowed
    assumption that the orbits are quenched; the reviewer pointed out that this chose the known answer against the
    fork's own counting.  LEDGER.md, amendment L1.)"""
    orbit, core = 1.0, 1.0 / 2.0
    return {"gyromagnetic_g_factor": (orbit + defect.core_moment_bohr_magnetons(ctx)) / (orbit + core)}
