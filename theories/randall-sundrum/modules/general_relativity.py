"""On our wall and below the TeV scale the theory is four-dimensional general relativity: the massless
mode of the five-dimensional metric with the effective Einstein action (arXiv:hep-ph/9905221, PDF p.5).
The gravity pack is borrowed from theories/status-quo, declared as such."""
from pe_theory import borrow

borrow("status-quo", "modules/gravity.py")
