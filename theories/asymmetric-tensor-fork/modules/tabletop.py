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

  T6  A transition of one atom takes up or gives off one transverse wave of the energy between its shells
      (C#L4036-L4039), and a wave of energy E has the frequency E / hbar (used at C#L1833; an input at P#L1179).

Not answered: photoemission from a metal, the scattering of a wave by a free electron, and a wave at a beam
splitter.  The manuscripts describe light as a transverse wave (C#L3505) and print the energy an atom takes up in a
transition; they say nothing about these three.  If light is taken up by any electron in indivisible portions
hbar omega with momentum hbar k (Einstein's postulate, which would be an import of the quantum), the photoelectric
law, the Compton shift and the anticorrelation at a beam splitter follow as in the status quo; if not, the answers
are those of theories/classical-wave-light, which fail.  The choice is the author's (docs/GAPS.md, class 'needs the
author').
"""
import math

from pe_theory import Abstain, observable

LIGHT_QUANTA = ("out of scope: the manuscripts print the energy of the wave an atom takes up in a transition and nothing about photoemission "
                "from a metal, the scattering of a wave by a free electron, or a wave at a beam splitter (in indivisible portions with "
                "momentum hbar k: Einstein's postulate; otherwise the classical answers, which fail)")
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


@observable("photon.pulsed_coincidence_ratio")
def pulsed_coincidence_ratio(inputs, ctx):
    """Coincidences of two detectors behind a beam splitter: the same open question as the delayed-choice eval.
    If a wave divides and each detector fires in proportion to the intensity it receives, the zero-delay peak is at
    least as high as the far peaks behind one beam splitter (ratio >= 1, for any classical wave; in the delay interferometer
    1/2 for pulses of unrelated phase), which fails; if light is taken
    up in indivisible portions the answer is quantum theory's.  The manuscripts print neither."""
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


@observable("nucleus.alpha_half_life")
def alpha_half_life(inputs, ctx):
    raise Abstain("out of scope: tunnelling through the barrier is a roadmap entry of the manuscripts (Preprint L2238) with no formula in Z, A and Q")


# --- T6: the energy of the wave given off in a transition --------------------------------------------------
# The manuscripts print the shell energies, E_n = -Z^2 alpha^2 m c^2 / (2 n^2) (C#L4030), and the energy of the
# "S-wave" taken up in n = 1 -> 2, Delta E = (3/8) alpha^2 m c^2 (C#L4036-L4039); and they use E = hbar omega for
# a wave in another context (C#L1833, a remark inside an argument about relaxation times; P#L1179 takes the
# relation as an input).  One step each gives a line frequency, Delta E / h, and an excitation energy.  Both
# answers below are Bohr's; they were written knowing that they pass, add nothing and could not have failed.

@observable("atom.rydberg_frequency")
def rydberg_frequency(inputs, ctx):
    """N = E_1 / h with E_1 = alpha^2 m c^2 / 2 and alpha = e^2 / (hbar c), the constant of the printed force law
    alpha hbar c / r^2 (C#L4021-L4022), in the units the inputs come in: N = 2 pi^2 m e^4 / h^3 with e in
    electrostatic units and m = e / (c (e/m)) from the charge-to-mass ratio in electromagnetic units.  Times the
    reduced-mass factor the fork applies to every atom (F4)."""
    centimetre = 1.0e-2
    light_speed_cgs = ctx.constants["c"] / centimetre
    charge = inputs["electron_charge_esu"]
    mass_g = charge / (light_speed_cgs * inputs["charge_to_mass_emu_per_g"])
    reduced = 1.0 / (1.0 + mass_g / (ctx.constants["m_p"] * 1.0e3))
    return {"rydberg_frequency_hz": reduced * 2.0 * math.pi ** 2 * mass_g * charge ** 4 / inputs["planck_constant_erg_s"] ** 3}


@observable("atom.collision_maxima_spacing")
def collision_maxima_spacing(inputs, ctx):
    """An atom takes up energy in the amounts of its transitions.  The least amount a mercury atom in its normal
    state takes up is the energy of its resonance line, h c / wavelength, so an electron loses that much at each
    collision that excites, and the maxima of the current are that many volts apart.  The wavelength given is
    the one in air; the index of air (3 parts in 10^4) is not computed by the model and is neglected."""
    nanometre = 1.0e-9
    energy_joule = ctx.constants["h"] * ctx.constants["c"] / (inputs["resonance_line_air_wavelength_nm"] * nanometre)
    return {"maxima_spacing_volt": energy_joule / ctx.constants["e"]}


@observable("atom.valence_term_value")
def valence_term_value(inputs, ctx):
    raise Abstain("out of scope: no statement on atoms with more than two electrons (the printed shells depend on n only; the quantum defect of a "
                  "valence electron needs the screening by the inner ones)")


@observable("gravity.yukawa_strength")
def yukawa_strength(inputs, ctx):
    """The printed fourth-order equation has one Yukawa term, of strength -1 and of the range r_c = 2 G M / c^2 of the source.

    "nabla^2 Phi - r_c^2 nabla^4 Phi = 4 pi G rho_dyn" (P L813) has the point solution
    Phi = -(G M / r)(1 - exp(-r / r_c))  (derivations/FIELD_EQUATION.md, Result 6): Newton's potential times
    [1 + alpha exp(-r / lambda)] with alpha = -1 and lambda = r_c.  The author fixes the range: "substituting the
    mass limit extracts the Schwarzschild radius (r_c = 2GM/c^2)" (P L815).  For a laboratory body of a kilogram
    that is 1.5e-27 m; the test bodies of a torsion balance are lighter.  So at every range a laboratory can
    reach the summed strength is zero, and the law is Newton's inverse square.  Since version 0.2 the galaxy
    law (F1) does not enter either: in the laboratory the total Newtonian field is the Earth's, 1e11 times a0,
    and the departure from Newton is exp(-sqrt(g/a0))."""
    reach = 2.0 * ctx.constants["G"] * 1.0 / ctx.constants["c"] ** 2            # metres, for a source of one kilogram
    asked = inputs["range_m"]
    strength = lambda value: -1.0 if float(value) <= reach else 0.0
    return {"yukawa_strength": [strength(value) for value in asked] if isinstance(asked, (list, tuple)) else strength(asked)}


@observable("matterwave.newton_constant")
def matter_wave_newton_constant(inputs, ctx):
    raise Abstain("out of scope: the manuscripts print no wave equation for an atom (no de Broglie relation, no Schroedinger equation), so nothing "
                  "gives the phase of a matter wave in a gravitational field; that atoms fall as bulk matter does is asserted (P L573), "
                  "and an answer 'the same G' from that sentence alone would restate the status quo's")


@observable("hall.plateau_resistance_difference")
def hall_plateau_resistance_difference(inputs, ctx):
    """The manuscripts print the quantum of Hall resistance as R_K = Z_0 / (2 alpha) (Cheat Sheet L1803, entry 11
    of the table of equivalences of alpha): the impedance of the vacuum and alpha, with nothing of a material in
    the formula.  They do not say in words that it is the same in every material; that is read off the formula.
    On the step of index i a device then has R_K / i, so two devices differ by i_b / i_a - 1: zero for equal
    indices.  That a step of index i has resistance R_K / i is the definition of the constant; the manuscripts
    do not derive the steps."""
    return {"relative_resistance_difference": float(inputs["plateau_index_b"]) / float(inputs["plateau_index_a"]) - 1.0}


@observable("matter.net_charge")
def matter_net_charge(inputs, ctx):
    """Printed: the charges of the proton and of the electron cancel exactly and the neutron has none,
    "|Q_p + Q_e| = 0 ... Q(n^0) = 0" (Cheat Sheet L3470), as a conservation law of the flux through the boundary
    of a closed vortex.  A body's charge is then (protons - electrons) e, whatever its number of neutrons."""
    return {"net_charge_zepto_e": (float(inputs["protons"]) - float(inputs["electrons"])) * 1.0e21}


@observable("collapse.spontaneous_radiation_counts")
def collapse_spontaneous_radiation_counts(inputs, ctx):
    """Declined (reviewer's ruling, 15 December; a first version answered zero).  The manuscripts say that a particle
    settles into "a stationary 3D Helmholtz standing-wave root" when the radiation of an off-resonant oscillation
    has died away (Cheat Sheet L3456), and they name a "wavefunction collapse" at a measuring boundary (P L1926)
    without a rate.  They have no equation of motion for matter at rest from which the absence of radiation
    could be derived, and they do not say whether their collapse disturbs a bound state."""
    raise Abstain("out of scope: no statement about whether matter at rest radiates; the model has no dynamics of a stationary bound state "
                  "from which to derive it, and names a collapse at a measuring boundary (P L1926) without a rate")


@observable("atom.fine_structure_interval")
def fine_structure_interval(inputs, ctx):
    raise Abstain("out of scope: no statement on atoms with more than two electrons, and no spin-orbit coupling (the printed levels depend on n "
                  "only; the Dirac equation is a roadmap entry, P L2263)")


@observable("atom.lande_g")
def lande_g(inputs, ctx):
    raise Abstain("out of scope: the manuscripts assert the electron's moment and give no rule for adding the moments and angular momenta of an atom's electrons")


MATTER_AND_LIGHT = ("out of scope: nothing printed gives the response of atoms or of condensed matter to light (no polarizability, no index "
                    "of refraction of matter; the sourced Maxwell equations are not printed either)")


@observable("gas.refractivity")
def gas_refractivity(inputs, ctx):
    raise Abstain(MATTER_AND_LIGHT)


@observable("gas.refractivity_extrapolation")
def gas_refractivity_extrapolation(inputs, ctx):
    raise Abstain(MATTER_AND_LIGHT)


@observable("dielectric.liquid_index_from_gas")
def liquid_index_from_gas(inputs, ctx):
    raise Abstain(MATTER_AND_LIGHT)


@observable("dielectric.condensed_dispersion_from_gas")
def condensed_dispersion_from_gas(inputs, ctx):
    raise Abstain(MATTER_AND_LIGHT)
