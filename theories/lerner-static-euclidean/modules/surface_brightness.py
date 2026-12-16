"""Static Euclidean universe of Lerner, Falomo and Scarpa: the Tolman exponent.  Additive module (helper pk-decisive).

The law is the source's own (arXiv:1405.0275, p.2): "in a static (non expanding) Universe ... the SB is
expected to dim only by a factor (1 + z)" in bolometric units; with [H3], F = L / [4 pi d^2 (1 + z)], and
r = R / d.

The answer is given in the row's own geometry and with the source's own statement about evolution, and only
then restated in the frame of the published reduction:
  - evolution: NONE.  "We therefore do not expect any evolutionary effects either in size or luminosity" (p.8).
  - geometry: [H2], d = c z / H0, which the source insists on against the ln(1 + z) of Lubin & Sandage's
    tired-light redo (p.9).

The source's own test is on other galaxies (ultraviolet-selected discs, its Table 5) and is not what this eval
scores; it also disputes the local comparison sample of the paper scored here (p.9).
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
    # The source: "We therefore do not expect any evolutionary effects either in size or luminosity" (p.8).
    evolution = [0.0, 0.0]
    answers = []
    for index, suffix in enumerate(("r", "i")):
        z = np.asarray(inputs[f"redshift_{suffix}"], dtype=float)
        reference = np.asarray(inputs[f"reference_distance_c_over_h0_{suffix}"], dtype=float)
        frame = inputs["exponent_per_dex_of_radius"] * float(np.mean(np.log10(angular_size_distance(z, ctx) / reference)))
        answers.append(LAW_EXPONENT - evolution[index] + frame)
    return {"apparent_exponent": answers}
