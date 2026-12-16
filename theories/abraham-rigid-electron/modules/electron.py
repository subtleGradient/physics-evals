"""Abraham's rigid spherical electron: all inertia is electromagnetic."""
import math

from pe_theory import observable


def momentum_over_mc(beta):
    """Field momentum of a rigid charged sphere moving at beta c through the ether, over m0 c,
    m0 being its mass at low speed (Planck 1906, eq. 24).  The two terms cancel to order beta at
    low speed, so the series is used there."""
    low_speed = 0.01
    if beta < low_speed:
        return beta * (1.0 + 2.0 * beta ** 2 / 5.0)
    return 3.0 / (4.0 * beta) * ((1.0 + beta ** 2) / (2.0 * beta) * math.log((1.0 + beta) / (1.0 - beta)) - 1.0)


def speed_for_momentum(target):
    """Invert the momentum law by bisection; it rises from 0 to infinity on 0 <= beta < 1."""
    low, high = 0.0, 1.0
    for _ in range(200):
        middle = 0.5 * (low + high)
        if middle in (low, high):
            break
        if momentum_over_mc(middle) < target:
            low = middle
        else:
            high = middle
    return 0.5 * (low + high)


@observable("electron.speed_from_magnetic_rigidity")
def speed_from_magnetic_rigidity(inputs, ctx):
    """The magnetic force bends the path to rho with p = e B rho (any momentum law); the speed
    then follows from Abraham's p(beta)."""
    rigidities = inputs["magnetic_rigidity_t_m"]
    rigidities = rigidities if isinstance(rigidities, list) else [rigidities]
    scale = ctx.constants["e"] / (ctx.constants["m_e"] * ctx.constants["c"])
    return {"speed_over_c": [speed_for_momentum(scale * rigidity) for rigidity in rigidities]}
