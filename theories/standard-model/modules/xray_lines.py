"""Inner-shell X-ray lines (evals/radiation/k-alpha-x-ray-lines).  Owner: pk-radiation.

No calculation.  The status quo's answer is a relativistic self-consistent-field calculation for
all the electrons of the atom with one missing from the K or the L shell, with the Breit
interaction and QED corrections (Deslattes et al. 2003 print it next to the measurements).  That
code is not in this repository, and a one-electron formula with a screening constant is not the
status quo's calculation."""
from pe_theory import Abstain, observable


@observable("xray.k_alpha")
def k_alpha(inputs, ctx):
    raise Abstain("out of scope: needs a relativistic self-consistent-field calculation of the whole atom with QED "
                  "corrections; it exists in print (Deslattes et al. 2003) and is not implemented here")
