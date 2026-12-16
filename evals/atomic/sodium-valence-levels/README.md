# atomic/sodium-valence-levels

**What is asked.** Sodium has one electron outside closed shells. For each of 46 levels (n, l, j) of that electron the eval asks how much energy removes it. The only inputs are the nuclear charge, the number of core electrons, the mass of the atom and the three labels. No measured neighbour is given; that is the difference from [sodium-series-terms](../sodium-series-terms/README.md), which hands over two members of each series and is not counted for that reason.

**Data.** The NIST Atomic Spectra Database level list of Na I in the owner's upload folder 08, read directly by `build.py`. Only unbracketed values are used (3s to 12s; 3p to 8p, 10p, 11p; 3d to 10d; 4f to 9f; 5g): the database marks interpolated, extrapolated and formula-fitted values with square brackets ([data/nist-spectra-sodium/PROVENANCE.md](../../../data/nist-spectra-sodium/PROVENANCE.md)). An unresolved doublet is one case.

**Target and error model (fixed in the commit that added the eval, before any row was run).** Target: first ionization limit minus level, as printed. Error: the quadrature sum of the printed uncertainties of the level and of the limit, 2.5e-7 to 9e-6 eV. No covariance is given.

**Scoring.** Gaussian, verdict as a band in chi-squared per degree of freedom. The errors are a thousand times smaller than the accuracy of the best many-electron calculations in the literature, so the strict verdict will be FAIL for every row that computes, and the closeness is the number to read. A 30 per cent holdout is kept for rows that fit anything.

**Who can answer at all.**
- A row for which the core screens completely (hydrogen levels with charge +1) answers, and is the calibrated failure: no quantum defect.
- The series recipes (Rydberg, Ritz) need a measured member of the series and must decline, or carry fitted quantum defects and be scored on the holdout as in-sample knowledge of sodium.
- A self-consistent-field code can answer: the orbital energies of an electron added to the Hartree-Fock ion Na+. The row `lib-pyscf` is asked to do this.
- The status quo's consensus calculation (relativistic many-body theory) is not implemented here; what its module does is stated in its own docstring.

**Baselines, computed by the reviewer (audit-3) from the red commit before any row was run.**

| trivial answer | closeness | note |
|---|---|---|
| the centre of the prior | 8 % | |
| hydrogen with sodium's labels, Rydberg/n² | 30 % (283 of 930 bits) | free to any row that has the levels of hydrogen; it is what the high-l levels are. A row's gain on this eval is what it scores above 30 %. |
| Rydberg formula with three remembered quantum defects (1.35, 0.86, 0.01 for s, p, d) | 58 % | three numbers fitted to this eval: in-sample, charged as knobs, and to be declared `fitted` with `fitted_on` this eval; `./pe scan` should see them |

**What the status quo scores, and why.** To be filled in after the first run; the expectation written before it is in `status_quo_note` of eval.yaml.

**Who is favoured by its existing.** Quantum mechanics of many electrons with a self-consistent field. The eval is built to show the quantum defect: the distance between the hydrogen-like answer and the measured one, which falls from a factor of 3.4 at 3s to parts in a thousand at f and g.

**Weaknesses.** One atom, one compilation, the compiler's uncertainties. The limit is a derived number. The labels are the shell model's. The same file feeds sodium-series-terms, which is shown and not counted.
