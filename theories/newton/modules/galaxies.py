"""Newtonian gravity, visible matter only."""
import numpy as np
from pe_theory import observable


def baryonic_speed_squared(inputs):
    """V^2 of the visible matter: gas + stars at the adopted mass-to-light ratios.

    SPARC writes an outward pull as a negative speed, hence v|v|.
    """
    gas, disk, bulge = (np.asarray(inputs[key], dtype=float) for key in ("v_gas_kms", "v_disk_kms", "v_bulge_kms"))
    return gas * np.abs(gas) + inputs["upsilon_disk"] * disk * np.abs(disk) + inputs["upsilon_bulge"] * bulge * np.abs(bulge)


@observable("galaxy.rotation_curve")
def rotation_curve(inputs, ctx):
    squared = baryonic_speed_squared(inputs)
    # Where the visible matter pulls outward there is no circular orbit; report a token 1 km/s.
    return {"v_circ_kms": np.sqrt(np.maximum(squared, 1.0))}
