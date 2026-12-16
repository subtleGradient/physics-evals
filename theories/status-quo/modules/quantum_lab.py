"""The quantum-era laboratory (evals/quantum, the single-particle experiments).  Owner: pk-interference.

Everything here follows from four statements of quantum mechanics that the other modules of the status
quo also use, and from nothing fitted:

  Q1  light of frequency nu exchanges energy in quanta h nu, which carry momentum h / lambda (Einstein 1905, 1916);
  Q2  matter of momentum p propagates as a wave of wavelength h / p (de Broglie), amplitudes add and the
      probability is the squared modulus of the sum;
  Q3  an atom has discrete levels; it takes or gives energy only as differences between them, and a level of
      total angular momentum J has 2J + 1 states with components m = -J ... J along a field;
  Q4  the electron has spin 1/2 with magnetic moment g_s/2 Bohr magnetons, g_s = 2 (1 + alpha / 2 pi + ...)
      (Dirac; Schwinger), and orbital motion has g = 1.

Relativistic kinematics is used where the energies require it (Compton scattering).
"""
import math

from pe_theory import Abstain, observable


def lande_g(orbital_l, spin_s, total_j, spin_g):
    """g_J of a level in Russell-Saunders coupling: the projection of L + g_s S on J (Q3, Q4)."""
    if total_j <= 0:
        raise Abstain("a level with J = 0 has no magnetic moment to first order; g is not defined")
    jj, ll, ss = total_j * (total_j + 1.0), orbital_l * (orbital_l + 1.0), spin_s * (spin_s + 1.0)
    return (jj + ll - ss) / (2.0 * jj) + spin_g * (jj - ll + ss) / (2.0 * jj)


def electron_spin_g(ctx):
    """Q4 to first order in alpha (Schwinger's term); the next term is 1.5e-6 of g."""
    return 2.0 * (1.0 + ctx.constants["alpha"] / (2.0 * math.pi))


@observable("photon.scattered_wavelength_shift")
def compton_shift(inputs, ctx):
    """A quantum (energy hc/lambda, momentum h/lambda, Q1) meets a free electron at rest.  Conservation of
    energy and of both components of momentum, with E^2 = (pc)^2 + (mc^2)^2 for the electron, leaves

        lambda' - lambda = (h / m c) (1 - cos theta),

    independent of lambda.  Binding and motion of the electron broaden the line; they are not computed.
    """
    compton_wavelength = ctx.constants["h"] / (ctx.constants["m_e"] * ctx.constants["c"])
    return {"wavelength_shift_m": compton_wavelength * (1.0 - math.cos(math.radians(inputs["scattering_angle_deg"])))}


@observable("photoelectric.stopping_potential_difference")
def stopping_potential_difference(inputs, ctx):
    """Einstein's equation (Q1): one quantum, one electron, e V_stop = h nu - W.  The work function W and the
    contact potentials are the same at both frequencies and drop out of the difference; the irradiance sets
    how many electrons leave, not how fast."""
    return {"stopping_potential_difference_v": ctx.constants["h"] / ctx.constants["e"] * (inputs["frequency_high_hz"] - inputs["frequency_low_hz"])}


def plateau_resistance(index, ctx):
    """i filled Landau levels: each carries one edge channel of conductance e^2/h (Q2 in a magnetic field;
    the integer is protected by gauge invariance, Laughlin 1981), so R_H = h / (i e^2)."""
    if index <= 0:
        raise Abstain("plateau numbers start at 1")
    return ctx.constants["h"] / (index * ctx.constants["e"] ** 2)


@observable("hall.quantized_resistance")
def quantized_hall_resistance(inputs, ctx):
    return {"hall_resistance_ohm": plateau_resistance(inputs["plateau_index"], ctx)}


@observable("hall.plateau_resistance_difference")
def plateau_resistance_difference(inputs, ctx):
    """Nothing of the host material enters h / (i e^2): two devices on the same plateau have the same resistance."""
    first = plateau_resistance(inputs["plateau_index_a"], ctx)
    second = plateau_resistance(inputs["plateau_index_a"] * inputs["plateau_index_ratio_b_over_a"], ctx)
    return {"relative_resistance_difference": (first - second) / first}


@observable("atom.beam_magnetic_deflection")
def beam_deflection(inputs, ctx):
    """Q3 and Q4.  The force on an atom in a field gradient is (moment component along the field) times the
    gradient; the component is g_J m_J Bohr magnetons with m_J = -J ... J, so the beam splits into 2J + 1
    and the outermost repelled beam has g_J J.  For J = 1/2 there is one repelled beam."""
    total_j = inputs["total_j"]
    g = lande_g(inputs["orbital_l"], inputs["spin_s"], total_j, electron_spin_g(ctx))
    answer = {"number_of_beams": 2.0 * total_j + 1.0}
    if "repelled_beam_moment_bohr_magnetons" in ctx.outputs:
        if total_j > 0.5:
            # several repelled beams: the mean over the repelled states m_J > 0, equally populated
            states = [total_j - k for k in range(int(round(total_j + 0.5)))]
            states = [m for m in states if m > 0]
            answer["repelled_beam_moment_bohr_magnetons"] = abs(g) * sum(states) / len(states)
        else:
            answer["repelled_beam_moment_bohr_magnetons"] = abs(g) * total_j
    return {name: answer[name] for name in ctx.outputs}


def half_width_of_sinc_squared():
    """x > 0 with (sin x / x)^2 = 1/2, by bisection: the half-maximum of one-slit diffraction in units of pi a sin(theta) / lambda."""
    low, high = 1.0, 2.0
    for _ in range(60):
        middle = 0.5 * (low + high)
        if (math.sin(middle) / middle) ** 2 > 0.5:
            low = middle
        else:
            high = middle
    return 0.5 * (low + high)


@observable("matterwave.two_slit_fringes")
def two_slit_fringes(inputs, ctx):
    """Q2 in the far field.  One slit of width a gives the intensity (sin x / x)^2 with x = pi a sin(theta)/lambda,
    whose full width at half maximum is 2 x_half lambda / (pi a) = 0.886 lambda / a.  Two slits d apart add
    amplitudes with phase difference 2 pi d sin(theta)/lambda: maxima lambda/d apart under the same envelope.
    The ratio is (2 x_half / pi) d / a; the wavelength, and with it the energy and the mass, cancel."""
    ratio = 2.0 * half_width_of_sinc_squared() / math.pi * inputs["slit_separation_m"] / inputs["slit_width_m"]
    return {"single_slit_fwhm_over_fringe_spacing": ratio}


@observable("matterwave.grating_first_order_angle")
def grating_first_order_angle(inputs, ctx):
    """Q2: lambda = h / (m v) for the centre of mass of any body, and maxima behind a grating of period d where
    the path difference between neighbouring slits is a whole number of wavelengths, sin(theta_n) = n lambda / d."""
    wavelength = ctx.constants["h"] / (inputs["mass_u"] * ctx.constants["m_u"] * inputs["speed_m_s"])
    sine = wavelength / inputs["grating_period_m"]
    if sine >= 1.0:
        raise Abstain("the wavelength exceeds the grating period: there is no first order")
    return {"first_order_angle_rad": math.asin(sine)}


@observable("atom.lande_g_factor")
def lande_g_factor(inputs, ctx):
    """Q3 and Q4 for a level that is one Russell-Saunders term.  Mixing of terms by the spin-orbit interaction
    (strong in heavy atoms) is not computed: the answer is for the label as given, without a stated
    uncertainty, and is expected to be off where the label is a poor description."""
    return {"g_factor": lande_g(inputs["orbital_l"], inputs["spin_s"], inputs["total_j"], electron_spin_g(ctx))}


@observable("electron.inelastic_collision_spacing")
def inelastic_collision_spacing(inputs, ctx):
    """Q3 with Bohr's frequency condition (Q1).  The level reached from the ground level by the resonance line
    lies hc/lambda above it.  An electron that has gained that energy can lose it all in one collision and is
    then stopped by the retarding potential; the current dips each time the accelerating potential passes a
    multiple of hc / (e lambda).  The energy an electron gains over one mean free path before colliding is
    not computed (it would need the pressure and the cross-section)."""
    return {"current_maxima_spacing_v": ctx.constants["h"] * ctx.constants["c"] / (ctx.constants["e"] * inputs["resonance_wavelength_m"])}
