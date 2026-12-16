# atomic/sodium-fine-structure

**What is asked.** For thirteen shells of the valence electron of sodium (3p to 8p, 10p, 11p; 3d to 6d, 10d): the energy of the level J = l + 1/2 minus that of J = l − 1/2. The first case is the splitting of the sodium D lines, 2.132 meV.

**Data.** Differences of unbracketed levels in the NIST Atomic Spectra Database list of Na I (owner's upload folder 08), read by `build.py` with the reader of [sodium-valence-levels](../sodium-valence-levels/README.md). Nothing is retyped. Doublets printed as one value (7d, 8d, 9d, all f) are left out.

**Not counted.** It is a view of levels that sodium-valence-levels counts.

**Error model (fixed in the commit that added the eval, before any row was run).** Quadrature sum of the two printed uncertainties, no correlation: 8e-9 eV for 3p, 3.5e-6 eV for 4p to 8p, 3.5e-7 eV for 10p, 11p and the d doublets. The true errors of the differences are probably smaller.

**Who is favoured by its existing.** Quantum mechanics with electron spin. A row without spin has one level per (n, l) and answers zero. Among rows with spin, the d doublets are inverted (the level of larger J lies lower, by 6.2e-6 eV at 3d), which one electron in a central field cannot give; the expectation written before any run is in `status_quo_note` of eval.yaml.

**First run (two rows; both FAIL).**

| row | what it computes | closeness | 3p (2.132e-3) | 4p (6.93e-4) | 5p (3.06e-4) | 11p (2.13e-5) | 3d (−6.2e-6) | 10d (−3.8e-7) |
|---|---|---|---|---|---|---|---|---|
| `complete-screening` | no spin: zero | 55.9 % | 0 | 0 | 0 | 0 | 0 | 0 |
| `status-quo` | spin-orbit of one electron in its local-exchange central field | 53.2 % | 5.61e-3 | 1.38e-3 | 5.67e-4 | 3.58e-5 | +1.20e-5 | +4.3e-7 |

Splittings in eV, measured value in the column head. The closeness scale here is linear in the splitting over a prior of ±0.01 eV, so an answer of zero is "close" to every small splitting and outscores a calculation that is a factor of two off; read the columns, not the percentage.

**What the status quo scores, and why.** FAIL, and worse than expected on the p doublets: 2.6 times the measured splitting of the D lines, 2.0 times at 4p, 1.7 to 1.9 times higher up. The d doublets come out positive where the measured ones are negative, as written before the run. The factor on the p doublets is the fault of the module's field, not of spin-orbit coupling: the local exchange potential of the ion's density is too attractive between 1 and 4 Bohr radii (the effective charge it gives at 2 Bohr radii is 1.41 where the ion's charge cloud has all but ended), so the 3p orbital is pulled into the core (it is bound by 3.60 eV against the measured 3.04) and its mean inverse cube radius, which sets the splitting, comes out near 0.56 atomic units. The stated uncertainty (coefficient 1 in place of 2/3) does not cover this: chi2/dof with it is 11.7. A Hartree-Fock field, which lib-pyscf uses for the levels, would not have this defect; lib-pyscf as set up here has no relativity and does not answer. The status quo's cell is a failure of the approximation made in its module (one textbook central field, written in an evening) and says nothing against the consensus calculation, which is not implemented.

**Weaknesses.** Thirteen numbers from one compilation; errors that ignore the correlation within a doublet; five of the thirteen are a known failure of every central-field calculation, so the eval cannot be passed by any row that is here or is likely to be written in an evening.
