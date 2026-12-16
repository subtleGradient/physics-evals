"""One defect of the medium (a particle of matter) and the quanta it exchanges with the wave field.

Shared by the electromagnetism and the quantum module.
None of it is the fork's discovery.  What is the author's, what is mine and whose result each line is:

  K3 + R   A defect moving at v = beta c has the clock factor alpha_s = sqrt(1 - beta^2) (the author's, medium.admittance).
           Postulate R (mine, LEDGER.md): the null result holds for every law of the medium.  Then the momentum and
           energy of a defect of mass m are m v / alpha_s and m c^2 / alpha_s.  These are the relativistic mechanics
           of Lorentz, Planck and Einstein; the fork computes them from its own admittance.
  K7       The electron is a defect whose core circulates at c on the radius r_c = hbar / (m c), with core frequency
           m c^2 / hbar (https://github.com/lilalittle/asymmetric-tensor/blob/1e07bee2e765b237301ef8e69491dc4f3957f010/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L1122),
           canonical action hbar of which half is the core's spin (https://github.com/lilalittle/asymmetric-tensor/blob/1e07bee2e765b237301ef8e69491dc4f3957f010/Continuum%20Mechanics/Cheat%20Sheet%20-%20Condensed.tex#L3013-L3048),
           and magnetic moment mu_B (1 + alpha / 2 pi) (https://github.com/lilalittle/asymmetric-tensor/blob/1e07bee2e765b237301ef8e69491dc4f3957f010/Continuum%20Mechanics/Cheat%20Sheet%20-%20Condensed.tex#L3953-L3957).
           Stated by the author; the factor one half and the alpha / 2 pi (Schwinger's) are asserted there.
  Q0       A wave train emitted or absorbed in one transition of a defect carries the energy h nu ("By the
           Planck-Einstein relation", https://github.com/lilalittle/asymmetric-tensor/blob/1e07bee2e765b237301ef8e69491dc4f3957f010/Continuum%20Mechanics/Cheat%20Sheet%20-%20Condensed.tex#L3349).
           Postulated; it is Planck's, Einstein's and Bohr's.  A continuous wave (K1 alone) does not give it.
  chain E  Two unit defects at rest: force alpha hbar c / r^2 (https://github.com/lilalittle/asymmetric-tensor/blob/1e07bee2e765b237301ef8e69491dc4f3957f010/Continuum%20Mechanics/Cheat%20Sheet%20-%20Condensed.tex#L4459);
           the antisymmetric part obeys the source-free Maxwell equations (https://github.com/lilalittle/asymmetric-tensor/blob/1e07bee2e765b237301ef8e69491dc4f3957f010/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L1849-L1876);
           with R the force on a moving defect is e (E + v x B), e^2 / (4 pi epsilon_0) = alpha hbar c.  The Maxwell-Lorentz theory.
"""
import math

import numpy as np

from medium import admittance


def speed_from_momentum(momentum_over_mc):
    """beta of a defect whose momentum is (momentum_over_mc) m c: the inverse of p = m c beta / alpha_s."""
    return momentum_over_mc / np.hypot(1.0, momentum_over_mc)


def speed_from_kinetic_energy(kinetic_over_mc2):
    """beta of a defect with kinetic energy T = m c^2 (1 / alpha_s - 1)."""
    return np.sqrt(1.0 - 1.0 / np.square(1.0 + kinetic_over_mc2))


def rigidity_per_momentum(ctx):
    """B rho for the momentum m_e c of an electron, tesla metres: a defect of charge e in a field B circles with
    p = e B rho (the magnetic part of the force of chain E)."""
    return ctx.constants["m_e"] * ctx.constants["c"] / ctx.constants["e"]


def core_circumference(ctx, mass):
    """2 pi r_c = h / (m c): the circumference of the core of K7."""
    return ctx.constants["h"] / (mass * ctx.constants["c"])


def phase_wavelength(ctx, mass, beta):
    """Wavelength of the phase wave that accompanies a defect moving at beta c.

    K7 gives the core a clock of frequency m c^2 / hbar.  Seen from a frame in which the defect moves (R), the
    phase of that clock is the same along x = c^2 t / v: a wave of wavelength h alpha_s / (m v) travels with the
    defect.  This is L. de Broglie's argument of 1924; the wavelength is his.  Co-moving cores add their phases,
    so a composite of total mass M has h alpha_s / (M v)."""
    return core_circumference(ctx, mass) * admittance(beta) / beta


def core_moment_bohr_magnetons(ctx):
    """K7: the core's moment in units of e hbar / (2 m), 1 + alpha / (2 pi).  Its spin is hbar / 2, so its g is twice this."""
    return 1.0 + ctx.constants["alpha"] / (2.0 * math.pi)
