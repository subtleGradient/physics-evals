"""Gamma rays in a detector (evals/radiation).  Owner: pk-radiation.  No fitted number.

Two pieces of kinematics.  Neither needs a cross section: the questions are where a feature of
the pulse-height spectrum lies, not how strong it is.
"""
from pe_theory import Abstain, observable

EV_PER_KEV = 1000.0


def electron_rest_energy_kev(ctx):
    """m c^2 of the electron in keV from the constants m_e (kg), c (m/s) and e (C = J/eV)."""
    return ctx.constants["m_e"] * ctx.constants["c"] ** 2 / ctx.constants["e"] / EV_PER_KEV


def compton_edge(energy, rest):
    """Largest kinetic energy a photon of energy E gives a free electron at rest in one scattering.

    Photon: energy E, momentum E/c.  Electron: energy^2 = (pc)^2 + (mc^2)^2.  Conservation of
    energy and of both components of momentum, with the photon leaving at angle t with energy E':

        E + mc^2 = E' + sqrt((pc)^2 + (mc^2)^2),   (pc)^2 = E^2 + E'^2 - 2 E E' cos t.

    Squaring the first after moving E' across and inserting the second:
        (E - E')^2 + 2 (E - E') mc^2 = E^2 + E'^2 - 2 E E' cos t
        =>  E' = E / (1 + (E/mc^2)(1 - cos t))                       (Compton 1923, Debye 1923).
    The electron receives T = E - E', largest when the photon goes straight back (cos t = -1):

        T_max = E * 2k / (1 + 2k),   k = E / mc^2."""
    k = energy / rest
    return energy * 2.0 * k / (1.0 + 2.0 * k)


@observable("photon.compton_edge")
def compton_edge_observable(inputs, ctx):
    energy = inputs["gamma_energy_kev"]
    if energy <= 0:
        raise Abstain("no photon: the energy must be positive")
    return {"compton_edge_kev": compton_edge(energy, electron_rest_energy_kev(ctx))}


@observable("photon.pair_peaks")
def pair_peaks(inputs, ctx):
    """An electron and a positron have the rest energy mc^2 each (the positron is the electron's
    antiparticle, of equal mass: Dirac 1931, found by Anderson 1932; the equality of the masses is
    the CPT theorem of relativistic quantum field theory).

    Pair creation by a photon of energy E in the field of a nucleus leaves E - 2 mc^2 as kinetic
    energy of the pair (the recoil energy of the nucleus is of order E^2 / (2 M c^2), a few eV, and
    stays in the detector).  Both stop in the detector.  The positron then annihilates with an
    electron at rest into two photons, which share 2 mc^2 equally because their momenta cancel:
    mc^2 each.  If both are absorbed the event is in the full-energy peak; if n of them leave,
    the detector holds E - n mc^2.

    Left out: the binding energy of the annihilating electron (electron volts for the outer
    electrons that positrons at rest meet) and annihilation in flight (a continuum, not a peak)."""
    rest = electron_rest_energy_kev(ctx)
    if "gamma_energy_kev" in inputs:
        energy = inputs["gamma_energy_kev"]
        escaped = inputs["escaped_annihilation_quanta"]
        if energy <= 2.0 * rest:
            raise Abstain("no pair creation below 2 m c^2: there are no escape peaks")
        if escaped not in (1, 2):
            raise Abstain("two-photon annihilation gives one or two escaping quanta")
        return {"escape_peak_kev": energy - escaped * rest}
    if inputs.get("photons") != 2:
        raise Abstain("out of scope here: only the two-photon annihilation at rest is computed")
    return {"annihilation_photon_kev": rest}
