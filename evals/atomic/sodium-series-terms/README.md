# atomic/sodium-series-terms

**What is asked.** Sodium has one electron outside closed shells. Its levels fall into series (s, p, d, f), one level per principal quantum number n. For a level (n, l, j) the eval gives the measured energies that remove the electron from the two nearest lower measured members of the same series, and asks for the energy that removes it from the level n. There are 33 cases: 5s to 12s; 5p to 8p, 10p and 11p for each J; 5d to 10d (both J where the doublet is resolved: 5d, 6d, 10d); 6f to 9f.

**Data.** The NIST Atomic Spectra Database level list of Na I in the owner's upload folder 08 (eV, with an uncertainty for every level). The CSV is read directly by `build.py`; nothing is retyped. Only unbracketed values are used, as targets and as given energies: the database marks interpolated, extrapolated and formula-fitted values with square brackets (see [data/nist-spectra-sodium/PROVENANCE.md](../../../data/nist-spectra-sodium/PROVENANCE.md)). The atomic mass of 23Na (AME2020) is given as an input, so that a row can use sodium's own Rydberg constant. Above n = 12 every level in the file is bracketed, and so is 9p; 10p and 11p are therefore asked from 8p and 7p, and from 10p and 8p.

**Target and error model (fixed in the commit that added the eval, before any row was run).** The target is the first ionization limit minus the level, both as printed. Its error is the quadrature sum of four printed uncertainties: the level, the limit, and the two levels given as known. That is between 5e-7 and 4.3e-6 eV. The given energies are part of the question and a formula through them passes their errors on with weights that differ from one; the eval does not model that. The file gives no covariance; the error of the limit is common to all targets and all given energies.

**Scoring.** Gaussian, with the verdict as a band in chi-squared per degree of freedom (pass up to 2), for the reasons above. With errors of a few parts in a million the closeness is the more informative number for every row that is not exact.

**What the status quo scores, and why.** To be filled in after the first run; the expectation written before it is in `status_quo_note` of eval.yaml. No theory computes these energies from first principles to this precision. Quantum mechanics gives the form of the answer (a quantum defect that varies smoothly with energy); the two given members then fix two numbers per series.

**Who is favoured by its existing.** Rows that use the given energies, and among them the quantum-defect formulas. The ionization limit in the file may itself come from fitting such a formula to these levels (the file does not say), in which case the targets lean towards it. A row for which the valence electron sees a bare charge +1 (no quantum defect) is the calibrated failure: it should be wrong by tens of per cent for s and p and by parts in a thousand for f.

**Weaknesses.**
- One atom, one compilation. The uncertainties are the compiler's.
- The energy given as known in one case is the target of another (6s is asked from 5s and 4s; 5s is asked from 4s and 3s). Each request is complete in itself, and a row that answers from the request alone gains nothing; a program that kept the inputs of earlier requests could look answers up. The harness's repeat and order probes are the guard.
- The label n is a shell-model label.
- The question is an extrapolation by one step. It does not ask for a quantum defect from first principles, which is the hard problem; no row here attempts it (a Hartree-Fock or model-potential row would be the honest next rung, expected at 1e-3 to 1e-2 of the binding energy).
