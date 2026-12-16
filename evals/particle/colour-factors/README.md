# particle/colour-factors

**What is asked.** The three group constants of a gauge theory of coloured quarks: C_F (a quark
radiates a gluon), C_A (a gluon radiates a gluon) and T_F (a gluon splits into a quark pair),
as ratios. In QCD they are 4/3, 3 and 1/2. If gluons carried no colour, C_A would be zero.

**Data.** Four fits to four-jet events of Z decays, read from the HEPData JSON records
([provenance](../../../data/hepdata-qcd-jets/PROVENANCE.md)):

| case | C_A/C_F | T_F/C_F | source |
|---|---|---|---|
| `delphi-1991` | 2.55 ± 0.55 ± 0.40 ± 0.20 | 0.1 ± 2.4 | ins301659, Table 1 |
| `aleph-1992` | 2.24 ± 0.32 ± 0.24 | 0.58 ± 0.17 ± 0.23 | ins333127, Table 1 |
| `aleph-1997` | 2.20 ± 0.09 ± 0.13 | 0.29 ± 0.05 ± 0.06 | ins440051, Table 1 (fit A) |
| `opal-2001` | C_A = 3.02 ± 0.25 ± 0.49 | C_F = 1.34 ± 0.25 ± 0.22 (T_F = 1/2 fixed) | ins552446, Table 1 |

The four use different events (1990, 1989–90, 1992–95 and 1991–95 data of three detectors), so
none is a second reduction of another.

**Error model (fixed before any theory was run).** Statistical and systematic errors in
quadrature; the two numbers of a fit taken as independent, because the records give no
correlation. The OPAL record prints ±0.25 for the statistical error of C_F where the abstract
in the same record says ±0.13; the table is used as it stands.

**One case per question (review of session 3, audit-3 batch 4).** DELPHI 1991, ALEPH 1992 and ALEPH 1997
fitted the same two ratios, and until the review they were three cases told apart by a label input
(`analysis`) that carried no physics: three cases for one question in a counted eval. They are now one case,
`four-jet-ratios-delphi-aleph`, whose targets are the weighted means (weights 1/σ², error of the mean
multiplied by √(χ²/dof) when that exceeds 1): C_A/C_F = 2.220 ± 0.144 (χ² 0.24 for 2) and
T_F/C_F = 0.310 ± 0.075 (χ² 0.96 for 2). The three fits stay listed in the table above and in the case's
`meta`. OPAL fitted a different pair of numbers and is the second case. The eval has four numbers, not eight.
The verdicts did not change (second table below); the results and the table of other groups that follow were
computed with the eight numbers and are kept as the record of the first run.

**Results after the combination (2026-12-15, 20:20 PST).**

| theory | verdict | closeness | χ² (4 numbers) |
|---|---|---|---|
| status-quo | PASS (0.1σ) | 100% | 0.8 |
| abelian-qcd | FAIL (39σ) | −21% | 1556 |

**Results (2026-12-15, first run, eight numbers).**

| theory | verdict | closeness | χ² (8 numbers) |
|---|---|---|---|
| status-quo (SU(3), quarks in the fundamental representation) | PASS (0.0σ) | 99.3% | 2.0 |
| abelian-qcd (one U(1) gluon, three colours) | FAIL (39σ) | −22% | 1558 |
| scalar-gluon | out of scope | | |

The abelian theory gives C_A/C_F = 0 and T_F/C_F = 3. It is excluded by every case that has
any precision: 5.6σ and 8.5σ in ALEPH 1992, 14σ and 35σ in ALEPH 1997, 5.5σ in OPAL's C_A.

**Where other groups land** (computed with the status quo's routine from their generators; not
rows of the scoreboard):

| group, quarks in | C_A/C_F | T_F/C_F | χ² (8) |
|---|---|---|---|
| SU(2), doublet | 2.667 | 0.667 | 39.9 |
| SU(3), triplet | 2.250 | 0.375 | 2.0 |
| SU(4), quartet | 2.133 | 0.267 | 7.6 |
| SU(5) | 2.083 | 0.208 | 27.0 |
| SO(3), vector | 1 | 1 | 184 |
| U(1)³ (one U(1) per colour) | 0 | 1 | 359 |
| U(1), three colours (`abelian-qcd`) | 0 | 3 | 1558 |

**What is honest to claim.** Gluons carry colour: a theory without a gluon self-coupling is
excluded beyond doubt, and so is SO(3). The data do **not** single out three colours by
themselves: SU(4) fits the ratios (χ² = 7.6 for 8 numbers, p ≈ 0.5), and it is only OPAL's absolute
C_A and C_F, each at under 2σ, that lean against it. The number of colours comes from elsewhere
(the rate of e⁺e⁻ → hadrons; it is an input here). The status quo's χ² of 2.0 for 8 numbers is
low because the errors are dominated by systematic estimates and because fits made with QCD's
own matrix elements can only land near QCD if QCD is right; it is agreement, not a prediction
that could easily have failed in 2026.

**Who is favoured by this eval existing.** QCD. The quantity is defined inside the family of
gauge theories with spin-1 gluons, so a theory outside that family has nothing to answer and
shows as out of scope (the scalar-gluon row). The author knew both answers beforehand
(`selected_for`).

**Known weaknesses.**

- The three fits of the ratios are combined as independent. ALEPH 1992 and ALEPH 1997 share a detector and
  methods of simulation, so part of their systematic error is common; the mean is dominated by ALEPH 1997
  (its weight is 83 % for C_A/C_F and 93 % for T_F/C_F), so the combination is close to that one fit.

- Parameters of a fit, not measured distributions (first entry of `theory_laden`). The
  distributions of the four-jet angles are not in the upload folder with errors: the Rivet
  reference file for OPAL 2001 carries the values without uncertainties.
- The correlation between the two numbers of a fit is ignored.
- One integer input; the probes are three off-grid questions (2, 4, 5 colours).
- Eight numbers. DELPHI's T_F/C_F (0.1 ± 2.4) constrains nothing.

**Selftest (2026-12-15).** noise: FAIL, closeness 6%, χ²/dof 303. oracle: PASS at 100% and
flagged `lookup-like`. Mutation detected (χ²/dof 25). Provenance verified (4 files).
