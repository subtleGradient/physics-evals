# mog-stvg

Moffat's scalar-tensor-vector gravity (STVG, "MOG").  Sources, both in
`~/Uploads/02c_arxiv-modified-gravity-dark-sector/mog-stvg/`: Moffat 2005 (arXiv:gr-qc/0506021), which states the
theory and the law implemented here, and Brownstein & Moffat 2007 (arXiv:astro-ph/0702146) on the Bullet Cluster.

## What the theory says

1. Gravity is a metric, as in general relativity, plus a massive vector field phi_mu coupled to matter and three
   scalar fields (G, the vector coupling omega, the vector mass mu) that vary in space and time (2005, Sect. 2).
2. In the weak field a test body feels Newton's force with a larger constant, G_inf = G_N (1 + sqrt(M0/M)), and a
   repulsive Yukawa force of range r0 = 1/mu (Eqs. 50-54, p.9):
   a(r) = -(G_N M / r^2) { 1 + sqrt(M0/M) [1 - exp(-r/r0)(1 + r/r0)] }.
   Near the mass the two cancel and gravity is Newton's; far away G is larger.  The strength of the Yukawa term
   "is based on phenomenology and is not at present derivable from the STVG action formalism" (p.9).
3. M0 = 9.60e11 Msun and r0 = 13.92 kpc "fixed universally for all LSB and HSB galaxies" (Eq. 59, p.10); other
   values for dwarf galaxies (Eq. 60) and for clusters (p.13).  In 2007 the authors write that M0 and r0 "are
   not to be taken as universal constants, but are source dependent and scale according to the system" (p.7).
4. Light is bent by the same acceleration field under general relativity's rule (Eq. 75, p.12).
5. In the solar system and for the binary pulsar the source asserts agreement with general relativity, given
   bounds on the vector coupling (pp.11-12).

## What is implemented, and whose each answer is

| observable | status | source |
|---|---|---|
| galaxy.rotation_curve, galaxy.tully_fisher | derived from the printed law | Eqs. (54), (55), (59) |
| lensing.galaxy_acceleration, lensing.mass_ratio | derived | Eq. (75) applied to Eq. (54) |
| galaxy.radial_acceleration | out of scope | the law is not a function of the Newtonian acceleration alone |
| gw.speed, gw.potential_delay | **our inference** (`stated: false`) | one metric for light and for waves; see below |
| orbit.perihelion_advance, light.deflection, binary.orbital_decay, freefall.eotvos_parameter | out of scope | the source asserts agreement with general relativity, pp.11-12, but computes no number (until turn 5 these were borrowed from status-quo) |
| orbit.anomalous_acceleration | out of scope | no M0, r0 for the Sun in the sources here |
| everything else | not answered | the sources on this machine do not state it |

No parameter of the theory is fitted in this repository (where an eval offers calibration data, one stellar
mass-to-light scale per galaxy is fitted at run time and reported, as for `mond`).  M0 and r0 are the authors' fit to their own galaxy sample, which shares
galaxies with SPARC; the SPARC cells are therefore not clean out-of-sample tests of those two numbers.

## Results of the last run (no probes)

| eval | verdict | chi2/dof |
|---|---|---|
| galaxies/sparc-rotation-curves | FAIL | 9.3 |
| galaxies/sparc-outer-from-inner | FAIL | 16.9 |
| galaxies/sparc-btfr | TENSION | 3.5 |
| galaxies/lensing-btfr (134 kpc) | FAIL | 68 |
| galaxies/lensing-circular-velocity (247 kpc) | FAIL | 160 |
| galaxies/kids-lensing-rar | FAIL | 13.4 |
| galaxies/slacs-light-vs-matter | PASS | 0.4 |
| dynamics/gw170817-speed, gw170817-shapiro-delay | PASS (implied: our reading) | 1.3 |
| gravity/mercury-perihelion, gravity/solar-light-deflection, dynamics/binary-pulsar-orbital-decay, lorentz/free-fall-universality | out of scope since turn 5 (PASS when borrowed from status-quo) | |

## What fails, and what is honest to say

- **Weak lensing at 50 kpc to 1 Mpc is the decisive failure, and it is the theory's own prediction.**  Beyond a
  few r0 the law is Newton's with a larger G, so the circular speed falls as 1/sqrt(r): "MOG predicts an eventual
  return to the familiar 1/r^2 gravitational force law" (2007, p.2).  The lensing data show speeds that stay
  flat to hundreds of kpc.  With a larger r0 for these lenses the failure would move outward, not vanish, and
  the sources give no rule that assigns one.
- **Rotation curves.**  chi2/n 9.65 on the dev split of galaxies/sparc-rotation-curves with the printed numbers, against
  4.69 for `mond` with its one fitted number (theories/mond/derivations/fit_a0.out).  The comparison is not quite like for like: the authors fitted a mass-to-light
  ratio per galaxy; galaxies/sparc-rotation-curves fixes it at the SPARC values, for every theory.  Where the
  eval offers calibration data (sparc-outer-from-inner) one scale per galaxy is fitted here too, and the row
  still fails.  Refitting M0 and r0 on the dev split (derivations/fit_m0_r0.py) gives 8.14e11 Msun and 17.6 kpc
  and chi2/n 8.9; the dwarf values of Eq. (60) used for every galaxy give 11.7.  The source does not say which
  galaxies count as dwarfs, so Eq. (59) is used for all.  The reviewer (audit-rows-b, digest of 2026-12-15;
  his numbers, not re-run by us) took for each galaxy whichever printed pair, Eq. (59) or Eq. (60), fits it
  better, which is an upper bound on what any rule for choosing dwarfs could gain: the median chi2/n is then
  4.13 on galaxies/sparc-rotation-curves against the board's 4.81, and 3.20 on galaxies/sparc-outer-from-inner
  against 4.26.  No cell was changed: the verdicts do not hinge on the missing dwarf rule.
- **GW170817.**  The source does not mention the speed of gravitational waves.  Boran et al. 2017 (on this
  machine) list STVG among the "dark matter emulators" that the event falsifies.  That argument needs
  gravitational waves to follow a different metric from light; the 2005 action has a single metric, photons do
  not feel the vector force, and so we read both as travelling on the same null cone.  The two cells are flagged
  `implied` and should not be counted as a prediction the theory made in advance.
- **The solar-system cells are out of scope.**  The theory was built not to disturb the solar system, and the
  source gives bounds on a free coupling, not a computed deviation; borrowing general relativity's numbers
  for them (as this row did until turn 5) showed nothing of the theory's own.  The two Newtonian cells of the
  mechanics pack, borrowed from `newton` until then, are out of scope for the same reason.
- **Not implemented:** clusters (the Bullet Cluster analysis needs maps that are figures in the paper), the
  cosmology of Sect. 8 (a Friedmann equation with free functions of time and no printed distance law), the
  running of M0 and r0 with scale (Fig. 2 of the 2007 paper is a figure; no relation is printed).

## Sectors

gravity.  The theory says nothing about quantum theory, atoms, nuclei or particles.
