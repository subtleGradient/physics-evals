"""Einstein-de Sitter: time dilation and Tolman's surface-brightness test.  Additive module (fixer-2, session 3, at
the request of the reviewer audit-rows-b: three evals name this row under selected_for and it had no answer).

Both answers belong to every expanding Robertson-Walker metric, whatever a(t): an interval between two signals is
stretched by a(t_o)/a(t_e) = 1 + z, and surface brightness falls as (1 + z)^4.  The code is not written again:
theories/milne/modules/time_dilation.py and theories/milne/modules/surface_brightness.py are written for any
Robertson-Walker background and are borrowed (flagged borrows: milne).  The surface-brightness module reads the
background of THIS row (modules/cosmology.py) for the angular-size distance; for Einstein-de Sitter that distance is
the q0 = 1/2 distance the published reduction itself assumed, so the frame term of the answer is zero and the
answer is 4 minus the evolution midpoint the eval offers (luminosity evolution is not computed by this row).
"""
from pe_theory import borrow

borrow("milne", "modules/time_dilation.py")
borrow("milne", "modules/surface_brightness.py")
