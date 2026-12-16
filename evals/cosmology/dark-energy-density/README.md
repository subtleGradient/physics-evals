# cosmology/dark-energy-density

**Question.** How large is the energy density of empty space today, in units of the Planck density
c^5/(hbar G^2)?  The present expansion rate is given; the density is not.

**Why this eval.**  It needs two sectors in one calculation: the quantum theory of the vacuum and the
expansion of the universe.  The board had no cell for the best-known failure in that overlap (the
zero-point estimate, too large by about 120 orders of magnitude), and none for the theories that
claim to predict the size (causal sets: a fluctuation of order H^2).

**Target.**  Omega_Lambda x 3 H0^2 / (8 pi G), divided by c^5/(hbar G^2).  Omega_Lambda = 0.6847 +- 0.0073
and H0 = 67.36 +- 0.54 km/s/Mpc are typed from Planck 2018 VI, Table 2, page 16, column
TT,TE,EE+lowE+lensing (`data/planck-2018-dark-energy/`, with PROVENANCE.md).  G, hbar, c are the
harness constants.  The target is about 1.1e-123.

**Error model (fixed before any theory was run).**  The table gives no correlation between the two
numbers; they are positively correlated, so relative errors are added linearly, 2.7%.  On a scale of
133 decades this choice cannot change a verdict between the rows that exist: they differ from the
target by orders of magnitude, or carry an uncertainty of their own of tens of percent.

**What is theory-laden.**  Everything: see `theory_laden` in eval.yaml.  The number exists only
inside a flat Lambda-CDM fit.  A theory with no vacuum density should decline.

**Who is favoured by this eval existing.**
- Causal set theory, whose order-of-magnitude claim (Sorkin; Ahmed et al. 2002) was known to the
  author of the eval (th-qg) when it was added.  Named under `selected_for`: its cell is a place to
  check the claim, not a pass that could have failed unseen.
- Against: any theory that estimates the vacuum energy from zero-point modes.  The historical row
  `vacuum-zero-point-planck-cutoff` was built to fail here and is also named under `selected_for`.
- The status quo is not favoured or harmed: Lambda is its input and it declines.

**Not counted.**  `counts: false`, the reviewer's call (audit-evals-a), with which the author agrees.
Planck 2018 already supplies two counted evals (theta_*; n_s and r).  And once H0 is handed out, the
scored content is one number between 0 and 1, Omega_Lambda to 1-3%: simple fractions (2/3, ln 2,
1 - 1/pi, 0.7) land within three sigma, so a pass is weak evidence.  The eval is shown as the place
where the zero-point estimate fails by 120 decades and where printed coincidences can be checked.  It
is not a cross-sector pass for anyone.

**Two footings for the error.**  An answer that does not use the input H0 is compared at 2.7%
(the verdict the harness prints).  An answer that is a fixed fraction of the critical density at the
H0 handed out is really tested against Omega_Lambda = 0.6847 +- 0.0073 alone, 1.07%; the table below
gives both.

**Holdout.**  None: one number.

**Probes.**  None.  A zero-point estimate does not depend on the expansion rate, so no input is one
that every reasonable theory must respond to.  `./pe scan` looks for the number in a theory's files.

**Known weaknesses.**  One case.  The closeness scale is set by a prior of 133 decades, a convention:
an answer right to a factor of three scores above 99%.  The verdict, not the closeness, is what
separates an order-of-magnitude prediction from an exact one.

**Selftest.**  `./pe selftest -e cosmology/dark-energy-density` is green (noise FAIL at 3%, oracle
perfect, mutation detected).

**Results (run of 2026-12-15 PST; strict = the prediction taken as exact).**

| row | answer as a fraction of the critical density | strict, 2.7% footing | strict, 1.07% footing | with the row's own stated spread |
|---|---|---|---|---|
| causal-sets | 0.225 (median of a zero-mean Gaussian of s.d. 1/3) | FAIL, 41.7 sigma | FAIL, 104 sigma | PASS, 1.1 sigma (spread 0.42 dex; vagueness 44%) |
| superfluid-vacuum | 0.5 ("of order the matter density" read as equality, flat universe; implied) | FAIL, 11.8 sigma | FAIL, 29 sigma | PASS, 0.3 sigma (spread 0.5 dex, our reading of "of order"; vagueness 46%) |
| vacuum-zero-point-planck-cutoff | 9.6e119 (1.4e120 times the measured density) | FAIL, 10363 sigma (120 decades) | not applicable: does not use H0 | states no spread |
| status-quo | declines: Lambda is an input | | | |

The 1.07% column is computed by hand from the log-residual (0.483 dex for causal-sets, 0.137 dex for
superfluid-vacuum, over 0.00465 dex); the harness prints the 2.7% column.  Rows owned by others that
answer this eval (the asymmetric-tensor family) report their numbers in their own READMEs.
