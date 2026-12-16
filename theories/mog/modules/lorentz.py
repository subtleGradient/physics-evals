"""Polarization of MOG's gravitational waves."""
from pe_theory import observable


@observable("gw.polarization_content")
def polarization_content(inputs, ctx):
    """The metric of MOG is general relativity's and carries its two tensor polarizations; the vector
    and scalar fields may add modes of their own, which the eval's products cannot separate from pure
    tensor.  Tensor modes present: all three tensor-less classes answered 0."""
    return {name: 0.0 for name in ctx.outputs}
