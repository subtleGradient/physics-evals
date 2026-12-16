"""Coincidences of pulsed light behind beam splitters (evals/quantum).  Added by pk-hom; additive to the row.

The row has a continuous wave and an electron that takes energy from it in proportion to the intensity
(modules/light.py).  Read as a photodetector, that is a detector whose probability of firing in a short
interval is proportional to the intensity falling on it: postulate S2 of the row semiclassical-radiation,
with S1 (the wave divides at a beam splitter) being Maxwell's equations.  The calculation is that row's,
borrowed and declared.  No classical author wrote about coincidence counting; the reading is ours.
"""
from pe_theory import borrow

borrow("semiclassical-radiation", "modules/pulsed_coincidences.py")
