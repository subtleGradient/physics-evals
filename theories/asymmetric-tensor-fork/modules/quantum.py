"""The quantum pack in the fork: what a local medium with quanta of action says, including where it fails.

Predictions were written before any of these evals was opened: ../LEDGER.md.  Three groups:

  Through Q0, the conservation laws and the author's core radius r_c (the old quantum theory's answer, postulated):
      the Compton shift.
  Through the phase wave of K7 and R (de Broglie's argument, postulated; quantum theory's cells):
      fringe periods of electrons and molecules; delayed choice (a wave on both paths).
  Declined (modules/out_of_scope.py): the photoelectric slope and the Franck-Hertz spacing (Q0 typed in and nothing else),
      the quantized Hall resistance (no exclusion principle), photon cross-sections (no Dirac electron).
  The fork's own statements, which fail:
      a local deterministic medium obeys Bell's, Mermin's and Leggett's inequalities;
      K6 has no state without orbital circulation, and its two magnetic carriers (orbit g = 1, core g = 2 (1 + alpha/2 pi))
      only align or oppose (https://github.com/lilalittle/asymmetric-tensor/blob/1e07bee2e765b237301ef8e69491dc4f3957f010/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L1893-L1928).
"""
import math

from pe_theory import Abstain, observable

import defect


# --- quanta of light (Q0) ------------------------------------------------------------------------------------------

@observable("photon.scattered_wavelength_shift")
def scattered_wavelength_shift(inputs, ctx):
    """A quantum of energy h nu (Q0) and momentum h nu / c (K1: a wave of the antisymmetric part carries E / c) meets an
    electron at rest; energy and momentum as in defect.py (R).  The shift is (h / m c)(1 - cos theta), whatever the
    incident wavelength: Compton's and Debye's result of 1923.  h / (m c) is the circumference of the electron's core (K7)."""
    return {"wavelength_shift_m": defect.core_circumference(ctx, ctx.constants["m_e"]) * (1.0 - math.cos(math.radians(inputs["scattering_angle_deg"])))}


# --- matter waves (K7 + R: de Broglie's argument) ----------------------------------------------------------------------

def half_maximum_of_one_slit():
    """x at which (sin x / x)^2 = 1/2: half the width of the one-slit pattern in units of lambda / (pi a).  Bisection."""
    low, high = 1.0, 2.0
    for _ in range(60):
        middle = (low + high) / 2.0
        low, high = (middle, high) if (math.sin(middle) / middle) ** 2 > 1.0 / 2.0 else (low, middle)
    return (low + high) / 2.0


@observable("matterwave.two_slit_fringes")
def two_slit_fringes(inputs, ctx):
    """The phase wave of the electron (defect.phase_wavelength) passes both slits.  One slit of width a gives
    (sin x / x)^2 with x = pi a sin(theta) / lambda, of full width 2 x_half lambda / (pi a) at half maximum; two slits d
    apart give maxima lambda / d apart.  The wavelength cancels in the ratio asked for, so the energy does not enter.
    That the electron lands where its wave is strong is assumed, not derived."""
    return {"single_slit_fwhm_over_fringe_spacing": 2.0 * half_maximum_of_one_slit() * inputs["slit_separation_m"] / (math.pi * inputs["slit_width_m"])}


@observable("matterwave.grating_first_order_angle")
def grating_first_order_angle(inputs, ctx):
    """First maximum of a grating of period d for the phase wave of a molecule of total mass M: sin(theta) = lambda / d."""
    wavelength = defect.phase_wavelength(ctx, inputs["mass_u"] * ctx.constants["m_u"], inputs["speed_m_s"] / ctx.constants["c"])
    return {"first_order_angle_rad": math.asin(wavelength / inputs["grating_period_m"])}


@observable("interference.delayed_choice")
def delayed_choice(inputs, ctx):
    """The wave takes both paths in every run.  Whether the counts at one port are modulated is decided when the
    wave reaches the place of the output beam splitter: full modulation if it is there, none if not, whenever
    that was chosen.  Nothing here depends on the source's statistics."""
    return {"fringe_visibility": float(inputs["paths_recombined"])}


@observable("photon.pulse_train_interference")
def pulse_train_interference(inputs, ctx):
    """Successive pulses of one source meet on a balanced beam splitter (Hong, Ou and Mandel's arrangement).

    In the fork each pulse is a wave of the medium (K1) that carries one quantum, taken whole at one place (Q0), and
    the quantum goes where the local wave is strong (de Broglie's guidance, asserted as for matter waves).  That is
    why the light behind a single beam splitter can show fewer coincidences than a wave alone would: the measured
    fractions G(0), G(1), G(2) are taken as given.

    At the second beam splitter the wave of pulse k (short arm, weight a) meets the wave of pulse k - 1 (long arm,
    weight b) with a relative phase p that differs from pair to pair.  Where the two overlap (a fraction M of the
    time), the wave leaves by the two ports with intensities (1 +- cos p) / 2, and each of the two quanta is guided by
    it on its own: they leave by different ports with probability sin^2(p) / 2, on average 1/4, against 1/2 where the
    pulses do not overlap.  So, with u = a b / (a + b)^2,

        zero delay / far  = (1 - 2u) G(0) + 2u G(1) (1 - M / 2)        (quantum mechanics has 1 - M)
        one period / far  = (1 - 2u) G(1) + u [G(0) + G(2)]            (no interference term; the same as any field's)

    The dip cannot go below half of its distinguishable value: the bound of every classical-wave account.  u and M are
    properties of the apparatus and the source and are read from the reference measurement with these same formulas;
    an overlap above 1 is not possible, so M is capped there (LEDGER.md, addendum 4)."""
    g0, g1, g2 = (inputs["hbt_" + name + "_fraction"] for name in ("zero_delay", "one_period", "two_period"))
    r0, r1, r2 = (inputs["reference_hbt_" + name + "_fraction"] for name in ("zero_delay", "one_period", "two_period"))
    u = (inputs["reference_one_period_fraction"] - r1) / (r0 + r2 - 2.0 * r1)
    different_ports = (inputs["reference_zero_delay_fraction"] - (1.0 - 2.0 * u) * r0) / (2.0 * u * r1)      # 1 - M / 2
    overlap = min(1.0, max(0.0, 2.0 * (1.0 - different_ports)))
    return {"zero_delay_fraction": (1.0 - 2.0 * u) * g0 + 2.0 * u * g1 * (1.0 - overlap / 2.0),
            "one_period_fraction": (1.0 - 2.0 * u) * g1 + u * (g0 + g2)}


# --- entanglement: a local deterministic medium ------------------------------------------------------------------------------

def sawtooth(angle_deg):
    """Correlation of the most favourable local model that the author's measurement rule suggests.  Each pair carries
    one shared direction; each station gives +1 when that direction is within a right angle of its own setting on the
    sphere (for a polarizer: within 45 degrees of its axis, https://github.com/lilalittle/asymmetric-tensor/blob/1e07bee2e765b237301ef8e69491dc4f3957f010/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L1893-L1928).
    The product of the two outcomes then averages to 1 - 2 |angle| / pi: a sawtooth where quantum mechanics has a cosine."""
    turn = 2.0 * math.pi
    wrapped = abs((math.radians(angle_deg) + math.pi) % turn - math.pi)
    return 1.0 - 2.0 * wrapped / math.pi


@observable("bell.chsh")
def chsh(inputs, ctx):
    """K1: one wave operator with one speed c, so nothing done at one station reaches the other sooner than light.
    P Sec. 13.3: outcomes are determined.  With settings chosen freely at space-like separation the medium is a local
    deterministic model and |S| cannot exceed 2 (Bell 1964; Clauser, Horne, Shimony and Holt 1969).  The author's
    objection (Preprint l. 2267) holds for static settings only, and his expression contains no settings (LEDGER.md).

    The answer is the sawtooth model at full contrast, oriented as the source is: the sign of the correlation along Z,
    and the two stations' angles subtract or add according to the sign of the correlation along X.  A local model is
    not obliged to be noisy, so the measured contrast and readout are not applied.  This is Bell's own model and the
    answer of theories/local-hidden-variables, to the digit."""
    same_sense = inputs["correlation_zz"] * inputs["correlation_xx"] > 0
    sign = math.copysign(1.0, inputs["correlation_zz"])

    def correlation(a, b):
        return sign * sawtooth(a - b if same_sense else a + b)

    (a0, a1), (b0, b1) = inputs["setting_a_deg"], inputs["setting_b_deg"]
    return {"chsh_s": abs(correlation(a0, b0) + correlation(a0, b1) + correlation(a1, b0) - correlation(a1, b1))}


@observable("bell.ch_ratio")
def ch_ratio(inputs, ctx):
    """For one detector per side the same locality gives P(++|ab) <= P(+0|ab') + P(0+|a'b) + P(++|a'b') (Clauser and
    Horne 1974; Eberhard 1993), whatever the source, the efficiencies and the background.  The fork answers the
    bound, which a local model can reach: it has no preferred local model of this source."""
    return {"ch_ratio": 1.0}


@observable("ghz.four_photon")
def four_photon(inputs, ctx):
    """In a local deterministic model each photon carries its answers x_i and y_i = +-1.  Then
    (x x x x)(x y x y)(x x y y)(x y y x) = 1 for every set of photons, so the fourth product is the product of the
    other three, and for three numbers +-1 the product is at least any sum with an even number of signs changed, minus 2.
    The fork answers that lower edge of the local range, and Mermin's bound 2 for the combination."""
    given = [inputs["correlation_xxxx"], inputs["correlation_xyxy"], inputs["correlation_xxyy"]]
    signs = [(1, 1, 1), (1, -1, -1), (-1, 1, -1), (-1, -1, 1)]
    edge = max(sum(sign * value for sign, value in zip(triple, given)) for triple in signs) - 2.0
    return {"correlation_xyyx": max(edge, -1.0), "mabk_value": 2.0}


@observable("bell.leggett")
def leggett(inputs, ctx):
    """The medium's photons have a definite polarization and obey Malus's law one by one (Preprint Sec. 13.3), so the
    fork is inside Leggett's class (and, being local, a small part of it).  The class allows at most
    4 - (4 / pi) |sin(phi / 2)| for this combination (Leggett 2003; Groeblacher et al. 2007, Eq. 9).  The fork answers
    that bound, the most it could say: the answer of theories/leggett-nonlocal-realism."""
    return {"leggett_s": 4.0 - (4.0 / math.pi) * abs(math.sin(math.radians(inputs["difference_angle_deg"]) / 2.0))}


# --- moments in a field: orbit (K6) and core (K7), aligned or opposed ----------------------------------------------------------

def circulation_quanta(orbital_l, spin_s):
    """Orbital circulation of the level in units of hbar, as K6 has it.  K6 closes every orbit with m v r = n hbar,
    n >= 1: a single electron cannot be without circulation.  Two electrons can circulate in opposite senses.  So a
    level with an odd number of unpaired electrons (2 S odd) that spectroscopy labels L = 0 has circulation 1 here."""
    lone_electron = round(2 * spin_s) % 2 == 1
    return max(orbital_l, 1) if lone_electron else orbital_l


@observable("atom.beam_magnetic_deflection")
def beam_magnetic_deflection(inputs, ctx):
    """In a field gradient each carrier of moment ends along the field or against it (Preprint Sec. 13.3).  The orbit
    carries L Bohr magnetons, the cores 2 S (1 + alpha / 2 pi).  The components are +-L +- 2 S (1 + alpha / 2 pi);
    components closer than a quarter of a magneton fall on one deposit.  The repelled beam is the outermost one."""
    orbit = circulation_quanta(inputs["orbital_l"], inputs["spin_s"])
    cores = 2.0 * inputs["spin_s"] * defect.core_moment_bohr_magnetons(ctx)
    components = sorted(sign_orbit * orbit + sign_cores * cores for sign_orbit in (1, -1) for sign_cores in (1, -1))
    quarter = 1.0 / 4.0
    deposits = 1 + sum(1 for lower, upper in zip(components, components[1:]) if upper - lower > quarter)
    return {"number_of_beams": float(deposits), "repelled_beam_moment_bohr_magnetons": components[-1]}


@observable("atom.lande_g_factor")
def lande_g_factor(inputs, ctx):
    """Sublevel spacing over (Bohr magneton times field) = moment over angular momentum.  Orbit and cores aligned
    (J = L + S) or opposed (J = |L - S|); the medium's rule has no other arrangement, so a level with J in between
    has no counterpart in the fork."""
    orbit, cores, total = circulation_quanta(inputs["orbital_l"], inputs["spin_s"]), inputs["spin_s"], inputs["total_j"]
    core_moment = 2.0 * cores * defect.core_moment_bohr_magnetons(ctx)
    quarter = 1.0 / 4.0                                   # quantum numbers are told apart to a quarter of a unit
    if total < quarter:
        raise Abstain("a level with J = 0 does not split")
    if abs(total - (orbit + cores)) < quarter:
        return {"g_factor": (orbit + core_moment) / total}
    if abs(total - abs(orbit - cores)) < quarter:
        return {"g_factor": (orbit - core_moment) / total * (1.0 if orbit > cores else -1.0)}
    raise Abstain("the medium's rule aligns or opposes the orbital and the core moment; a level with J between L + S and |L - S| has no counterpart (a failure of the model, not a question outside it)")
