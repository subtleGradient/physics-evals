"""The Wolfram model on the evals of this repository: its claimed continuum limit.

The model (S. Wolfram, arXiv:2004.08210; J. Gorard, arXiv:2004.14810) represents space as a hypergraph
rewritten by a fixed rule, and space-time as the causal graph of the rewriting events.  The rule of
our universe is not known, and the authors state that running a candidate rule far enough to compare
it with the universe is infeasible (2004.08210, p. 419).  What they claim holds for whole classes of
rules, in the limit of very many elements (Gorard, abstract and Sects. 2.3-3.3):

  C1  causal invariance (the causal graph does not depend on the order of updates) is a discrete form
      of general covariance, and implies a discrete Lorentz covariance;
  C2  with the further assumption that the rule preserves the dimension of the causal graph in the
      limit ("asymptotic dimensionality preservation", p. 36), the constraints on the discrete Ricci
      tensor are a discrete form of Einstein's field equations.

So, by its authors' statement, the model reduces to special and general relativity where the
discreteness is invisible, and the authors' estimate of the elementary length, 1e-93 m
(2004.08210, p. 417), puts every eval of the gravity, dynamics and Lorentz packs in that regime.  Those
packs are therefore answered by general relativity's modules, borrowed from theories/status-quo and
flagged as borrowed.  Nothing is computed from a hypergraph.  C2 is a result about classes of rules
under stated assumptions, not a derivation for a known rule; it is TAKEN AS A POSTULATE here.

Not borrowed: cosmology (the model fixes neither the matter content nor the cosmological constant;
Gorard's Sect. 3.4 offers a formalism, not numbers), particle physics (rule unknown), and quantum
correlations (modules/declined.py).
"""
from pe_theory import borrow

borrow("status-quo", "modules/lorentz.py")
borrow("status-quo", "modules/gravity.py")
borrow("status-quo", "modules/dynamics.py")
