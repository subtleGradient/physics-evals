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
electroweak cutoff was asked for and not built: no paper in the three folders states one with a
formula.  The nearest is a sentence in Woit's critique (arXiv:physics/0102051, p.2): string theory
implies a cosmological constant "at least 55 orders of magnitude larger than experimental bounds".
A row built on that sentence would have to restate the measured bound, which the rules forbid.

The mode sum itself is printed on this machine: Volovik, arXiv:gr-qc/0005091v3, Eq. 24, p.10,
Theta^4/(16 pi^2 hbar^3 c^3) for a cutoff Theta, "120 orders of magnitude higher" than the limit when
Theta is the Planck energy.  That is 1/(16 pi^2) of the Planck density, four times the value this row
uses; the verdict is the same.
