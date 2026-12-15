# galaxies/sparc-btfr

**Question.** Given the mass of stars and gas in a disk galaxy, how fast does
its outer, flat part rotate?

**Why it is in the suite.** The baryonic Tully-Fisher relation is the sharpest
single statement of the mass discrepancy: one number per galaxy against one
number per galaxy, over four decades in mass. Visible-matter gravity predicts
speeds that depend on where the matter is and that fall with radius; a law with
V⁴ ∝ M predicts a line of slope 4 with no dependence on size; a halo model has to
produce the line from abundance matching.

**Data.** Lelli, McGaugh, Schombert, Desmond & Katz (2019), the 123 SPARC
galaxies of the science sample that have a flat velocity. Baryonic masses are
theirs (3.6 µm mass-to-light 0.5, bulges 0.7, gas = 1.33 HI); the stellar part
given to the theory is the baryonic mass minus the gas. The outermost radius of
each rotation curve and the Newtonian speed of the visible matter there come
from the SPARC mass models, so that a theory without flat curves, or one whose
force depends on the local Newtonian field, can answer. 89 galaxies are in the
dev split, 34 are held out.

**Scoring.** One number per galaxy, residual in log10 V. The error combines the
published velocity error (which includes the inclination) with the published
mass error moved to the velocity axis by the slope of the observed relation
(0.27): σ²(log V) = (eV / V ln 10)² + (0.27 · e_logM)². No intrinsic scatter is
added. Verdict band on the pooled χ²/dof: PASS ≤ 2, TENSION ≤ 4, FAIL beyond.
The eval does not count towards a theory's totals (`counts: false`): the flat
velocities are a compression of the rotation curves that
`galaxies/sparc-rotation-curves` already scores.

**Checks made on the data.** 153 rows of 19 fields; the tabulated mass errors
are reproduced to 0.01 dex by (2 dD/D, 0.1 dex on the stars, 10% on the gas)
added in quadrature, so we know what they contain; the tabulated baryonic
masses agree with masses recomputed from the SPARC sample table to 0.01 dex for
127 galaxies and differ by up to 0.12 dex for 26 galaxies with bulges (a
different bulge decomposition).

**Known weaknesses.**

- 30 galaxies without a flat part are absent, which removes rising rotation
  curves. A theory that wrongly predicts flat curves for dwarfs is not caught here.
- Moving the mass error to the velocity axis with one slope is right for any
  theory close to the data and generous or harsh otherwise (Newton responds with
  ½, a V⁴ law with ¼).
- The mass errors are dominated by distance errors of Hubble-flow galaxies
  (0.26 dex); they are large enough to hide a zero-point offset of 0.15 dex in
  the χ² of individual galaxies. The preregistered zero-point test in
  [../prereg/](../prereg/README.md), which averages over galaxies, is sharper:
  the same formula that passes here with χ²/dof = 1.93 fails there.
- `v_baryon_outer_kms` and the masses come from two analyses and are not
  exactly consistent for galaxies with bulges.

Scores: [../README.md](../README.md).
