"""What the causal-set programme shares with the status quo, borrowed and flagged as borrowed.

Local Lorentz invariance.  A Poisson sprinkling of a Lorentzian manifold picks no frame, in every realisation
(Bombelli, Henson and Sorkin, reviewed in Surya, arXiv:1903.11544, Sec. 3.2, p.21-23): "an important prediction
of CST is local Lorentz invariance" (p.23).  The Lorentz pack is therefore answered by special relativity's
module.

Quantum mechanics of matter.  The programme quantizes by a sum over histories (the quantum measure, p.5) and
does not dispute the quantum mechanics of matter; its own quantum dynamics of the causal set is unfinished
(p.5: "a quantum version of microscopic causality is still missing").  The foundations evals of the quantum pack
are answered by quantum mechanics' module.

Nothing in these cells is a prediction that distinguishes causal sets; they are drawn as the status quo's.
General relativity's modules are NOT borrowed: see the README.
"""
from pe_theory import borrow

borrow("status-quo", "modules/lorentz.py", exclude=["freefall.eotvos_parameter", "gw.polarization_content"])   # those two are statements about gravity
borrow("status-quo", "modules/quantum_foundations.py")
