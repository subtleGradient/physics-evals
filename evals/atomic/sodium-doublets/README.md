# atomic/sodium-doublets

**What is asked.** For each p and d term of the valence electron of sodium whose two levels are resolved in the
NIST table: the energy of the level j = l + 1/2 minus that of j = l - 1/2. Thirteen intervals, from +2.13 meV
(3p, the splitting of the yellow D lines) to -0.4 micro-eV (10d).

**A view, not counted.** These are differences of rows that [sodium-term-values](../sodium-term-values/README.md)
already scores (`counts: false`). The view exists because an interval is a thousandth of a term value or less,
so the term-value eval cannot show whether a theory has the doublets right.

**Why it is here.** The alkali doublets are where spin shows itself in a spectrum, and sodium's are
inconvenient in an instructive way: the p doublets are regular (higher j higher, as in hydrogen) and the d
doublets are inverted (higher j lower). No first-order spin-orbit interaction in a central field can give
the inverted order; the eval was added knowing that.

**Error model, stated before any theory was run.** The table's uncertainties of the two levels in quadrature.
They are probably correlated and the true errors smaller; no covariance is given.

## Results (first run, 2026-12-16 UTC, with probes)

| row | verdict | closeness | chi2/dof | what it is |
|---|---|---|---|---|
| status-quo | FAIL | 61.3 % | 4.0e8 | (l + 1/2) (alpha^2/2) <(Z - Q(r))/r^3> in the Hartree-Fock field; nothing fitted |
| bohr | FAIL | 52.2 % | 5.7e9 | zero for every term; flagged `insensitive` and `implied` |

Intervals in micro-eV:

| term | measured | sigma | status-quo | status-quo / measured |
|---|---|---|---|---|
| 3p | +2132.02 | 0.01 | +1565.84 | +0.73 |
| 4p | +693.10 | 3.54 | +524.12 | +0.76 |
| 5p | +306.30 | 3.54 | +233.98 | +0.76 |
| 6p | +160.00 | 3.54 | +123.75 | +0.77 |
| 7p | +93.00 | 3.54 | +73.13 | +0.79 |
| 8p | +60.80 | 3.54 | +46.73 | +0.77 |
| 10p | +28.88 | 0.35 | +22.41 | +0.78 |
| 11p | +21.32 | 0.35 | +16.44 | +0.77 |
| 3d | -6.20 | 0.35 | +5.19 | -0.84 |
| 4d | -4.34 | 0.35 | +2.31 | -0.53 |
| 5d | -2.48 | 0.35 | +1.21 | -0.49 |
| 6d | -1.61 | 0.35 | +0.71 | -0.44 |
| 10d | -0.38 | 0.35 | +0.16 | -0.41 |

What the table shows.

- **The p doublets** come out at 73 to 79 % of the measured interval, in every term. A common factor of that size
  is what the missing polarization of the core by the valence electron does (a statement from the
  literature, recalled); it is not computed here.
- **The d doublets have the wrong sign.** The calculation gives a regular doublet of about the hydrogen-like
  size; the measured ones are inverted and of similar size. The status quo as a theory accounts for this
  (exchange and core polarization in the spin-orbit interaction); the status quo as implemented in this
  repository does not, and the cell says so.
- **Read the closeness with care.** `bohr` answers zero and still scores 52 %: on a prior 10 meV wide, zero is close
  to any interval of a few micro-eV. The strict columns tell the rows apart by a factor 14 in chi-squared; the
  sign of the d doublets is invisible to both scores, and is stated here instead.

**Weaknesses.** One atom, thirteen numbers, errors treated as independent. A uniform prior over a quantity that
spans four decades makes the closeness coarse. Unresolved doublets (f, g, high d) are left out, not scored as zero.
