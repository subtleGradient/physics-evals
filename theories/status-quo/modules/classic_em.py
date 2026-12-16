"""Maxwell-Lorentz electrodynamics with special relativity on the classic experiments of
electricity, magnetism and light (evals/electromagnetism).  Owner: pk-classic-em.

Shared physics: the Lorentz transformation (addition of velocities, momentum of a fast particle),
the Lorentz force, and the magnetic moment of an electron with its spin.
"""
import math

from pe_theory import Abstain, observable


def add_velocities(u, w, c):
    """Speed in the laboratory of something moving at u in a frame that moves at w (same line)."""
    return (u + w) / (1.0 + u * w / c ** 2)


@observable("light.drag_coefficient")
def drag_coefficient(inputs, ctx):
    """Light has speed c/n in the rest frame of the water; the water moves at w.  In the laboratory
    the light moves at (c/n + w)/(1 + w/(n c)), so the fraction of w that is added is
        x = [(c/n + w)/(1 + w/(n c)) - c/n] / w = (1 - 1/n^2)/(1 + w/(n c)).
    The index is that of the water for the light's frequency in the water's frame; the Doppler
    shift of that frequency adds Lorentz's dispersion term -(lambda/n) dn/d lambda, which needs the
    dispersion of water and is left out because the question does not supply it."""
    c = ctx.constants["c"]
    n = math.sqrt(inputs["refractive_index_squared"])
    speeds = inputs["medium_speed_m_s"]
    speeds = speeds if isinstance(speeds, list) else [speeds]
    return {"drag_coefficient": [(add_velocities(c / n, w, c) - c / n) / w for w in speeds]}
