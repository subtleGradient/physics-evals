"""Free fall: one metric for all matter, as in general relativity; borrowed."""
from pe_theory import borrow

borrow("status-quo", "modules/lorentz.py", only=["freefall.eotvos_parameter"])
