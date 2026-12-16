"""More of what is general relativity's, run from the status quo's modules and not retyped.  Imports, not results.

Added when the board grew (session 3).  By P1-P3 (Lovelock) the medium obeys Einstein's equations: its
tensor waves have no mass term and no dispersion, and a binary loses energy by the quadrupole formula.  With
P5 the homogeneous solution is a Robertson-Walker metric, and with P4 light follows its null rays: intervals
stretch by 1 + z and surface brightness falls as (1 + z)^4 whatever a(t) is.

P7 does not change the first two.  Its breathing mode is a scalar with rest frequency M c = 5e36 per second
(modules/short_range.py): the tensor waves are untouched by an R^2 term, and a binary whose orbital frequency
is forty orders of magnitude lower cannot radiate the scalar.

The surface-brightness module asks this row's modules/cosmology.py for the background (flat Lambda-CDM, P5),
which is the status quo's function handed on there.
"""
from pe_theory import borrow

borrow("status-quo", "modules/gw_dispersion.py")
borrow("status-quo", "modules/white_dwarf_binaries.py")
borrow("status-quo", "modules/time_dilation.py")
borrow("status-quo", "modules/surface_brightness.py")
