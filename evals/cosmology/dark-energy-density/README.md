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

**Overlap with other evals.**  Planck 2018 also supplies `cosmology/planck2018-acoustic-scale`
(theta_*) and `cosmology/planck2018-primordial` (n_s, r).  This eval uses a third derived number of
the same likelihood.  It asks a different question at a precision of orders of magnitude, and no
theory's verdict here is correlated with its verdict there, so it is counted; the reviewer may
disagree, in which case `counts: false` is the fix.

**Holdout.**  None: one number.

**Probes.**  None.  A zero-point estimate does not depend on the expansion rate, so no input is one
that every reasonable theory must respond to.  `./pe scan` looks for the number in a theory's files.

**Known weaknesses.**  One case.  The closeness scale is set by a prior of 133 decades, a convention:
an answer right to a factor of three scores above 99%.  The verdict, not the closeness, is what
separates an order-of-magnitude prediction from an exact one.

**Selftest.**  `./pe selftest -e cosmology/dark-energy-density` is green (noise FAIL at 3%, oracle
perfect, mutation detected).

**Results.**  Added after the red commit; see the rows' READMEs (`theories/causal-sets`,
`theories/vacuum-zero-point-planck-cutoff`).
