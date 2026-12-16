"""The spin-0 three-parton density from the Feynman rules against the closed forms of the literature.

Run:  python3 theories/scalar-gluon/derivations/check_closed_form.py
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "status-quo", "modules"))
import qcd_tree as tree

rng = np.random.default_rng(7)
x1, x2 = rng.uniform(0.5, 0.95, 200), rng.uniform(0.55, 0.95, 200)
x3 = 2 - x1 - x2
p1, p2, p3 = tree.planar_momenta(x1, x2)
pole = x3 ** 2 / ((1 - x1) * (1 - x2))
vector_current = tree.quark_antiquark_boson(p1, p2, p3, 0, 1.0, 0.0) / 4
axial_current = tree.quark_antiquark_boson(p1, p2, p3, 0, 0.0, 1.0) / 4
spin_one = tree.quark_antiquark_boson(p1, p2, p3, 1, 1.0, 0.0) / 8
print("spin 0, vector current:  max |numeric - x3^2/((1-x1)(1-x2))|            =", np.abs(vector_current - pole).max())
print("spin 0, axial current:   max |numeric - (x3^2/((1-x1)(1-x2)) - 2 - 2 x3)| =", np.abs(axial_current - (pole - 2 - 2 * x3)).max())
print("spin 1, either current:  max |numeric - (x1^2+x2^2)/((1-x1)(1-x2))|      =", np.abs(spin_one - (x1 ** 2 + x2 ** 2) / ((1 - x1) * (1 - x2))).max())
assert np.abs(vector_current - pole).max() < 1e-8 and np.abs(axial_current - (pole - 2 - 2 * x3)).max() < 1e-8
