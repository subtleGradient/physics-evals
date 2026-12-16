"""Table-top electromagnetism, mechanics and gamma rays: what the kept statements of the model give, and where it is silent (0.2).

P = https://github.com/lilalittle/asymmetric-tensor/blob/1e07bee2e765b237301ef8e69491dc4f3957f010/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex
C = https://github.com/lilalittle/asymmetric-tensor/blob/1e07bee2e765b237301ef8e69491dc4f3957f010/Continuum%20Mechanics/Cheat%20Sheet%20-%20Condensed.tex

Answered, each from a statement the manuscripts make (none of these adds to the status quo: they are Maxwell's and
Newton's answers, reached from the model's kept statements):

  T1  Light is a transverse wave of the medium with speed c (P#L1849-L1875).
  T2  The force between two unit defects is alpha hbar c / r^2 (C#L1801), and the static slip field is
      divergence-free outside a defect (P#L1870) in a flat three-dimensional background (P#L107).
  T3  Motion through the medium is undetectable by interferometry because bodies contract, L = L_0 alpha_s
      (P#L2240): the medium is not carried along by bodies, and matter obeys the Lorentz transformation of light.
  T4  The Newtonian limit: a body is pulled toward a mass M with G M m / r^2 (P#L652).
  T5  An electron and a positron cancel and release 2 m c^2 "as two transverse S-waves" (C#L3408-L3410).

Not answered, because the manuscripts do not say how light and one electron exchange energy.  They describe light
as a continuous transverse wave (C#L3505) and take E = hbar omega as an input for a defect's own oscillation
(P#L1179).  If the exchange is in portions hbar omega with momentum hbar k (Einstein's postulate, which would be an
import of the quantum), the photoelectric law, the Compton shift and the anticorrelation at a beam splitter follow
as in the status quo; if it is continuous, the answers are those of theories/classical-wave-light, which fail.
The choice is the author's (docs/GAPS.md, class 'needs the author').
"""
import math

from pe_theory import Abstain, observable

LIGHT_QUANTA = ("out of scope: the manuscripts describe light as a continuous transverse wave and do not say how it exchanges energy "
                "and momentum with one electron (in portions hbar omega: Einstein's postulate; continuously: the classical answer, which fails)")
ARCSEC = math.pi / 648000.0


# --- T1: waves ----------------------------------------------------------------------------------------
@observable("em.propagation_delay")
def propagation_delay(inputs, ctx):
    """T1: an electromagnetic disturbance is a transverse wave of the medium and arrives after distance / c.
    (The refractive index of air, 3 parts in 10^4, is not computed by the model and is neglected.)"""
    return {"arrival_delay_s": inputs["distance_m"] / ctx.constants["c"]}


# --- T2: the law of force -----------------------------------------------------------------------------
@observable("em.force_law_exponent")
def force_law_exponent(inputs, ctx):
    """T2.  The manuscripts print the inverse square.  Why it is exactly two: outside the defect the static
    slip field has no divergence, so its flux through every closed surface around the defect is the same, and
    in a flat background of D dimensions the surface of a sphere grows as r^(D-1): the field falls as
    r^-(D-1) and the excess over the inverse square is q = D - 3.  The vacuum wave operator has no length in
    it (P#L842), so there is no screening term at laboratory distances.  (P#L1932-L1947 gives a screened
    equation with a length L_0 for a medium under load; it is read here as a property of a plasma.)"""
    return {"exponent_excess": float(inputs["space_dimensions"]) - 3.0}


@observable("em.light_speed_from_units_ratio")
def light_speed_from_units_ratio(inputs, ctx):
    """T2 with T3.  The force between charges at rest is Coulomb's.  Seen from a frame in which the charges move
    at v, the Lorentz transformation (T3) turns part of that force into a force between currents smaller by
    v^2/c^2, with c the speed of the transverse wave (T1).  The number of electrostatic units in one
    electromagnetic unit is the speed at which the two forces would be equal: c itself.  This is Maxwell's
    result, obtained from the kept statements by the textbook argument; the sourced Maxwell equations are not
    printed in the manuscripts."""
    return {"light_speed_m_s": [float(ratio) for ratio in inputs["units_ratio_m_s"]]}


# --- T3: bodies moving through the medium -----------------------------------------------------------------
@observable("light.annual_aberration")
def annual_aberration(inputs, ctx):
    """T3: the medium is not carried along by the Earth, so the direction from which starlight arrives is tilted
    by the ratio of the Earth's speed to that of light.  The speed on a circular orbit of radius
    c x (light time) is 2 pi c (light time) / period, so v/c needs no constant."""
    beta = 2.0 * math.pi * inputs["light_time_sun_to_earth_s"] / inputs["orbital_period_s"]
    return {"aberration_arcsec": math.atan(beta / math.sqrt(1.0 - beta * beta)) / ARCSEC}


@observable("light.moving_medium_fringe_shift")
def moving_medium_fringe_shift(inputs, ctx):
    """T3.  Water is made of defects that obey the Lorentz transformation of light, and in water at rest light
    has the phase speed c/n.  For water moving at w the speeds add as that transformation says:
        u = (c/n' + w) / (1 + w / (c n')) = c/n + w [1 - 1/n^2 - (lambda/n) dn/dlambda]   to first order in w,
    where n' is the index at the wavelength the moving water sees (the Doppler shift gives the dispersion term).
    Both beams cross the same column, one with the flow and one against; reversing the flow doubles the shift.
    The manuscripts say nothing about light in moving matter: this is an inference from T3 ('stated: false'),
    and it is special relativity's result."""
    c = ctx.constants["c"]
    index, wavelength = inputs["refractive_index"], inputs["wavelength_m"]
    micron = 1.0e-6
    drag = 1.0 - 1.0 / index ** 2 - (wavelength / micron) / index * inputs["dispersion_dn_dlambda_per_um"]
    shifts = []
    for length, speed in zip(inputs["column_length_m"], inputs["medium_speed_m_s"]):
        u = c / index
        time_difference = length / (u - drag * speed) - length / (u + drag * speed)
        shifts.append(2.0 * time_difference * c / wavelength)
    return {"fringe_displacement_on_reversal": shifts}


# --- T4: the Newtonian limit --------------------------------------------------------------------------------
@observable("orbit.distance_from_period")
def distance_from_period(inputs, ctx):
    """T4: on a circular orbit G M / r^2 = (2 pi / T)^2 r, so r^3 / T^2 is the same for every body circling
    one centre and log r = (2/3) log T + constant."""
    return {"log10_distance": [2.0 / 3.0 * math.log10(period) for period in inputs["periods_days"]]}


@observable("gravity.surface_fall_from_orbit")
def surface_fall_from_orbit(inputs, ctx):
    """T4: the pull at the surface is the pull at the orbit times (orbit radius / body radius)^2.  At the orbit
    it is (2 pi / T)^2 r; with r = n R and R = circumference / 2 pi the surface acceleration is
    2 pi n^3 circumference / T^2, and a body falls half of that in its first second."""
    n = inputs["orbit_radius_in_body_radii"]
    acceleration = 2.0 * math.pi * n ** 3 * inputs["body_circumference_paris_feet"] / inputs["orbital_period_s"] ** 2
    return {"fall_in_first_second_paris_feet": acceleration / 2.0}


# --- T5: annihilation ---------------------------------------------------------------------------------------
@observable("photon.pair_peaks")
def pair_peaks(inputs, ctx):
    """T5: each of the two waves released when an electron and a positron at rest cancel carries m c^2.  When a
    gamma ray makes a pair inside a detector and the positron then cancels with an electron, each of the two
    waves that leaves the detector takes m c^2 out of the recorded energy."""
    rest_energy_kev = ctx.constants["m_e"] * ctx.constants["c"] ** 2 / ctx.constants["e"] / 1.0e3
    if "annihilation_photon_kev" in ctx.outputs:
        if inputs.get("photons") != 2:
            raise Abstain("out of scope: the manuscripts state the release as two waves only")
        return {"annihilation_photon_kev": rest_energy_kev}
    return {"escape_peak_kev": inputs["gamma_energy_kev"] - inputs["escaped_annihilation_quanta"] * rest_energy_kev}


# --- where the manuscripts are silent ---------------------------------------------------------------------------
@observable("photoelectric.stopping_potential_difference")
def stopping_potential_difference(inputs, ctx):
    raise Abstain(LIGHT_QUANTA)


@observable("scattering.scattered_wavelength")
def scattered_wavelength(inputs, ctx):
    raise Abstain(LIGHT_QUANTA)


@observable("photon.compton_edge")
def compton_edge(inputs, ctx):
    raise Abstain(LIGHT_QUANTA)


@observable("photon.incoherent_cross_section")
def incoherent_cross_section(inputs, ctx):
    raise Abstain(LIGHT_QUANTA)


@observable("photon.delayed_choice_interferometer")
def delayed_choice_interferometer(inputs, ctx):
    raise Abstain(LIGHT_QUANTA)


@observable("magnetism.rotation_field")
def rotation_field(inputs, ctx):
    raise Abstain("out of scope: the manuscripts assert the electron's moment, mu_B (1 + alpha/2 pi) (Cheat Sheet L725-L727), "
                  "but not what carries the magnetism of steel, nor the electron's angular momentum")


@observable("atomic_beam.magnetic_splitting")
def magnetic_splitting(inputs, ctx):
    raise Abstain("out of scope: the manuscripts give two end states for a defect at a measuring boundary (Preprint L1923) and the "
                  "electron's moment (Cheat Sheet L727), but no rule for an atom in a field gradient and no shell structure that says which electrons of silver count")


@observable("cathode_rays.mass_to_charge")
def mass_to_charge(inputs, ctx):
    raise Abstain("out of scope: the electron's mass and charge are inputs of the model")


@observable("blackbody.radiation")
def blackbody_radiation(inputs, ctx):
    raise Abstain("out of scope: the manuscripts have no statistical mechanics of the medium's modes; a continuum with equipartition would give Rayleigh and Jeans's law, which fails")


@observable("contact.charge_density")
def contact_charge_density(inputs, ctx):
    raise Abstain("out of scope: no theory of condensed matter")


@observable("contact.charge_sign")
def contact_charge_sign(inputs, ctx):
    raise Abstain("out of scope: no theory of condensed matter")


@observable("gas.sound_speed")
def gas_sound_speed(inputs, ctx):
    raise Abstain("out of scope: no thermodynamics of a gas of atoms; the medium's own wave speed is c")


@observable("gravity.body_mean_density")
def body_mean_density(inputs, ctx):
    raise Abstain("out of scope: G is an input of the model (the medium's density is defined from it, Preprint L287)")


@observable("xray.k_alpha")
def k_alpha(inputs, ctx):
    raise Abstain("out of scope: no statement on atoms with more than two electrons")


@observable("atom.rydberg_frequency")
def rydberg_frequency(inputs, ctx):
    raise Abstain("out of scope: the manuscripts give the shell energies (Cheat Sheet L4026-L4039) but not the frequency of the light an atom emits; "
                  "with E = hbar omega applied to that light this would be Bohr's formula (same question as for the photoelectric law: needs the author)")


@observable("nucleus.alpha_half_life")
def alpha_half_life(inputs, ctx):
    raise Abstain("out of scope: tunnelling through the barrier is a roadmap entry of the manuscripts (Preprint L2238) with no formula in Z, A and Q")


@observable("atom.collision_maxima_spacing")
def collision_maxima_spacing(inputs, ctx):
    raise Abstain("out of scope: that an electron gives an atom exactly the energy h c / wavelength of the atom's resonance line needs the frequency "
                  "condition for light, which the manuscripts do not state (same question as for the photoelectric law: needs the author)")

