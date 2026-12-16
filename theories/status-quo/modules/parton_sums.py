"""Integrals over the parton content of the proton in the status quo: not computed here.  Additive module.

Perturbative QCD gives the change of these integrals with the resolution scale (the evolution equations)
and the limit of the quark momentum share at infinite scale, 3 n_f / (16 + 3 n_f).  Their values at a
finite scale are properties of the proton as a bound state.  The standard calculation is lattice QCD,
which is not implemented in this repository; the standard phenomenology is a fit of parton distributions
to data, which is what the eval's targets are made of and so cannot be the answer.  The question is
left unanswered rather than answered by restating the fits.
"""
from pe_theory import Abstain, observable


@observable("proton.parton_sums")
def parton_sums(inputs, ctx):
    raise Abstain("out of scope: needs the non-perturbative structure of the proton (lattice QCD), not implemented; "
                  "perturbative QCD gives only the change with scale")
