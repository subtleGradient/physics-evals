"""xraylib answering the X-ray questions from its tables.

xraylib is a library of tabulated X-ray data: line energies, edges, cross sections, fluorescence yields.
Line energies and cross sections are numbers read from the library's tables ('lookup').  The two Compton
questions use the library's function ComptonEnergy, which is the kinematics of a photon scattering from a
free electron at rest with the electron mass the library carries.  Energies come in keV.
"""
import math

from pe_theory import observable, Abstain

try:
    import xraylib
except Exception as error:  # the virtualenv is absent
    xraylib = None
    _WHY = f"library not installed: xraylib ({type(error).__name__}); see docs/ENGINEERING.md"


@observable("xray.k_alpha")
def k_alpha(inputs, ctx):
    if xraylib is None:
        raise Abstain(_WHY)
    number = int(inputs["atomic_number"])
    try:
        first = xraylib.LineEnergy(number, xraylib.KL3_LINE) * 1000.0        # K-alpha-1: K to L3
        second = xraylib.LineEnergy(number, xraylib.KL2_LINE) * 1000.0       # K-alpha-2: K to L2
    except ValueError as problem:
        raise Abstain(f"out of scope: xraylib has no K lines for atomic number {number} ({problem})")
    answer = {"k_alpha1_ev": first, "k_alpha_doublet_ev": first - second}
    return {name: answer[name] for name in ctx.outputs}


@observable("photon.compton_edge")
def compton_edge(inputs, ctx):
    """The largest energy a photon can give a free electron at rest: the photon energy minus the energy of
    the photon scattered straight back, from the library's own ComptonEnergy (kinematics with its electron mass)."""
    if xraylib is None:
        raise Abstain(_WHY)
    energy = float(inputs["gamma_energy_kev"])
    return {"compton_edge_kev": energy - xraylib.ComptonEnergy(energy, math.pi)}


@observable("scattering.scattered_wavelength")
def scattered_wavelength(inputs, ctx):
    """Wavelength after scattering through each angle by a free electron at rest: the library's ComptonEnergy,
    with its own conversion between keV and angstrom.  The scatterer named in the request plays no part."""
    if xraylib is None:
        raise Abstain(_WHY)
    energy = xraylib.KEV2ANGST / float(inputs["primary_wavelength_angstrom"])
    return {"scattered_wavelength_angstrom": [xraylib.KEV2ANGST / xraylib.ComptonEnergy(energy, math.radians(float(angle)))
                                               for angle in inputs["scattering_angle_deg"]]}


@observable("photon.incoherent_cross_section")
def incoherent_cross_section(inputs, ctx):
    if xraylib is None:
        raise Abstain(_WHY)
    number = int(inputs["atomic_number"])
    answer = []
    for energy in inputs["photon_energy_mev"]:
        try:
            answer.append(xraylib.CSb_Compt(number, float(energy) * 1000.0) / number)
        except ValueError:
            raise Abstain("out of scope: xraylib's Compton table ends below 1 MeV and the question runs to 100 MeV")
    return {"incoherent_barn_per_electron": answer}
