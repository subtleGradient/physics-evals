"""Einstein-Cartan cosmology (Poplawski, arXiv:1007.0587): what is and is not computed in the source.

Computed in the paper: the torsion density parameter today, the minimum scale factor of the bounce,
and how close to one the density parameter is driven just after it.  None of these is measured by an
eval here.  Not computed in the paper: the spectrum of primordial perturbations.
"""
from pe_theory import Abstain, observable


@observable("cosmo.primordial_spectrum")
def primordial_spectrum(inputs, ctx):
    raise Abstain("arXiv:1007.0587 solves the flatness and horizon problems with a torsion-driven bounce and "
                  "computes no perturbation spectrum: no spectral index, no tensor-to-scalar ratio")
