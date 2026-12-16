"""Every answer of this row is the status quo's code, borrowed unchanged."""
from pe_theory import borrow

borrow("status-quo", "modules/gamma_rays.py")
borrow("status-quo", "modules/tabletop.py", only=["scattering.scattered_wavelength", "photoelectric.stopping_potential_difference"])
