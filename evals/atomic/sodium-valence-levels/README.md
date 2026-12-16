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

**First run (three rows; every strict verdict is FAIL, as expected at errors of 1e-7).**

| row | what it computes | closeness | 3s (5.139) | 3p (3.037, 3.035) | 3d (1.5221) | 4f (0.85085) | 12s (0.11992) |
|---|---|---|---|---|---|---|---|
| `complete-screening` | hydrogen levels for charge +1 | 30.4 % (283 of 930 bits) | 1.512 | 1.512 | 1.5117 | 0.85034 | 0.0945 |
| `status-quo` | self-consistent field of Na+ with local exchange, valence electron in the frozen ion | 34.1 % | 6.465 | 3.603 | 1.5759 | 0.85145 | 0.1227 |
| `lib-pyscf` | frozen-core Hartree-Fock (unoccupied orbitals of Na+) in a Gaussian basis extended by the adapter | 43.9 % | 4.947 | 2.978 | 1.5139 | 0.85036 | 0.1159 |
| `rydberg-series-formula` | declines: needs a measured member of the series | | | | | | |

Binding energies in eV, measured value in the column head. On the 30 per cent holdout: 37.8, 40.0 and 49.2 per cent, in the same order; no row fits anything, so the split only shows the scatter of the measure.

**What the status quo scores, and why.** 34 per cent, four points above hydrogen levels, FAIL. The consensus calculation (relativistic many-body theory) is not implemented. What the module does is the textbook central field: the ion Na+ made self-consistent with a local electron-gas exchange potential, and the valence electron solved in that frozen field. It binds the penetrating levels too strongly (3s 6.47 eV against 5.14; 3p 3.60 against 3.04) because a local exchange potential falls off as the cube root of the core density, and for the same reason it overshoots the small defects of d and f (4f: 0.85145 against the measured 0.85085, where hydrogen's 0.85034 is closer). It states an uncertainty, the change when Slater's coefficient 1 replaces 2/3; with it chi2/dof is 8.7, still FAIL: that one ambiguity does not cover what a local potential leaves out. The rule and the module were written before the module was first run and nothing was changed after. Disclosure: before this module a Thomas-Fermi potential was tried for the status quo; it gave 10.0 eV for 3s, 5.9 for 3p and 2.05 for 3d and was replaced after those numbers were seen. The status quo's cell here is therefore the second calculation tried, and the expectation in eval.yaml ("within a few per cent at 3s") was written for Hartree-Fock, which the module is not.

**What the off-the-shelf code scores.** Frozen-core Hartree-Fock is right to 4 per cent at 3s, 2 per cent at 3p, 0.5 per cent at 3d, and equals hydrogen at f and g: it has the penetration and not the polarization of the core by the valence electron, which is what binds 4f more than hydrogen. Above n = 9 its diffuse basis runs out (12s 0.116 against 0.120). Its stated uncertainty covers the basis only. The adapter's diffuse functions were chosen in two steps: ratio 2 down to 1e-5 first, then 1.7 down to 1e-6 after the first was seen to fall short above n = 9 against the measured levels; the first is kept as the comparison for the uncertainty. That second choice was made with the data in view.

**A finding.** Three typed quantum defects score 58 per cent; the two calculations that type nothing score 34 and 44. On this eval a short table of fitted numbers beats first-principles mean-field theory, and only its knob charge and the in-sample flag say why. No row here carries such a table.

**Who is favoured by its existing.** Quantum mechanics of many electrons with a self-consistent field. The eval is built to show the quantum defect: the distance between the hydrogen-like answer and the measured one, which falls from a factor of 3.4 at 3s to parts in a thousand at f and g.

**Weaknesses.** One atom, one compilation, the compiler's uncertainties. The limit is a derived number. The labels are the shell model's. The same file feeds sodium-series-terms, which is shown and not counted.
