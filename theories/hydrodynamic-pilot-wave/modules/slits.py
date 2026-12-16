"""A walker and slits: what the theory can and cannot say.

The questions of evals/quantum on interference ask for numbers that follow from a wavelength h/(m v) and from
adding amplitudes.  The hydrodynamic system supplies neither as a law: its guiding wavelength is the Faraday
wavelength of the bath, set by the drive and not by the particle's mass and speed, and the statistics behind
slits depend on parameters that have no counterpart in the question (memory, drive amplitude, slit depth).
The experiments in the owner's upload are summarised in the README.  The functions decline, each with the
reason, so that the cells read as out of scope and not as a silent gap.
"""
from pe_theory import Abstain, observable


@observable("matterwave.two_slit_fringes")
def two_slit_fringes(inputs, ctx):
    raise Abstain("no fringe law to compute from: walkers behind two slits follow reproducible paths fixed by the impact parameter "
                  "(Ellegaard & Levinsen 2020), the claimed interference statistics were not reproduced (Andersen et al. 2014), and the "
                  "one simulation that shows fringes needs a memory parameter and tops out at a visibility of 0.87 (Richardson et al. 2014)")


@observable("matterwave.grating_first_order_angle")
def grating_first_order_angle(inputs, ctx):
    raise Abstain("the guiding wavelength of a walker is the Faraday wavelength of the bath, fixed by the drive; nothing in the "
                  "hydrodynamic system makes it h/(m v), so an angle for a molecule of given mass and speed cannot be computed")
