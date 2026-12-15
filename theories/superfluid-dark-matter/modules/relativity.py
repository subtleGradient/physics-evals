"""Gravity itself is general relativity in this model, and the vacuum is Lorentz invariant: the dark matter
is one more matter field.  The null tests, the field of one body and the waves are borrowed from
theories/status-quo.  The one statement of the model's own is about the solar system, below."""
from pe_theory import borrow

borrow("status-quo", "modules/lorentz.py")
borrow("status-quo", "modules/gravity.py")
dynamics = borrow("status-quo", "modules/dynamics.py")

# orbit.anomalous_acceleration is taken from the standard model unchanged (the push of the cosmological
# constant).  That is a statement of this model and not only a borrowing: the phonon force sqrt(a0 g_N),
# which at the planets would be six to seven orders of magnitude above the ephemeris bounds, is argued by the
# paper to be absent there, because close to a star the phonon gradient exceeds what a superfluid can
# carry and the condensate loses its coherence.  The argument is recalled from memory and its criterion
# is not re-derived here; the observable is marked postulated.
