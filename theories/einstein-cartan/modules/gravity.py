"""Einstein-Cartan theory outside matter is general relativity: the vacuum tests are borrowed, not retyped.

Cartan's field equations relate torsion to the spin tensor of matter algebraically (Poplawski,
arXiv:1007.0587, Eq. 3), so torsion is zero where there is no spin, and "if the spin vanishes, (5)
reduces to the standard Einstein equations" (p.2).  Outside a body, and for waves in empty space, the
equations are Einstein's exactly.  A gyroscope with no net quantum spin does not feel torsion in this
theory (Mao et al., arXiv:gr-qc/0608121, abstract and Sec. I).

So the static field, frame dragging, and the speed and polarization of gravitational waves are general
relativity's calculations, borrowed from theories/status-quo exactly as theories/general-relativity borrows
them.  Not borrowed: anything that involves the interior of dense matter (binary pulsars), where the
spin-spin term of Eq. (5) is present in principle.
"""
from pe_theory import borrow

borrow("status-quo", "modules/gravity.py")
borrow("status-quo", "modules/dynamics.py", only=["gw.speed", "gw.potential_delay"])
borrow("status-quo", "modules/lorentz.py", only=["gw.polarization_content"])
