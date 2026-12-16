"""Wide binary stars in the field of the Galaxy (galaxies/wide-binaries).

The algebraic law has no external-field effect of its own; the quasi-linear field equation is
adopted for this one question (an added postulate, declared in observables.d/wide_binaries.yaml)
with the interpolating function and a0 of the row.  See external_field.py.
"""
import sys

from pe_theory import observable

import external_field

# The row's interpolating function.  modules/galaxies.py registers observables when it is executed, so it
# is not imported a second time: the copy the SDK has already loaded (modules load in alphabetical order) is used.
galaxies = sys.modules["theory_module_galaxies"]


@observable("binary.gravity_boost")
def gravity_boost(inputs, ctx):
    """Sphere-averaged radial attraction over G M / r^2 where the internal field is far below the
    external one.  The separation is not used: the limit has no dependence on it."""
    ratio = inputs["external_acceleration_m_s2"] / ctx.parameters["a0_m_s2"]
    return {"gravity_boost": external_field.boost_quasilinear(galaxies.nu, ratio)}
