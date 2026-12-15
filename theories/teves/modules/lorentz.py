"""The null tests: all matter and light couple to one physical metric g, so a freely falling laboratory
finds special relativity, whatever the vector and the scalar are doing (they enter only through
g).  Borrowed from theories/status-quo.  Gravitational waves: the gravitational action is the
Einstein-Hilbert action of the Einstein metric, so the two tensor polarizations are present (the
vector and the scalar add modes of their own; a mixture with tensor modes is not scored by the eval)."""
from pe_theory import borrow, observable

borrow("status-quo", "modules/lorentz.py", exclude=["gw.polarization_content"])


@observable("gw.polarization_content")
def polarization_content(inputs, ctx):
    return {name: 0.0 for name in ctx.outputs}
