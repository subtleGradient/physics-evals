"""STVG where gravity moves: what follows from there being one metric.

The action (Moffat 2005, Sect. 2) has one metric g, to which matter couples; a massive vector field phi_mu that
adds a fifth force on massive bodies; and scalar fields G, omega, mu.  Photons do not feel the vector force
(p.12: "for a massless photon E = 0", Eq. 73; p.17: the vector field "does not couple to photons"), so light
follows the null geodesics of g.  The source says nothing about the speed of gravitational waves.  Our
reading, marked as our inference in the manifest: the tensor perturbations of g have the Einstein-Hilbert
kinetic term and travel on the null cone of the same g that light follows.

Boran, Desai, Kahya and Woodard (arXiv:1710.06168, p.2 and p.4, on this machine) class STVG with the "dark
matter emulators", in which waves follow a metric sourced by visible matter only, and say that GW170817
falsifies it.  That class needs two metrics; the 2005 action has one.  (From memory, not on this machine:
Green, Moffat and Toth 2018 make this reply.)  The two cells below are therefore to be read as: IF our reading
of the action is right the theory passes, and a reviewer who follows Boran et al. would mark them failed.
"""
from pe_theory import Abstain, observable


@observable("gw.speed")
def gw_speed(inputs, ctx):
    return {"c_over_vgw_minus_1": 0.0}


@observable("gw.potential_delay")
def potential_delay(inputs, ctx):
    return {"gw_minus_light_delay_s": 0.0}


@observable("orbit.anomalous_acceleration")
def anomalous_acceleration(inputs, ctx):
    raise Abstain("out of scope: M0 and r0 'are not to be taken as universal constants, but are source dependent' "
                  "(Brownstein & Moffat 2007, p.7); the sources on this machine give no values for the Sun")
