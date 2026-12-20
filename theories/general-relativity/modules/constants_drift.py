"""Drift of the fine-structure constant with cosmic time.  Additive module (helper pk-gravity2b, session 3).

In the Standard Model the gauge couplings are numbers in the Lagrangian.  They change with the energy
at which they are probed (the running computed elsewhere in this row) and not with the place or the date
of the experiment.  General relativity adds that local non-gravitational physics is the same in every
freely falling frame at every time (local position invariance, part of the Einstein equivalence principle).
So the answer is zero.

This is a postulate of the status quo and not a calculation: no equation of the theory is solved to get
the zero, and nothing in the theory explains why the couplings have no dynamics.  The answer does not
depend on any input; the harness flags it insensitive, which is the honest description.
"""
from pe_theory import observable


@observable("constants.alpha_drift")
def alpha_drift(inputs, ctx):
    return {"alpha_dot_over_alpha_per_yr": 0.0}
