"""What the model says about the quantum-era laboratory, written down in LEDGER.md before the evals were read.

Two statements, both expected to fail where they differ from quantum mechanics.

LOCALITY (P1 with P4).  The medium is one classical continuous field and matter and radiation are its
excitations, so what a detector does depends on the fields in its past cone: for two systems measured far
apart the model is a local hidden-variable theory.  Bell's inequalities apply.  The explicit local models that
reach the bounds are Bell's and are borrowed from the row 'local-hidden-variables' (two stations: his sign
model, CHSH exactly 2 at the arrangements of the experiments; Clauser-Horne ratio 1; four photons: the local
limit).  Light in this model is a wave with a definite polarization that a polarizer passes by Malus's law,
which puts it inside Leggett's class as well; the bound of that class, 4 - (4/pi)|sin(phi/2)| (Groeblacher
et al. 2007, Eq. 9, as cited by the row 'leggett-nonlocal-realism', whose law this cell is), is the answer.
A wave takes both arms of an interferometer whenever the last beam splitter is
put in, so the fringe visibility is 1 with it and 0 without, early choice or late.
The same wave divides at every beam splitter, so two detectors behind one click together at least as often
as chance (the zero-delay coincidence fraction is at least 1) and two pulses that meet on a beam splitter
leave at least half of the chance coincidences.  Those two bounds are worked out in the row
'classical-wave-light' (its postulate W1: a detector responds to the intensity that falls on it) and are
borrowed from it (LEDGER.md, late entries).

A FLOW WITHOUT SPIN (P8).  One matter excitation is an irrotational flow with a compact phase.  Behind two
slits its density has fringes, and the width of the one-slit pattern over the fringe spacing is a number of
geometry alone, 0.886 d / a (the wavelength cancels).  Its only magnetic moment is that of its circulation:
the gyromagnetic factor is 1, an atom whose flow does not circulate (l = 0) has no moment and makes one beam
in an inhomogeneous field, and every level splits in a magnetic field with g = 1 or not at all.
"""
import math

from pe_theory import borrow, observable
from scipy.optimize import brentq

borrow("local-hidden-variables", "modules/local_models.py", only=["bell.chsh", "bell.ch_ratio", "ghz.four_photon"])
borrow("classical-wave-light", "modules/coincidences.py", only=["photon.zero_delay_coincidences", "photon.pulse_train_interference"])


@observable("bell.leggett")
def leggett(inputs, ctx):
    return {"leggett_s": 4.0 - (4.0 / math.pi) * abs(math.sin(math.radians(inputs["difference_angle_deg"]) / 2.0))}


@observable("interference.delayed_choice")
def delayed_choice(inputs, ctx):
    return {"fringe_visibility": 1.0 if inputs["paths_recombined"] else 0.0}


def half_width_of_one_slit():
    """x with (sin x / x)^2 = 1/2: the one-slit intensity falls to half at sin(angle) = x lambda / (pi a)."""
    return brentq(lambda x: (math.sin(x) / x) ** 2 - 0.5, 1.0, 2.0)


@observable("matterwave.two_slit_fringes")
def two_slit_fringes(inputs, ctx):
    # full width at half maximum 2 x lambda / (pi a), fringe spacing lambda / d, both in angle
    ratio = 2.0 * half_width_of_one_slit() / math.pi * inputs["slit_separation_m"] / inputs["slit_width_m"]
    return {"single_slit_fwhm_over_fringe_spacing": ratio}


def orbital_moments(l):
    """Components along the field of the moment of a flow with l quanta of circulation, in Bohr magnetons (g = 1)."""
    l = round(l)
    return [float(m) for m in range(-l, l + 1)]


@observable("atom.beam_magnetic_deflection")
def beam_magnetic_deflection(inputs, ctx):
    moments = orbital_moments(inputs["orbital_l"])
    repelled = [m for m in moments if m > 0]
    answer = {"number_of_beams": float(len(moments)),
              "repelled_beam_moment_bohr_magnetons": sum(repelled) / len(repelled) if repelled else 0.0}
    return {name: answer[name] for name in ctx.outputs}


@observable("atom.lande_g_factor")
def lande_g_factor(inputs, ctx):
    return {"g_factor": 1.0 if round(inputs["orbital_l"]) > 0 else 0.0}


@observable("magnet.gyromagnetic_g_factor")
def gyromagnetic_g_factor(inputs, ctx):
    return {"gyromagnetic_g_factor": 1.0}
