"""What the spectral Standard Model shares with the status quo at low energy, borrowed and flagged as borrowed.

Chamseddine, Connes and Marcolli, hep-th/0610241, p.52: "By construction the spectral action delivers the standard
model minimally coupled with Einstein gravity."  The extra gravitational terms (a Weyl-squared term, Eq. 4.68, and
a coupling of the scalar curvature to the Higgs field) are suppressed at the curvatures of the gravity, dynamics
and Lorentz packs, so those packs are answered by general relativity's modules.  The fields are quantized as in
ordinary quantum field theory, so the foundations evals of the quantum pack are answered by quantum mechanics'
module.  Nothing in these cells is a prediction of the scheme; they are drawn as the status quo's.
"""
from pe_theory import borrow

borrow("status-quo", "modules/lorentz.py")
borrow("status-quo", "modules/gravity.py")
borrow("status-quo", "modules/dynamics.py")
borrow("status-quo", "modules/quantum_foundations.py")
