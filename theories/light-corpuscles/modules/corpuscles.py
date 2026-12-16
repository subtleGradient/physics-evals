"""Light as particles that travel along one path (Newton's emission theory, Opticks 1704, in the form a
two-path experiment tests).

  C1  A pulse from a single emitter is one corpuscle.
  C2  At a beam splitter the corpuscle takes one path or the other, at random; nothing travels the other.

From C1 and C2: two detectors on the two paths never fire together (alpha = 0).  When the paths are
recombined the corpuscle arrives by one of them and leaves by either port with equal probability whatever
the path difference, since nothing came by the other path to compare it with: no interference.
"""
from pe_theory import observable


@observable("photon.delayed_choice_interferometer")
def delayed_choice_interferometer(inputs, ctx):
    paths = (0.5, 0.5)                      # C2
    both = 0.0                              # C1: one corpuscle, one click
    alpha = both / (paths[0] * paths[1])
    # Port probabilities with the paths recombined, for any path difference: a corpuscle from either path
    # is passed or reflected by the second beam splitter with probability 1/2.
    port = [0.5 * paths[0] + 0.5 * paths[1] for _ in range(8)]
    visibility = (max(port) - min(port)) / (max(port) + min(port))
    return {"anticorrelation_alpha": alpha, "visibility_closed": visibility, "visibility_open": 0.0}
