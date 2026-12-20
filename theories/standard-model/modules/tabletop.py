"""Table-top electromagnetism in the status quo (evals/electromagnetism).  Owner: pk-tabletop.

Five short calculations.  Three are kinematics of light quanta and of special relativity and are
derived here in full; one (magnetization by rotation) rests on two adopted results, named below;
one (the sign of contact charge) is equilibrium thermodynamics with an assumption about its
applicability.  For the charge density of a named polymer the status quo has no calculation and
says so.
"""
import math

from pe_theory import Abstain, observable

GAUSS_PER_TESLA = 1.0e4
ANGSTROM_M = 1.0e-10
FERROMAGNETS_OF_SPIN = ("steel", "iron")


# ---------------------------------------------------------------------------------------------
# Magnetization by rotation (Barnett) -- the same ratio as in the Einstein-de Haas effect
# ---------------------------------------------------------------------------------------------
def larmor_field_tesla(rotation_rad_s, gyromagnetic_ratio):
    """Larmor's theorem.  A carrier with angular momentum J and magnetic moment gamma J in a field B obeys
    dJ/dt = gamma J x B.  Seen from a frame turning with the body at angular velocity W, the rate of
    change is dJ/dt - W x J = gamma J x (B + W/gamma).  So, for every carrier with the same gamma, a
    body turning at W without a field is in the state of a body at rest in the field W/gamma along
    the axis.  For a negative carrier gamma < 0 and the field points against W."""
    return rotation_rad_s / gyromagnetic_ratio


@observable("magnetism.rotation_field")
def rotation_field(inputs, ctx):
    """What carries the magnetism of iron is not derived here.  Adopted: it is the spin of electrons,
    the orbital moment of the 3d shell being almost entirely quenched by the crystal field (Van Vleck),
    and the spin has g = 2 (Dirac's equation; the radiative correction alpha/2pi is a part in a thousand).
    Then gamma = -g e / 2m = -e/m.

    Stated uncertainty: the unquenched orbital share of the moment of iron, which these postulates
    leave uncomputed.  It lowers the effective g by a few percent (from memory); 5 percent is stated."""
    if inputs["material"] not in FERROMAGNETS_OF_SPIN:
        raise Abstain("out of scope: the carriers of this material's magnetism (spin or orbit, and in what shares) are not computed here")
    spin_g = 2.0
    gamma = -spin_g * ctx.constants["e"] / (2.0 * ctx.constants["m_e"])
    rotation = 2.0 * math.pi * inputs["rotation_rate_rps"]
    field = larmor_field_tesla(rotation, gamma) * GAUSS_PER_TESLA
    orbital_share_uncomputed = 0.05
    return {"intrinsic_field_gauss": field}, {"sigma": {"intrinsic_field_gauss": orbital_share_uncomputed * abs(field)}}


# ---------------------------------------------------------------------------------------------
# Photoelectric effect
# ---------------------------------------------------------------------------------------------
@observable("photoelectric.stopping_potential_difference")
def stopping_potential_difference(inputs, ctx):
    """One quantum of energy h nu is absorbed by one electron.  The fastest electron leaves the metal
    with h nu - W, W being the least work of escape; a retarding potential V stops it when
    e V = h nu - W - (contact potential terms that do not depend on the light).  Between two lines
    everything but h nu drops out:  V2 - V1 = (h/e)(nu2 - nu1), the same for every metal.
    Frequencies are c over the given wavelengths; these are air wavelengths, and the refractive
    index of air (3 parts in 10^4) is neglected."""
    h, e, c = ctx.constants["h"], ctx.constants["e"], ctx.constants["c"]
    nu_first = c / (inputs["reference_wavelength_angstrom"] * ANGSTROM_M)
    nu_second = c / (inputs["wavelength_angstrom"] * ANGSTROM_M)
    return {"stopping_potential_difference_v": h / e * (nu_second - nu_first)}


# ---------------------------------------------------------------------------------------------
# Light in a moving medium (Fizeau)
# ---------------------------------------------------------------------------------------------
def drag_coefficient(index, dispersion_per_um, wavelength_um):
    """Special relativity, first order in the speed w of the medium.  In the rest frame of the medium
    light of vacuum wavelength L' has phase velocity c/n(L').  The source is at rest in the laboratory,
    so for light travelling with the medium the frequency in the medium's frame is lower by the factor
    (1 - n w/c): L' = L (1 + n w/c) and n(L') = n + (dn/dL) L n w/c.  Adding velocities,
        u = (c/n' + w)/(1 + w/(c n')) = c/n' + w (1 - 1/n'^2) + O(w^2)
          = c/n + w [1 - 1/n^2 - (L/n) dn/dL].
    The bracket is Fresnel's coefficient plus Lorentz's dispersion term (dn/dL < 0 makes it larger)."""
    return 1.0 - 1.0 / index ** 2 - wavelength_um / index * dispersion_per_um


def fringe_shift_on_reversal(length_m, speed_m_s, index, coefficient, wavelength_m, c):
    """Both beams cross the same length of moving medium, one with the flow and one against; the
    difference of their times is l/(u - k w) - l/(u + k w), u = c/n.  Reversing the flow reverses it,
    so the pattern moves by twice that time difference, times c/lambda fringes."""
    u = c / index
    time_difference = length_m / (u - coefficient * speed_m_s) - length_m / (u + coefficient * speed_m_s)
    return 2.0 * time_difference * c / wavelength_m


@observable("light.moving_medium_fringe_shift")
def moving_medium_fringe_shift(inputs, ctx):
    c = ctx.constants["c"]
    index, wavelength = inputs["refractive_index"], inputs["wavelength_m"]
    k = drag_coefficient(index, inputs["dispersion_dn_dlambda_per_um"], wavelength * 1.0e6)
    shifts = [fringe_shift_on_reversal(length, speed, index, k, wavelength, c)
              for length, speed in zip(inputs["column_length_m"], inputs["medium_speed_m_s"])]
    return {"fringe_displacement_on_reversal": shifts}


# ---------------------------------------------------------------------------------------------
# Scattering of a quantum by a free electron (Compton)
# ---------------------------------------------------------------------------------------------
def compton_wavelength_m(constants):
    return constants["h"] / (constants["m_e"] * constants["c"])


@observable("scattering.scattered_wavelength")
def scattered_wavelength(inputs, ctx):
    """A quantum of energy hc/L and momentum h/L meets a free electron at rest.  Energy and momentum
    are conserved with the relativistic energy of the electron, E^2 = (pc)^2 + (mc^2)^2.  With the
    quantum leaving at angle t: p_e^2 = (h/L)^2 + (h/L')^2 - 2 (h/L)(h/L') cos t from momentum, and
    (hc/L - hc/L' + mc^2)^2 = (p_e c)^2 + (mc^2)^2 from energy.  Subtracting gives
        L' - L = (h/mc)(1 - cos t),
    independent of L.  Electrons bound more tightly than the energy transferred scatter without this
    shift; the question asks for the shifted line."""
    shift_angstrom = compton_wavelength_m(ctx.constants) / ANGSTROM_M
    primary = inputs["primary_wavelength_angstrom"]
    return {"scattered_wavelength_angstrom": [primary + shift_angstrom * (1.0 - math.cos(math.radians(angle)))
                                              for angle in inputs["scattering_angle_deg"]]}


# ---------------------------------------------------------------------------------------------
# An atomic beam in an inhomogeneous field (Stern and Gerlach)
# ---------------------------------------------------------------------------------------------
# Ground terms (S, L, J), from spectroscopy, recalled from memory: adopted, not derived here.
GROUND_TERM = {"silver": (0.5, 0, 0.5), "hydrogen": (0.5, 0, 0.5), "zinc": (0.0, 0, 0.0)}


def lande_g(spin, orbit, total):
    """g_J for LS coupling with g = 1 for the orbit and g = 2 for the spin: the projection of
    L + 2S on J, 1 + [J(J+1) + S(S+1) - L(L+1)] / (2 J (J+1))."""
    if total == 0:
        return 0.0
    return 1.0 + (total * (total + 1) + spin * (spin + 1) - orbit * (orbit + 1)) / (2.0 * total * (total + 1))


@observable("atomic_beam.magnetic_splitting")
def magnetic_splitting(inputs, ctx):
    """The component of angular momentum along the field takes the 2J + 1 values m = -J ... J, and the
    moment along the field is g_J m Bohr magnetons.  The force on the atom is that moment times the
    field gradient, so the beam splits into 2J + 1 beams; the outermost has |m| = J."""
    atom = inputs["atom"]
    if atom not in GROUND_TERM:
        raise Abstain(f"out of scope: the ground term of {atom} is not computed here and not in the module's table")
    spin, orbit, total = GROUND_TERM[atom]
    answers = {}
    if "beam_components" in ctx.outputs:
        answers["beam_components"] = 2.0 * total + 1.0
    if "moment_along_field_bohr_magnetons" in ctx.outputs:
        count = ctx.outputs["moment_along_field_bohr_magnetons"].get("n", 1)
        answers["moment_along_field_bohr_magnetons"] = [lande_g(spin, orbit, total) * total] * count
    return answers


# ---------------------------------------------------------------------------------------------
# Cathode rays
# ---------------------------------------------------------------------------------------------
G_PER_EMU_PER_KG_PER_C = 1.0e4       # 1 kg/C = 1000 g per 0.1 emu


@observable("cathode_rays.mass_to_charge")
def cathode_ray_mass_to_charge(inputs, ctx):
    """Cathode rays are electrons pulled out of the cathode and the gas: one kind of particle, whatever
    the gas and whatever the cathode.  At Thomson's speeds (a tenth of the speed of light at most)
    the relativistic increase of the mass is under one percent and is neglected."""
    ratio = ctx.constants["m_e"] / ctx.constants["e"] * G_PER_EMU_PER_KG_PER_C
    return {"mass_to_charge_g_per_emu": [ratio for _ in inputs["gas"]]}


# ---------------------------------------------------------------------------------------------
# Contact electrification
# ---------------------------------------------------------------------------------------------
@observable("contact.charge_density")
def contact_charge_density(inputs, ctx):
    raise Abstain("out of scope: no calculation from the name of a commercial insulator to the charge it keeps after contact; "
                  "the triboelectric series is empirical")


@observable("contact.charge_sign")
def contact_charge_sign(inputs, ctx):
    """Two bodies that can exchange electrons are in equilibrium when their electrochemical potentials
    are equal.  Before contact the potentials lie below the vacuum level by the work functions, so
    electrons flow to the body with the larger work function, and it is left negative.

    Assumed, not derived: that a momentary contact with an insulator reaches this equilibrium at its
    surface, and that a work function from the literature describes the surface that was touched.

    The work function is given as a range.  The answer is the mean sign if the true value is
    equally likely anywhere in the range: +1 if the whole range lies below the counter-body's work
    function, -1 if above, in between otherwise."""
    low, high = inputs["work_function_low_ev"], inputs["work_function_high_ev"]
    counter = inputs["counter_work_function_ev"]
    if high <= low:
        if low == counter:
            return {"charge_sign": 0.0}
        return {"charge_sign": 1.0 if low < counter else -1.0}
    share_below = min(1.0, max(0.0, (counter - low) / (high - low)))
    return {"charge_sign": 2.0 * share_below - 1.0}
