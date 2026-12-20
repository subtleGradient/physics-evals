"""Two neutral conducting plates in classical electrodynamics.  Turn 5 (invalidation evals).

In Maxwell's theory with no statistical mechanics, empty space between two uncharged conductors holds no field:
the field is fixed by the charges and currents, and there are none (the residual potential difference is cancelled
by the experimenters).  With no field there is no stress (the Maxwell stress tensor vanishes), and the plates do not
attract.  Thermal radiation would give a small force, but this row has no theory of heat (see the row's summary).
"""
from pe_theory import Abstain, observable


@observable("casimir.force_coefficient")
def casimir_coefficient(inputs, ctx):
    if inputs.get("geometry") != "parallel plates":
        raise Abstain("only the parallel-plate geometry is implemented")
    return {"force_coefficient_n_m2": 0.0}
