# vacuum-zero-point-planck-cutoff

A calibration row with one cell.

**Claim.**  The energy density of empty space is of the order of the fourth power of the reduced
Planck mass, rho = (8 pi G)^-2 in units hbar = c = 1.  Source on this machine: Ahmed, Dodelson,
Greene and Sorkin, arXiv:astro-ph/0209274v1, p.1 ("naively we expect it to contribute an energy
density ... of order m_p^4 = (8 pi G)^-2 ... some one hundred and twenty orders of magnitude larger
than the observed value").  They state it in order to reject it.

**Answer.**  1/(8 pi)^2 = 1.6e-3 of the Planck density c^5/(hbar G^2).  No measured constant, no
parameter, no stated uncertainty.

**Expected verdict.**  FAIL on `cosmology/dark-energy-density`, by about 120 decades.  The eval names
this row under `selected_for`: the failure was known when the eval was written.

**What it is not.**  Not a prediction of the Standard Model or of the status quo, which decline the
eval (Lambda is an input).  Not a row for any other eval.  A version with a supersymmetric or
electroweak cutoff was asked for and not built: no paper in the three folders read for this job
states one with a number.
