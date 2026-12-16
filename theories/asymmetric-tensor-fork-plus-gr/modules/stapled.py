"""asymmetric-tensor-fork with general relativity stapled in.

Everything the fork answers itself is borrowed from theories/asymmetric-tensor-fork unchanged.  Where the fork's own
dynamics fails or is silent for gravity that moves, this row takes general relativity's answer instead, by the
postulate the fork carried until version 0.1:

  F2  The symmetric part of the tensor is a general ten-component strain and obeys Einstein's equations.

F2 is not the medium's: the author's field equation (eq. 29) gives linearised general relativity only when the
strain is given six components that his tensor does not have (theories/asymmetric-tensor-fork/derivations/FIELD_EQUATION.md,
Result 3), and its non-linear completion is Einstein's theory whole.  The cells it fills are borrowed from
theories/status-quo and are drawn as such.  This row exists to show what the import buys and what it costs; it is
not the model and it is not a headline row.
"""
import _fork  # noqa: F401  (puts the fork's modules on the path: they import medium.py by name)
from pe_theory import borrow, observable

FORK = "asymmetric-tensor-fork"
for module in ("atomic", "cosmology", "galaxies", "gravity", "nuclear", "particle", "quantum", "scope", "tabletop"):
    borrow(FORK, f"modules/{module}.py")
borrow(FORK, "modules/lorentz.py", exclude=["gw.polarization_content", "lorentz.electron_kinetic_anisotropy"])
borrow(FORK, "modules/dynamics.py", only=["gw.speed", "orbit.anomalous_acceleration", "gw.dispersion_amplitude"])

# General relativity, borrowed: the quadrupole formula, the post-Keplerian relations, no Nordtvedt effect, a constant
# G, no preferred frame, the equal delay of gravitational waves and light; and special relativity's calculation of what
# a trapped ion would show if matter and light had different limiting speeds.
borrow("status-quo", "modules/dynamics.py", exclude=["gw.speed", "orbit.anomalous_acceleration"])
borrow("status-quo", "modules/white_dwarf_binaries.py")      # the quadrupole formula again, for a circular orbit of given masses
borrow("status-quo", "modules/lorentz.py", only=["lorentz.electron_kinetic_anisotropy"])


@observable("gw.polarization_content")
def polarization_content(inputs, ctx):
    """F2: the compression alpha_s is fixed by the sources through a constraint, and the two freely propagating
    modes of a ten-component symmetric strain under Einstein's equations are transverse and traceless, for every
    source.  No scalar and no vector part.  The answer is the status quo's."""
    return {name: 0.0 for name in ctx.outputs}
