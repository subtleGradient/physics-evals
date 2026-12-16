"""The same classical wave and classical electron as modules/light.py, asked about a gamma-ray
detector (evals/radiation).  Added by pk-radiation; additive to the row.

Compton edge.  A free electron driven by the wave re-radiates at the wave's frequency in every
direction (J. J. Thomson).  If the energy of the radiation is nevertheless counted out in portions
h nu, as the photoelectric effect demands, a scattered portion has the frequency, and so the
energy, of the incident one: the electron is left with nothing.  The largest energy a single
scattering can deposit is zero, and the spectrum below a line has no scattering continuum and no
edge.  This is our reading of "no change of wavelength" for a pulse-height spectrum; no classical
author wrote about one.

Pair peaks.  A wave theory of light with classical electrons has no process that turns light
into an electron and its antiparticle.  No answer."""
from pe_theory import Abstain, observable


@observable("photon.compton_edge")
def compton_edge(inputs, ctx):
    return {"compton_edge_kev": 0.0 * inputs["gamma_energy_kev"]}


@observable("photon.pair_peaks")
def pair_peaks(inputs, ctx):
    raise Abstain("out of scope: a wave theory of light with classical electrons has no creation or annihilation of matter")
