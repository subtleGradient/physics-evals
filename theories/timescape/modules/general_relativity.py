"""The one cell borrowed from general-relativity, the row this one extends: lensing by a galaxy, gamma = 1.

Timescape is general relativity with a different averaging of the universe (Wiltshire 2007, abstract, p.1:
'purely in general relativity'), so it declares extends: general-relativity.  Its other isolated-system cells
(the gravity, dynamics and lorentz packs) are general relativity's answers and are left to that row: out of
scope here (derivations/scope.py).  Until turn 5 they were borrowed from status-quo.
"""
from pe_theory import borrow

borrow("general-relativity", "modules/metric_only.py", only=["lensing.mass_ratio"])
