"""Galaxies in TeVeS: the MOND law for bodies, and the same potential for light.

In the quasi-static weak field the scalar obeys a modified Poisson equation whose solution around a
spherical mass is the MOND law g = nu(g_N / a0) g_N.  The source leaves the function free ("F is
chosen so that mu = dF/dy is unity in the high-acceleration regime and nearly zero in the MOND
regime"); the function and the value of a0 used here are those of theories/mond, whose module is
borrowed whole.  What TeVeS adds to that module is not a formula but a status: in theories/mond
"light follows the same potential as in general relativity" is an assumption, here it follows from
the form of the physical metric (fields.py), so the two lensing observables are derived.
"""
from pe_theory import borrow

borrow("mond", "modules/galaxies.py")
