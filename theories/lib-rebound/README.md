# lib-rebound: REBOUND and REBOUNDx as they ship

**What the code is.** [REBOUND](https://rebound.readthedocs.io) (Rein and Liu 2012) is an open-source
N-body integrator; this row uses version 5.2.2 with its adaptive high-order integrator IAS15 (Rein and
Spiegel 2015). [REBOUNDx](https://reboundx.readthedocs.io) 5.1.0 (Tamayo, Rein, Shi and Hernandez 2020)
adds forces to it; the two used here are 'gr' (the first post-Newtonian correction when one mass
dominates) and 'gr_full' (the first post-Newtonian equations of motion for all bodies). Both are installed
from PyPI into .libraries/rebound; the core is compiled C.

**Who uses it.** Planetary dynamicists: long-term stability of the solar system, exoplanet systems,
rings, the effect of general relativity on the secular resonances of Mercury.

**What it is asked.** Four orbit questions, each by setting the system up and integrating it
(modules/orbits.py; no law of motion is written in the adapter):

| eval | what the code does | last run (no probes, 2026-12-15) |
|---|---|---|
| mechanics/hist-kepler-third-law | test bodies started on the circular orbits it assigns to the given periods, followed for one turn of the slowest; mean distances | PASS, chi2/dof 0.17 |
| mechanics/hist-moon-test | a body released from rest at the surface of the sphere, in units fixed by the satellite's orbit, followed for one second | PASS, 0.1 sigma |
| gravity/mercury-perihelion | Mercury as a test body with 'gr', 2000 orbits, slope of the longitude of perihelion | 42.9808 arcsec per century against 42.9812 +- 0.0034: PASS |
| dynamics/double-pulsar-post-keplerian | the two stars in the given mass ratio with 'gr_full', 2000 orbits | periastron advance 16.906 deg/yr against 16.899 +- 0.018: passes that case; abstains on the Einstein delay and the Shapiro range; the cell is PARTIAL |

The central mass is never computed by the adapter: the unit of length is the given semi-major axis, the
unit of mass the total mass, G = 1 as the code ships, and the unit of time is the given period divided by
the period the code reports. For the pulsar the speed of light in those units follows from the eval's own
definitions of its inputs (x = a sin i / c and the mass ratio); for Mercury the constant c is consumed.

**What it cannot do.** No radiation reaction (dynamics/binary-pulsar-orbital-decay: abstains), no clocks
and no light propagation (Shapiro delay, light deflection, redshift), no spin (gyroscope precession), no
cosmology. Without REBOUNDx the perihelion advance is zero to rounding: the pass on Mercury is the pass of
the post-Newtonian force that REBOUNDx implements, which is general relativity's, not a discovery of the
integrator.

**What the row shows.** General relativity to first post-Newtonian order as shipped to the people who
integrate orbits, and Newton's gravitation as a simulation instead of a formula. Its answers agree with
the formulas of theories/status-quo to the accuracy of the evals. It is of kind 'engineering': drawn apart
from the theories, not on the frontier.

**What it costs.** libraries: [rebound]: the installed package (Python wrappers and the compiled shared
objects of both codes) is charged whole to the row's description length; './pe info' prints the number.

**Who is favoured.** Nobody new: the same physics as general-relativity and newton.
