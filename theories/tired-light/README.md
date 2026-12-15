# tired-light — redshift without expansion

**Postulates.** (P1) Space is Euclidean and static. (P2) A photon loses energy in proportion to the distance
it has travelled, dE/E = −(H0/c) dl, so 1 + z = exp(H0 d/c). (P3) The universe looks the same at all times.
Proposed by Zwicky in 1929, the year of Hubble's law, as an alternative to expansion.

**Consequences.** d = (c/H0) ln(1 + z) is both the transverse and the radial distance; the luminosity distance is
d √(1 + z), with one factor of (1 + z) in the flux (energy loss) instead of the two of an expanding universe
(energy loss and time dilation); distant clocks are not seen to run slow; the background radiation has the
same temperature everywhere and always. The only number is H0, declared fitted (`derivations/fit_h0.py`,
the pack's common rule).

**Why it is here.** It is the cheapest theory in which a medium, not expansion, reddens light, and so the
natural first guess of anyone building a continuum model of the vacuum. The suite should show quickly where
that guess fails. The deceleration parameter that its luminosity distance mimics is q0 = +1, worse than
Einstein–de Sitter.

**Known failures.** The supernova Hubble diagram; the ratio of transverse to radial BAO distances; the
temperature of the microwave background at z > 0, which the data find rising as (1 + z). Not in the suite
because the measurements are not on this machine: the time dilation of supernova light curves (observed
stretch ∝ (1 + z)), the Tolman surface-brightness test, and the black-body spectrum of the background, which
energy loss without expansion does not preserve.

**Unanswered on purpose.** The expansion rate H(z) and anything about a sound horizon: the theory has neither.
