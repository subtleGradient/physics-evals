"""The static field of one body: the Schwarzschild part of the conformal-gravity solution is general relativity's,
and the linear term gamma* c^2 r / 2 of the Sun is 6e-21 of the Newtonian acceleration at Mercury (9e-18 at
Saturn), far below every solar-system test; the global terms gamma_0 and kappa are centred on the Galaxy and
uniform across the solar system to one part in 1e8 (README.md).  So the calculation is borrowed."""
from pe_theory import borrow

borrow("status-quo", "modules/gravity.py")
