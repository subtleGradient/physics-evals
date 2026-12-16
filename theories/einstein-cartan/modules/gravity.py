"""Einstein-Cartan theory outside matter: the Schwarzschild geometry.

Cartan's field equations relate torsion to the spin tensor of matter algebraically (Poplawski,
arXiv:1007.0587, Eq. 3), so torsion is zero where there is no spin, and "if the spin vanishes, (5)
reduces to the standard Einstein equations" (p.2).  Outside a body the metric is therefore
Schwarzschild's, exactly.  Everything below is geodesics of that metric (sdk/python/pe_geodesics.py).

The frame-dragging rate is the Lense-Thirring formula of general relativity, borrowed from
theories/status-quo: the vacuum equations are the same and a gyroscope with no net quantum spin does
not feel torsion in this theory (Mao et al., arXiv:gr-qc/0608121, abstract and Sec. I).
"""
from pe_geodesics import StaticMetric
from pe_gravity import register
from pe_theory import borrow

relativity = borrow("status-quo", "modules/gravity.py", only=[])


def schwarzschild(gm, c):
    rs = 2 * gm / c ** 2
    return StaticMetric(lambda r: 1 - rs / r, lambda r: 1 / (1 - rs / r), lambda r: r * r, "Schwarzschild (torsion-free vacuum)")


register(schwarzschild, frame_dragging=relativity.frame_dragging)
