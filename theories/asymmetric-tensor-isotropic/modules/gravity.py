"""The static field of one body with the areal form of the metric.

Everything except the metric is theories/asymmetric-tensor/modules/gravity.py:
the same scalar admittance alpha_s^2 = 1 - 2GM/(r c^2), the same statements
about bodies, light and clocks, the same abstention on frame dragging.  The
metric is the one the Cheat Sheet prints as its "Rosetta Stone",

    diag(-alpha_s^2, alpha_s^-2, r^2, r^2 sin^2 theta)

(https://github.com/lilalittle/asymmetric-tensor/blob/1e07bee2e765b237301ef8e69491dc4f3957f010/Continuum%20Mechanics/Cheat%20Sheet%20-%20Condensed.tex#L761 and #L4092-L4099),
in which r is the areal radius.  With that reading it is the Schwarzschild
solution.
"""
from pe_gravity import register
from pe_theory import borrow

base = borrow("asymmetric-tensor", "modules/gravity.py", only=[])

register(base.areal_metric, frame_dragging=base.frame_dragging)
