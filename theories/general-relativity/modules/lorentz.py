"""Lorentz: the status quo's calculation, borrowed unchanged (see observables.d/lorentz.yaml)."""
from pe_theory import borrow

borrow("status-quo", "modules/lorentz.py", only=['freefall.eotvos_parameter', 'gw.polarization_content'])
