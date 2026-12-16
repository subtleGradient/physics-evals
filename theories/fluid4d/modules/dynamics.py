"""Gravity that moves.  By P1-P3 the medium obeys Einstein's equations, so waves, radiating binaries
and self-gravitating bodies are general relativity's and are borrowed from status-quo's module.
One thing is this model's own: the medium's response (P6) also acts in the solar system.  Here only its
spherical part around an isolated Sun, which is negligible at Saturn; the quadrupole that P6 gives in the
Galaxy's field is not negligible and is in modules/galactic_field.py."""
from pe_theory import borrow, observable

import medium

relativity = borrow("status-quo", "modules/dynamics.py", exclude=["orbit.anomalous_acceleration"])


@observable("orbit.anomalous_acceleration")
def anomalous_acceleration(inputs, ctx):
    # The equilibrium tension of the medium pushes (Schwarzschild-de Sitter, as in general relativity);
    # its critical response pulls, by g_N exp(-sqrt(g_N / a0)) well inside the crossover.
    tension = relativity.anomalous_acceleration(inputs, ctx)["extra_acceleration_m_s2"]
    g_newton = inputs["gm_m3_s2"] / inputs["orbit_radius_m"] ** 2
    return {"extra_acceleration_m_s2": tension + float(medium.excess(g_newton, ctx))}
