"""Answers to the evals built from the test papers of modified gravity and extra dimensions
(gravity/inverse-square-short-range, dynamics/graviton-mass-bound, galaxies/wide-binaries,
dynamics/solar-system-quadrupole).

All four are the statement that general relativity has one massless spin-2 field and nothing else
that acts between neutral bodies over laboratory or stellar distances.  No parameter, no constant.
"""
from pe_theory import observable


@observable("gravity.inverse_square_deviation_range")
def inverse_square_deviation_range(inputs, ctx):
    """The static weak-field limit of Einstein's equations is Poisson's equation in three space
    dimensions, whose point-source solution is 1/r at every separation far above the Schwarzschild
    radii.  The other forces of the Standard Model between neutral bodies have ranges of atomic size or
    less (massive carriers) or are the electromagnetic backgrounds the experimenters remove.  There is
    no departure of any strength with a range inside the scanned interval: zero, whatever the strength."""
    return {"range_m": 0.0}


@observable("gravity.graviton_mass")
def graviton_mass(inputs, ctx):
    """Linearized Einstein equations in vacuum are the massless wave equation for the metric
    perturbation; gauge invariance forbids a mass term.  Zero, whatever the expansion rate."""
    return {"graviton_mass_ev": 0.0}


@observable("binary.gravity_boost")
def gravity_boost(inputs, ctx):
    """The Newtonian limit is linear: the field of the Galaxy adds to the field of the two stars and
    changes their relative acceleration only through its tide, which at these separations is a small
    correction that both analyses model.  The smooth dark matter of the halo inside the orbit is a
    negligible mass.  The attraction is G M / r^2: one, whatever the external field."""
    return {"gravity_boost": 1.0}


@observable("orbit.external_field_quadrupole")
def external_field_quadrupole(inputs, ctx):
    """The weak field is linear: a uniform external acceleration is removed by going to the freely
    falling frame and leaves no distortion of the Sun's own field.  What remains is the Newtonian tide
    of the Galaxy, of order g_e divided by the distance to its centre (1e-30 s^-2), which is not an
    anomalous term and is three thousand times below the measurement error.  Zero."""
    return {"quadrupole_s2": 0.0}
