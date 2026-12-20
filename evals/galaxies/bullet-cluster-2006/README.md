# galaxies/bullet-cluster-2006

**What is asked.** In the Bullet Cluster (1E0657-56, z = 0.296) two clusters have passed through each other at
about 4700 km/s. For each cluster: given where its X-ray gas peak lies relative to its brightest galaxy and how
much gas and starlight lies near each, where is the peak of the gravitational-lensing mass map?

**Data.** Bradač et al. 2006 (ApJ 652, 937; arXiv:astro-ph/0608408), Table 2: the lensing-mass peaks are
(0.26 ± 0.08, −0.01 ± 0.09) arcmin from the main cluster's southern cD and (−0.05 ± 0.10, 0.00 ± 0.07) from the
subcluster's brightest galaxy, while the gas peaks are at (1.06, 0.84) and (−0.73, 0.10): 10σ and 6σ from the mass
peaks. Gas masses from their Table 3, stellar masses from Clowe et al. 2006 (ApJ 648, L109; arXiv:astro-ph/0608407),
Table 2, whose convergence shares (0.88 ± 0.13 and 0.91 ± 0.25 of the lensing on the galaxies) are kept in each case's
meta, not scored: on their own they are a 3.8σ effect, too weak for a uniform prior (the noise fixture did not fail).
Typed in [data/bullet-cluster-2006](../../../data/bullet-cluster-2006/PROVENANCE.md).

**Why it is here (invalidation).** The visible mass of a cluster is mostly hot gas. Any law of gravity in which the
pull, and so the bending of light, is sourced by the visible matter puts the lensing peak at or near the gas. It is
at the galaxies. Clowe et al.: "Any non-standard gravitational force that scales with baryonic mass will fail to
reproduce these observations." A theory without dark matter that claims the galaxies pack must give its peak here,
and the escape routes (hot dark matter such as 2 eV neutrinos in MOND; detached "wakes" of a medium; a non-local
lensing kernel) each have to be a calculation in the row, not a sentence.

| row | main (arcmin) | sub (arcmin) | verdict (2026-12-20, no probes) |
|---|---|---|---|
| lambda-cdm (halo cusp at the galaxies) | (0, 0) | (0, 0) | PASS, 2.2σ jointly (the main cluster's 0.26′ east-west offset is 3.3σ on its own) |
| mond (apparent masses, centroid) | (0.60, 0.47) | (−0.43, 0.06) | FAIL, 7.1σ |
| newton (visible matter, centroid) | (0.62, 0.49) | (−0.47, 0.06) | FAIL, 7.6σ |

The centroid is the answer most favourable to the no-dark-matter rows: for two concentrations of comparable mass
the peak sits at the heavier, the gas. Every other row claiming the galaxies pack has no answer yet: an owned gap.

**Weaknesses.**
- Two clusters of one system; one reconstruction. The errors are bootstrap errors of the weak-lensing catalogue.
- The masses come from regions of different sizes and, for the stars, from another paper whose main-cluster
  aperture may be centred on the other central galaxy; they enter only the rows without dark matter, and only
  through ratios in which the gas dominates.
- The sign convention of the offsets is inferred (it does not enter the score).
- Λ-CDM's answer is a constant; the main cluster's measured offset toward the gas (0.26 ± 0.08′) is its largest
  residual.
