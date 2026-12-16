"""What is general relativity's, run from the status quo's modules and not retyped.

By P1-P3 (Lovelock) the medium obeys Einstein's equations; by P2 and P4 it has no rest frame and one light
cone.  The calculations from there are relativity's: the field of one body (gravity.py), the null tests
(lorentz.py), and the Newtonian limit asked by the mechanics pack (history_mechanics.py, whose speed of
sound in air is bulk matter and is declined in out_of_scope.py).  None of these cells is this model's own.
"""
from pe_theory import borrow

borrow("status-quo", "modules/gravity.py")
borrow("status-quo", "modules/lorentz.py")
borrow("status-quo", "modules/history_mechanics.py", exclude=["gas.sound_speed"])
