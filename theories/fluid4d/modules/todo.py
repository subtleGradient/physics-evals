"""What the medium claims and this directory does not yet compute: one line per group of observables.

Until 0.6 these cells ran other rows' code (general relativity's and flat Lambda-CDM's through the status quo,
mond's flux integral, local-hidden-variables' Bell cells, semiclassical-radiation's coincidences) or retyped
their calculations.  Those borrows are removed.  The postulates do claim these domains, so each cell is a TODO
and not 'out of scope': the reason says what the row would have to write, from P1-P7, in this directory.  Nothing
here computes anything; a TODO is scored as an abstention.
"""
from pe_theory import Abstain, observable

REASONS = {
    "todo: the static field of a body as a solution of the medium's equations of motion, written in this directory "
    "(P1-P3 give Einstein's equations by Lovelock's theorem, cited, not run; until 0.6 general relativity's code was run here)":
        "orbit: perihelion_advance; light: deflection shapiro_delay; clock: gravitational_redshift; gyro: precession; bh: shadow_diameter",
    "todo: the weak-field, slow-motion limit of the medium's equations of motion (an inverse-square pull in the three space "
    "directions of P1), written in this directory; until 0.6 the status quo's Newtonian calculation was run here":
        "orbit: distance_from_period; gravity: surface_fall_from_orbit",
    "todo: waves of the medium and bodies that radiate them (P1-P3: two transverse polarizations at c; P7's scalar is too "
    "heavy to be radiated), solved in this directory; until 0.6 general relativity's code was run here":
        "gw: speed potential_delay dispersion_amplitude; binary: orbital_decay post_keplerian orbital_decay_from_masses; freefall: self_gravity",
    "todo: the medium's statement that its stiffness 1/kappa is a material constant (P3) and that its ground state has no "
    "rest frame (P2), turned into the asked number in this directory; until 0.6 the status quo's code was run here":
        "gravity: constant_drift preferred_frame",
    "todo: the null tests from P2 (no rest frame) and P4 (one light cone, universal coupling), written in this directory "
    "for each apparatus; until 0.6 special and general relativity's code was run here":
        "lorentz: light_speed_anisotropy electron_kinetic_anisotropy doppler_two_laser_resonance photon_time_of_flight; "
        "freefall: eotvos_parameter; gw: polarization_content",
    "todo: the kinematics of light on the one cone (P2, P4) for a moving observer, a signal and light in moving water, written "
    "in this directory (the medium has no electromagnetic field of its own; until 0.6 the status quo's code ran or was retyped here)":
        "light: annual_aberration moving_medium_fringe_shift; em: propagation_delay",
    "todo: the expansion of a uniform medium with tension Lambda and the conserved cold component of P5, integrated in this "
    "directory; the acoustic scale and the BAO also need a sound horizon, i.e. a photon-baryon plasma the postulates do not "
    "describe (until 0.6 flat Lambda-CDM's code was run here)":
        "cosmo: distance_modulus distance_modulus_absolute bao bao_absolute hubble_rate cmb_acoustic_scale",
    "todo: light on the null rays of the uniform medium's Robertson-Walker metric (P1-P5), written in this directory; until "
    "0.6 the status quo's code was run here":
        "cosmo: cmb_temperature time_dilation surface_brightness_dimming",
    "todo: the flux of P6's dark density through a sphere about the pair in the Galaxy's field (Gauss's theorem on the density "
    "of P6, as the Sun's quadrupole is done in modules/galactic_field.py); until 0.6 mond's integral was borrowed here":
        "binary: internal_acceleration_ratio",
    "todo: sources, analysers and detectors as excitations of the medium (P4), to say where inside Bell's local bounds the "
    "row lies.  P1-P7 are local classical field equations, so with free settings no answer of theirs can exceed those "
    "bounds, which the measurements violate: when written, a FAIL (until 0.6 local-hidden-variables' code was run here)":
        "bell: correlations ch_ratio correlation_scan; ghz: fourth_correlation",
    "todo: an emitter as an excitation of the medium (P4) and the phase it gives successive pulses.  Read as a classical wave, "
    "light behind one beam splitter gives a coincidence ratio of at least 1 (Cauchy-Schwarz), against 0.02 measured: when "
    "written, a FAIL (until 0.6 semiclassical-radiation's code was run here)":
        "photon: pulsed_coincidence_ratio",
}


def todo(reason):
    def answer(inputs, ctx):
        raise Abstain(reason)
    return answer


for reason, families in REASONS.items():
    for family in families.split("; "):
        prefix, names = family.split(": ")
        for name in names.split():
            observable(prefix + "." + name)(todo(reason))
