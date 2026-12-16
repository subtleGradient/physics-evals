"""Photons meeting electrons, as gamma-ray spectroscopy sees them (evals/nuclear/gamma-*, evals/quantum/photon-*).

Three pieces of lowest-order quantum electrodynamics, each a statement about one photon and one electron:

K   Kinematics.  A photon has energy E and momentum E/c; an electron has E^2 = (pc)^2 + (m c^2)^2.
    Conservation of energy and momentum in a collision with a free electron at rest gives the scattered
    photon  E' = E / (1 + (E / m c^2)(1 - cos theta))  (Compton 1923).  The same relation, written in wave-length,
    is the Compton shift of modules/quantum_lab.py.
P   Pairs.  A photon of more than 2 m c^2 can turn into an electron and a positron in the field of a nucleus;
    a positron at rest and an electron annihilate into two photons of m c^2 each.
KN  The rate of K: the Klein-Nishina cross-section (1929), the lowest-order QED result for an unpolarised
    photon on a free electron at rest,
        d sigma / d Omega = (r_e^2 / 2) (E'/E)^2 (E'/E + E/E' - sin^2 theta),
    integrated over angles here by its closed form (and checked against the numerical integral and against
    Thomson's 8 pi r_e^2 / 3 at low energy in derivations/radiation_checks.py).

Not computed: the binding and motion of atomic electrons (they blur the Compton edge, lower the annihilation
line by a few eV, and cut the incoherent cross-section at low energy and high Z), radiative corrections to KN
(order alpha / pi, a few tenths of a per cent above 10 MeV), and the collection of charge in a real detector.
"""
import math

from pe_theory import Abstain, observable


def electron_rest_energy_kev(ctx):
    c = ctx.constants
    return c["m_e"] * c["c"] ** 2 / c["eV"] / 1.0e3


def scattered_photon_energy(energy, cos_theta, rest_energy):
    """K: energy of the photon after scattering through theta from a free electron at rest (same units in and out)."""
    return energy / (1.0 + energy / rest_energy * (1.0 - cos_theta))


@observable("photon.spectrum_feature")
def spectrum_feature(inputs, ctx):
    """Where a feature of a pulse-height spectrum lies: the energy left in the detector.

    annihilation    a photon of m c^2 from an annihilation outside the crystal, fully absorbed (P)
    single_escape   pair creation in the crystal, one annihilation photon leaves: E - m c^2 (P)
    double_escape   both leave: E - 2 m c^2 (P)
    compton_edge    one scattering through 180 degrees, the scattered photon leaves: E - E'(180) (K)
    """
    rest = electron_rest_energy_kev(ctx)
    feature = inputs["feature"]
    if feature == "annihilation":
        return {"feature_energy_kev": rest}
    energy = inputs["photon_energy_kev"]
    if feature in ("single_escape", "double_escape"):
        if energy <= 2.0 * rest:
            raise Abstain("no escape peak: the photon is below the threshold 2 m c^2 for creating a pair")
        return {"feature_energy_kev": energy - (1.0 if feature == "single_escape" else 2.0) * rest}
    if feature == "compton_edge":
        return {"feature_energy_kev": energy - scattered_photon_energy(energy, -1.0, rest)}
    raise Abstain(f"no calculation for the feature '{feature}'")


def classical_electron_radius_m(ctx):
    c = ctx.constants
    return c["alpha"] * c["hbar"] / (c["m_e"] * c["c"])


def klein_nishina_total(k):
    """KN integrated over all directions, in units of r_e^2; k = E / m c^2.  Tends to 8 pi / 3 as k -> 0."""
    if k < 1.0e-3:                                       # the closed form loses digits here; use its series
        return 8.0 * math.pi / 3.0 * (1.0 - 2.0 * k + 5.2 * k * k)
    log = math.log1p(2.0 * k)
    return 2.0 * math.pi * ((1.0 + k) / k ** 2 * (2.0 * (1.0 + k) / (1.0 + 2.0 * k) - log / k)
                            + log / (2.0 * k) - (1.0 + 3.0 * k) / (1.0 + 2.0 * k) ** 2)


def klein_nishina_hydrogen(k, bohr_radius_over_compton):
    """KN for the one electron of a hydrogen atom in its ground state, in units of r_e^2.

    A bound electron can take the momentum transfer q without leaving the atom.  Summed over all final states
    of the electron other than the ground state, the cross-section per solid angle is KN times
    S(q) = 1 - |F(q)|^2, where F(q) = <1s| exp(i q.r) |1s> = (1 + (q a_0 / 2)^2)^-2 for the 1s wave function
    exp(-r/a_0) (closure over final states; the energy of the scattered photon is taken from K).
    bohr_radius_over_compton = a_0 m c / hbar = 1 / alpha."""
    steps = 4000
    total = 0.0
    for index in range(steps):
        # Gauss-free midpoint rule in u = ln(1 - cos theta + eps): the suppressed region is at small angles
        lo, hi = math.log(1.0e-12), math.log(2.0)
        u = lo + (index + 0.5) * (hi - lo) / steps
        one_minus_cos = math.exp(u)
        ratio = 1.0 / (1.0 + k * one_minus_cos)                       # E'/E
        sin2 = one_minus_cos * (2.0 - one_minus_cos)
        kn = 0.5 * ratio ** 2 * (ratio + 1.0 / ratio - sin2)
        q2 = k * k * (1.0 + ratio ** 2 - 2.0 * ratio * (1.0 - one_minus_cos))        # (q / m c)^2
        form = (1.0 + 0.25 * q2 * bohr_radius_over_compton ** 2) ** -2
        total += kn * (1.0 - form ** 2) * one_minus_cos * (hi - lo) / steps
    return 2.0 * math.pi * total


@observable("photon.incoherent_cross_section")
def incoherent_cross_section(inputs, ctx):
    """Scattering of a photon by the electrons of an atom with a loss of energy, per electron.

    Hydrogen: KN with the exact ground-state binding factor.  Every other atom: every electron taken as free
    and at rest (KN); the atomic number does not enter, and the suppression by binding is not computed."""
    rest_mev = electron_rest_energy_kev(ctx) / 1.0e3
    radius_squared_barn = classical_electron_radius_m(ctx) ** 2 / 1.0e-28
    energies = inputs["photon_energy_mev"]
    scalar = not isinstance(energies, (list, tuple))
    if inputs.get("Z") == 1:
        values = [radius_squared_barn * klein_nishina_hydrogen(energy / rest_mev, 1.0 / ctx.constants["alpha"])
                  for energy in ([energies] if scalar else energies)]
    else:
        values = [radius_squared_barn * klein_nishina_total(energy / rest_mev) for energy in ([energies] if scalar else energies)]
    return {"cross_section_b_per_electron": values[0] if scalar else values}
