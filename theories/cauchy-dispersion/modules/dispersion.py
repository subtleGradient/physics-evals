"""Cauchy's dispersion formula: n = A + B/lambda^2 + C/lambda^4 + ..., absorption ignored.

As many terms as there are anchors, so the series passes through them exactly.  The wavelengths
are divided by their geometric mean first, which changes the constants and not the curve.
"""
import math

import numpy as np

from pe_theory import Abstain, observable


@observable("optics.index_from_absorption")
def refractive_index(inputs, ctx):
    anchors = np.asarray(inputs["anchor_wavelength_um"], dtype=float)
    values = np.asarray(inputs["anchor_refractive_index"], dtype=float)
    targets = np.asarray(inputs["target_wavelength_um"], dtype=float)
    if len(anchors) < 1:
        raise Abstain("the constants of the series are found from measured indices; none was given")
    scale = math.exp(np.mean(np.log(anchors)))
    terms = range(len(anchors))
    design = np.stack([(scale / anchors) ** (2 * term) for term in terms], axis=1)
    constants = np.linalg.solve(design, values)
    return {"refractive_index": np.stack([(scale / targets) ** (2 * term) for term in terms], axis=1) @ constants}
