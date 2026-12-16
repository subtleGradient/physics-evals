# Session 3 notes: pk-atomic2b (atoms heavier than helium)

Written 2026-12-16 (UTC). Brief: build evals from the owner's folder `~/Uploads/08_nist-atomic-spectra-zeeman-franck-hertz`
in the existing pack `evals/atomic/`. Everything below is committed; every number quoted is from a run of this
repository on that day (with probes) or from a file named next to it.

## What the folder holds

NIST ASD 5.12 tables, retrieved by the owner on 2026-12-15: levels (eV, with uncertainty) and lines (50 to 2000 nm,
with transition probabilities) of H I, He I, Na I, Ne I, Cd I, Hg I, Hg II, each as CSV and as the HTML output. Only
the Hg I level table has a Lande-g column (20 values, no uncertainty). There is no Zeeman pattern, no Franck-Hertz curve
and no X-ray line in the folder; the 1914 paper of Franck and Hertz is in folder 13 as a scan with OCR text.

## What was built

| eval | numbers | counted | rows that answer it (closeness; strict verdict) |
|---|---|---|---|
| atomic/franck-hertz-1914 | 1 (4.9 ± 0.1 V, printed pp. 463, 467) | yes; quantum + electromagnetism | status-quo 100 % PASS; bohr 100 % PASS (selected); elastic-until-ionization 6 % FAIL (55 sigma) |
| atomic/mercury-lande-g | 20 | yes; quantum + electromagnetism | status-quo 48.6 %; lande-1923 39.1 % (declines 3); lorentz-normal-zeeman 10.5 %; all FAIL |
| atomic/sodium-term-values | 46 | yes; quantum | rydberg-1890 55.6 % (4 fitted numbers); status-quo 45.7 % (none); bohr 29.5 %; all FAIL |
| atomic/sodium-doublets | 13 | no (differences of the same rows) | status-quo 61.3 %; bohr 52.2 %; both FAIL |
| atomic/valence-electron-ionization | 6 | yes; quantum | status-quo 36.0 %; bohr 13.1 %; both FAIL; rydberg-1890 out of scope |

New rows (all with a `claims:` block): `elastic-until-ionization`, `lorentz-normal-zeeman`, `lande-1923` (kind historical),
`rydberg-1890` (historical, `built_here`, four constants fitted on the dev split by its `derivations/fit_defects.py`).
Additive files: `theories/status-quo/modules/{atomic_collisions,zeeman,atomic_alkali}.py` with their `observables.d`
fragments; `theories/bohr/modules/{collisions,alkali,doublets}.py` with theirs. Tests:
`evals/atomic/tests/test_heavier_atoms.py` (11 tests; among them, the Hartree-Fock machinery with no core reproduces
hydrogen to 1e-9 Hartree, and the g-sum of the 6s6p J = 1 pair of mercury).

## What is honest to claim, and what is not

- **Franck-Hertz is the only PASS, and it could hardly have failed**: the paper itself compares 4.9 V with h nu of the
  253.6 nm line (4.84 V, p. 465). It is one number at 2 %. What the eval does is put the experiment on the board and
  show that the authors' own reading (ionization) fails once the spectroscopic ionization energy is supplied; that
  step is ours and the row is flagged `implied`.
- **Every other cell is a FAIL by design of the error model**, which is the database's (sodium, the six ions) or ours
  (one unit of the last printed digit for the g-factors). The evals rank by closeness. A FAIL of `status-quo` there
  measures this repository's implementation (pure or one-configuration coupling; Hartree-Fock without correlation),
  not quantum mechanics.
- **The status quo's sodium answer is a real calculation** (frozen-core Hartree-Fock in a B-spline basis, about 250
  lines, nothing fitted, numerically stable to 1e-8 Hartree against changes of the mesh). It is still only the lowest
  rung: it is beaten overall by a formula with four fitted numbers, equals hydrogen's answer for f and g levels, gets
  the p doublets at three quarters of their size and the d doublets with the wrong sign. All of that is in the READMEs.
- **One place where the status quo's refinement makes things worse**: the singlet-triplet mixing computed from the
  level energies moves 6s8p 3P1 of mercury away from the measured g (1.366 against 1.4946; the unrefined formula
  gives 1.5), and the uncertainty the module states does not cover it. Left as it is.
- **Not claimed**: that the Lande eval tests QED (the alpha/2 pi term is visible on one level, 6s7s 3S1, and is
  swamped elsewhere); that the g-factor errors are real errors; that the references behind the six ionization
  energies are measurements of one kind (the codes are not resolved on this machine).
- Numbers recalled from memory are marked where they stand: the Hartree-Fock orbital energies of Na+ used as a check
  when the module was written, the later-literature remark on the growth of the Franck-Hertz spacing, the citations of
  Lorentz, Zeeman, Lande, Rydberg and Bohr 1915. No measured target is from memory.

## Not built, and why

- **Zeeman patterns of lines (normal triplet of the red cadmium line, anomalous patterns of the sodium D lines).** No
  measured splitting is on this machine. The g-factors of mercury are the only Zeeman data; a line's pattern follows
  from the g of its two levels.
- **Radiative lifetime of sodium 3p (quantum + electromagnetism in one calculation).** The Na I line table gives
  A = 6.16e7 and 6.14e7 per second for the D lines with accuracy grade AA and reference codes T6617, T6568, T6567.
  No file here says whether those are measurements or calculations, or what AA means as an error. It would be a good
  two-sector eval: the status quo's module already has the orbitals, and the classical damped oscillator of Lorentz
  gives nearly the right lifetime, which is an instructive calibration row. Needs the measurement papers.
- **Neon Franck-Hertz, and the higher mercury steps.** No measured curve.
- **Moseley's law.** Exists as `radiation/k-alpha-x-ray-lines` (another helper's).
- **Cd I, Ne I, Hg II, and the levels of Hg I as energies.** Measured and vendorable, but no row on the board can
  compute the levels of a two-valence-electron or open-shell heavy atom, so the evals would rank nothing.
- **He I and H I.** Covered by the older evals of the pack.
- **A core-polarization correction for the status quo's sodium answer.** It is the known missing piece (second-order
  many-body perturbation theory in the same spline basis); not done in the time.

## What a classical continuum model of space would have to say

For the helpers who will make `fluid4d` and the fork answer these evals, per eval:

- **franck-hertz-1914.** It has to produce a threshold: an electron passing an atom must be unable to hand over
  any energy below h nu of the atom's resonance and able to hand over exactly that above it. A medium with a
  continuous spectrum of excitations predicts a loss at every energy and no maxima. Stating E = h nu as a
  postulate and using it is the status quo's answer, and should be declared borrowed.
- **mercury-lande-g.** It has to say what the electron's spin is in the medium and why its magnetic moment per unit
  of angular momentum is twice that of an orbiting charge (and 2.00232, not 2). A circulating charged fluid gives
  g = 1, the row `lorentz-normal-zeeman`. It then has to add angular momenta as quantum vectors; there is no
  classical route to J(J+1).
- **sodium-term-values and valence-electron-ionization.** It needs the exclusion principle: ten electrons that
  fill shells and screen the nucleus incompletely, and an eleventh that cannot join them. A model with hbar and
  the Coulomb force but no antisymmetry puts all eleven electrons in 1s and gets nothing right. Reusing the
  Hartree-Fock module is borrowing the status quo.
- **sodium-doublets.** It needs the spin-orbit interaction with its Thomas factor, which comes from the kinematics
  of special relativity; and it would earn a cell of its own only by getting the inverted d doublets right, which
  the status quo as implemented here does not.

In short: each of these evals asks for hbar, spin one half and the exclusion principle. A continuum model that
does not derive them is out of scope here, and that is the honest cell.

## For the lead

- The three new status-quo modules are not assigned to a part by `sync_from_status_quo.py`. Suggested:
  `atomic_collisions` to `relativistic-light-quanta` (it is E = h nu and energy conservation), `zeeman` and
  `atomic_alkali` wherever `atomic.py` goes.
- `quantum-mechanics` (another helper's historical row, no spin) could answer `atom.valence_term_value` by borrowing
  `atomic_alkali.py`; without the spin-orbit term its doublets would be zero.
- `evals/ERAS.md` was not edited (its table is dated; the five evals carry `year` and `sectors`).
- `atomic/valence-electron-ionization` uses `data/nist-asd/ionization` (vendored in session 1, from folder 28), not
  folder 08. It was added because it asks the sodium question of other atoms; drop or uncount it if that folder was
  another helper's to use.
- The status quo's sodium module is slow without `threadpoolctl` when the machine is loaded (15 s against 1 s): it
  limits the linear-algebra threads itself when the package can be imported, as it can here.

## Data the owner could supply

1. The lifetime measurements of sodium 3p (the papers behind ASD's T6617, T6568, T6567) and the definition of ASD's
   accuracy grades: a two-sector eval, described above.
2. A table of measured Zeeman splittings of lines (cadmium 643.8 nm, sodium D, mercury 546.1 and 253.7 nm) with fields.
3. ASD level tables with Lande g for atoms with many measured values (Fe I, Ne I, the rare gases), and the source
   papers with uncertainties for mercury.
4. Level tables of the heavier alkalis (K, Rb, Cs) and of Li I: the doublets grow as Z^2 and test the spin-orbit
   calculation where it matters; Li I excited levels would extend the six-ion eval.
5. A Franck-Hertz curve as numbers (a modern teaching-lab data set for mercury and neon with stated errors).
6. Tabulated Hartree-Fock orbital energies (Clementi and Roetti 1974), so that the check of the module does not rest
   on memory.
