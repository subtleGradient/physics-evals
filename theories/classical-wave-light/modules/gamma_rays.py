"""The same classical wave and classical electron as modules/light.py, asked about a gamma-ray
detector (evals/radiation).  Added by pk-radiation; additive to the row.

Compton edge.  A free electron driven by the wave re-radiates at the wave's frequency in every
direction (J. J. Thomson).  If the energy of the radiation is nevertheless counted out in portions
h nu, as the photoelectric effect demands, a scattered portion has the frequency, and so the
energy, of the incident one: the electron is left with nothing.  The largest energy a single
scattering can deposit is zero, and the spectrum below a line has no scattering continuum and no
edge.  This is our reading of "no change of wavelength" for a pulse-height spectrum; no classical
author wrote about one.

Scattering cross section.  The electron driven by the wave radiates the power (2/3) e^2 a^2 / (4 pi
eps0 c^3); divided by the incident flux this is Thomson's cross section, (8 pi / 3) r_e^2 with
r_e = e^2 / (4 pi eps0 m c^2) = alpha hbar / (m c), the same at every frequency and for every
element, per electron.  (Thomson used it in 1906 to count the electrons in an atom.)

Pair peaks.  A wave theory of light with classical electrons has no process that turns light
into an electron and its antiparticle.  No answer."""
import math

from pe_theory import Abstain, observable

BARN_PER_M2 = 1.0e28


@observable("photon.compton_edge")
def compton_edge(inputs, ctx):
    return {"compton_edge_kev": 0.0 * inputs["gamma_energy_kev"]}


@observable("photon.pair_peaks")
def pair_peaks(inputs, ctx):
    raise Abstain("out of scope: a wave theory of light with classical electrons has no creation or annihilation of matter")


@observable("photon.incoherent_cross_section")
def incoherent_cross_section(inputs, ctx):
    constants = ctx.constants
    radius = constants["alpha"] * constants["hbar"] / (constants["m_e"] * constants["c"])
    thomson = 8.0 * math.pi / 3.0 * radius ** 2 * BARN_PER_M2
    return {"incoherent_barn_per_electron": [thomson + 0.0 * energy for energy in inputs["photon_energy_mev"]]}
