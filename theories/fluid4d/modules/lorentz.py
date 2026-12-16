"""Null tests: by P2 and P4 the medium is Lorentz invariant, so the calculation is relativity's."""
from pe_theory import borrow

borrow("status-quo", "modules/lorentz.py")
# The same kinematics with something moving: light in flowing water (addition of velocities) and a ring that turns.
# The index of the water is an input; no charge enters.  LEDGER.md, late entries, second batch.
borrow("status-quo", "modules/classic_em.py", only=["light.drag_coefficient", "light.sagnac_beat_frequency"])
