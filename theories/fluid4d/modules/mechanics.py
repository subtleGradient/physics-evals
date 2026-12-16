"""The mechanics pack: by P1-P3 the medium obeys Einstein's equations, whose weak-field, slow-motion limit
is an inverse-square attraction.  The calculation from there is Newton's, run from the status quo's module."""
from pe_theory import borrow

borrow("status-quo", "modules/history_mechanics.py", exclude=["gas.sound_speed"])
