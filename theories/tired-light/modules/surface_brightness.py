"""Tired light: the Tolman surface-brightness exponent.  Additive module (helper pk-decisive, session 3).

The law, from the postulates in modules/cosmology.py.  P1: static Euclidean space, so a source of radius R at
distance d subtends R/d and its light is spread over 4 pi d^2.  P2: each photon arrives with 1/(1 + z) of its
energy and nothing else happens to it (no change of arrival rate).  Flux L / [4 pi d^2 (1 + z)], solid angle
pi R^2 / d^2: flux per solid angle proportional to (1 + z)^-1.

The answer is given in the row's own geometry and with the row's own statement about evolution, and only
then restated in the frame of the published reduction:
  - evolution: NONE.  P3 says the universe looks the same at all times, so the galaxies seen at a distance
    are statistically those seen here; the row subtracts nothing.  (Lubin & Sandage argue, p.22, that a static
    universe need not be in a steady state and that stars must have faded; this row's P3 is the steady state.)
  - geometry: d = (c/H0) ln(1 + z), which is also the distance Lubin & Sandage used for their tired-light redo.
"""
import sys

import numpy as np
from pe_theory import observable

LAW_EXPONENT = 1.0


def angular_size_distance(z, ctx):
    """In units of c/H0."""
    laws = sys.modules["theory_module_cosmology"].laws(ctx)
    return laws.transverse_distance(z)              # static space: the distance itself, no factor 1/(1 + z)


@observable("cosmo.surface_brightness_dimming")
def surface_brightness_dimming(inputs, ctx):
    # P3: the universe looks the same at all times; no evolution is subtracted (the row's own statement).
    evolution = [0.0, 0.0]
    answers = []
    for index, suffix in enumerate(("r", "i")):
        z = np.asarray(inputs[f"redshift_{suffix}"], dtype=float)
        reference = np.asarray(inputs[f"reference_distance_c_over_h0_{suffix}"], dtype=float)
        frame = inputs["exponent_per_dex_of_radius"] * float(np.mean(np.log10(angular_size_distance(z, ctx) / reference)))
        answers.append(LAW_EXPONENT - evolution[index] + frame)
    return {"apparent_exponent": answers}
