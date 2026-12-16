# atomic/sodium-series-terms

**What is asked.** Sodium has one electron outside closed shells. Its levels fall into series (s, p, d, f), one level per principal quantum number n. For a level (n, l, j) the eval gives the measured energies that remove the electron from the two nearest lower measured members of the same series, and asks for the energy that removes it from the level n. There are 33 cases: 5s to 12s; 5p to 8p, 10p and 11p for each J; 5d to 10d (both J where the doublet is resolved: 5d, 6d, 10d); 6f to 9f.

**Data.** The NIST Atomic Spectra Database level list of Na I in the owner's upload folder 08 (eV, with an uncertainty for every level). The CSV is read directly by `build.py`; nothing is retyped. Only unbracketed values are used, as targets and as given energies: the database marks interpolated, extrapolated and formula-fitted values with square brackets (see [data/nist-spectra-sodium/PROVENANCE.md](../../../data/nist-spectra-sodium/PROVENANCE.md)). The atomic mass of 23Na (AME2020) is given as an input, so that a row can use sodium's own Rydberg constant. Above n = 12 every level in the file is bracketed, and so is 9p; 10p and 11p are therefore asked from 8p and 7p, and from 10p and 8p.

**Target and error model (fixed in the commit that added the eval, before any row was run).** The target is the first ionization limit minus the level, both as printed. Its error is the quadrature sum of four printed uncertainties: the level, the limit, and the two levels given as known. That is between 5e-7 and 4.3e-6 eV. The given energies are part of the question and a formula through them passes their errors on with weights that differ from one; the eval does not model that. The file gives no covariance; the error of the limit is common to all targets and all given energies.

**Scoring.** Gaussian, with the verdict as a band in chi-squared per degree of freedom (pass up to 2), for the reasons above. With errors of a few parts in a million the closeness is the more informative number for every row that is not exact.

**Not counted.** The reviewer (audit-3) computed three recipes from the red commit before any row existed and found that the question hands over most of the answer; the lead ruled the eval shown and not summed. His three lines, which the rows built afterwards reproduce:

| recipe | row | closeness | strict verdict | what decides it |
|---|---|---|---|---|
| a bare charge +1, no quantum defect | `complete-screening` | 33 % | FAIL, chi2/dof 5.8e10 | too low by a factor 1.9 at 5s (0.544 eV against 1.023) and by 5e-4 at 6f |
| Rydberg 1890, constant defect from one neighbour | `rydberg-series-formula` | 77 % | FAIL, chi2/dof 7.0e5 | the defect drifts along a series |
| Ritz 1903, defect linear in energy through both neighbours | `status-quo` | 94 % (566 of 602 bits) | FAIL, chi2/dof 1760 | 24 of 33 cases within 2 sigma; 5s is off by 229 sigma, 5p by 50, 6s by 18, 6p by 4, 5d by 6 |

**What the status quo scores, and why.** No theory computes these energies from first principles to this precision, and the status-quo module does not try: it is Ritz's formula, which quantum mechanics explains (outside the core the potential is Coulomb's, so the quantum defect is a smooth function of the energy) and two measured neighbours feed. Its answer is declared 'postulated'. It fails the strict test on the lowest members, where the next term of the expansion is not small. It states an uncertainty for that term (coefficient taken as large as the slope, in Rydberg units; the rule was written in the module before the first run and was not changed): with it chi2/dof is 0.34, so the rule is cautious by a factor of about 1.7 in the error, and 9 per cent of the bits are given up to vagueness. What this shows is how far an extrapolation recipe with no theory of the atom goes; it is not evidence for the status quo over any rival that would use the same recipe.

**Who is favoured by its existing.** Rows that use the given energies, and among them the quantum-defect formulas. The ionization limit in the file may itself come from fitting such a formula to these levels (the file does not say), in which case the targets lean towards it. A row for which the valence electron sees a bare charge +1 (no quantum defect) is the calibrated failure: it should be wrong by tens of per cent for s and p and by parts in a thousand for f.

**Weaknesses.**
- One atom, one compilation. The uncertainties are the compiler's.
- The energy given as known in one case is the target of another (6s is asked from 5s and 4s; 5s is asked from 4s and 3s). Each request is complete in itself, and a row that answers from the request alone gains nothing; a program that kept the inputs of earlier requests could look answers up. The harness's repeat and order probes are the guard.
- The label n is a shell-model label.
- The question is an extrapolation by one step. It does not ask for a quantum defect from first principles, which is the hard problem; no row here attempts it (a Hartree-Fock or model-potential row would be the honest next rung, expected at 1e-3 to 1e-2 of the binding energy).
