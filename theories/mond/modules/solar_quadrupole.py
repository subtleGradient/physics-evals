"""The Galaxy's field inside the solar system (dynamics/solar-system-quadrupole).

As for wide binaries, the algebraic law needs a field equation to say anything here; the quasi-linear
one is adopted, with the row's interpolating function and a0.  See external_field.py.
"""
import sys

from pe_theory import observable

import external_field

galaxies = sys.modules["theory_module_galaxies"]          # the row's interpolating function (see wide_binaries.py)


@observable("orbit.external_field_quadrupole")
def external_field_quadrupole(inputs, ctx):
    return {"quadrupole_s2": external_field.quadrupole_s2(galaxies.nu, inputs["external_acceleration_m_s2"],
                                                          ctx.parameters["a0_m_s2"], inputs["gm_m3_s2"])}
