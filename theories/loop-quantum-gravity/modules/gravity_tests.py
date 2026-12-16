"""The tests of modified gravity and extra dimensions that this row answers as general relativity does, because
its own source says general relativity holds there.  Borrowed unchanged from theories/status-quo (added by
pk-even, session 3, under the lead's evenness rule: every row built on borrowed general relativity answers the
same added gravity tests, unless it has an answer of its own or its own physics would change the answer)."""
from pe_theory import borrow

borrow("status-quo", "modules/modified_gravity_tests.py", only=["gravity.graviton_mass", "gravity.inverse_square_deviation_range", "orbit.external_field_quadrupole", "binary.gravity_boost"])
borrow("status-quo", "modules/galaxies.py", only=["lensing.mass_ratio"])
