"""A classical alpha particle and the Coulomb barrier: it crosses or it does not."""
import math

from pe_theory import Abstain, observable


@observable("nucleus.alpha_half_life")
def alpha_half_life(inputs, ctx):
    c = ctx.constants
    z_daughter, a_daughter = inputs["Z"] - 2, inputs["Z"] + inputs["N"] - 4
    radius = ctx.parameters["cb_radius_per_cube_root_fm"] * 1.0e-15 * a_daughter ** (1.0 / 3.0)
    barrier_mev = 2.0 * z_daughter * c["e"] ** 2 / (4.0 * math.pi * c["epsilon_0"] * radius) / (1.0e6 * c["eV"])
    if inputs["Q_alpha_MeV"] < barrier_mev:
        raise Abstain(f"classically forbidden: the alpha particle has {inputs['Q_alpha_MeV']:.2f} MeV and the Coulomb barrier is "
                      f"{barrier_mev:.0f} MeV high; it never crosses, the nucleus is predicted stable, and there is no half-life to report")
    raise Abstain("above the barrier a classical particle leaves in the time it takes to cross the nucleus; that is not a decay with a half-life")
