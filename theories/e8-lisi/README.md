# e8-lisi

A. Garrett Lisi's "An Exceptionally Simple Theory of Everything". Sources in `~/Uploads/01c_arxiv-outsider-toes/e8-lisi/`:
Lisi, arXiv:0711.0770 (the proposal); Lisi, arXiv:1006.4908 (an explicit embedding of one generation); Distler and
Garibaldi, arXiv:0905.2658 (the critique). Page numbers are of those PDFs.

## What is claimed

- All fields of the Standard Model and gravity are parts of one connection valued in a non-compact real form of
  the Lie algebra E8, over a four-dimensional base manifold (p. 27). The quantum numbers of the known particles are
  matched to roots of E8; "a handful of new particles" are left over (pp. 22-23).
- "This structure suggests three fermionic generations related by triality" (p. 29), a relation the author calls
  "not perfectly clear" (p. 30).
- "The theory has no free parameters. The coupling constants are unified at high energy, and the cosmological
  constant and masses arise from the vacuum expectation values of the various Higgs fields": g1 = sqrt(3/5),
  g2 = g3 = 1, Lambda = (3/4) phi^2 (p. 29).
- "Currently, the symmetry breaking and action for the theory are chosen by hand to match the standard model"
  (p. 30). The quantum theory "awaits future work" (p. 30).

## What the critique proved

Distler and Garibaldi, Theorem 1.3 (p. 2): "There are no ToE subgroups in (the transfer of) the complex E8 nor in
any real form of E8", where a ToE subgroup holds the Lorentz group, a commuting compact gauge group, no fields of
spin above what is observed, and fermions in a complex (chiral) representation. In any embedding of gravity and a
gauge group in E8 the fermions come in a self-conjugate representation: for every generation there is a mirror
generation with the opposite handedness. The weak interactions are chiral. Lisi's 2010 paper embeds the gauge fields
and one generation in spin(11,3) inside E8 (abstract); it does not contradict the theorem.

## What the row does

| eval | answer | status |
|---|---|---|
| particle/gauge-coupling-unification | out of scope (turn 5) | the paper does no running; the answer would be minimal SU(5)'s (row `su5-gut`), which this row borrowed until turn 5 |
| cosmology/dark-energy-density | 1.2e-35 of the Planck density, from Lambda = (3/4) phi^2 with phi = 246 GeV | own arithmetic on the printed formula; our reading of phi, flagged `implied` |
| particle masses, alpha, mixing | declined | "arise from vacuum expectation values" that are not computed |
| weak decays, Z asymmetries, QCD | declined | action chosen by hand to be the Standard Model's; and the chirality theorem |
| gravity, cosmological distances | declined | the classical vacuum is de Sitter space with Lambda = (3/4) phi^2 (p. 27) |
| Bell tests | declined | no quantum theory yet |

## Results (run of 2026-12-15, no probes)

| eval | verdict |
|---|---|
| particle/gauge-coupling-unification | out of scope since turn 5 (with su5-gut's running borrowed it was FAIL: 0.074, 61 sigma, minimal SU(5)'s known failure) |
| cosmology/dark-energy-density | FAIL: 88 decades too large (the eval is shown, not counted) |

## What is honest to claim, and what is not

- The scored cell is our inference from one line of the paper's summary, and it fails (the unification line, the other
  number the summary gives, is out of scope since turn 5). The author did not
  print either number. On the cosmological constant he wrote that it might "run from large values at an
  ultraviolet fixed point to the tiny values we encounter at low energies" (p. 30); no calculation of that is in the
  papers here, so the classical value is what the printed formula gives.
- If the new particles of the model are not all heavy, the running changes and the unification cell would move; the
  paper says they "presumably have large masses" (p. 23).
- The theory's appeal is a classification: the known quantum numbers fit a beautiful structure. This board scores
  numbers, and the papers offer almost none. The one structural claim that can be checked, chiral fermions in
  three generations inside E8, was checked by mathematicians and does not hold.
- The row does not borrow general relativity's or the Standard Model's modules, although the action is built to
  contain both: the Standard Model part is put in by hand, and the gravity part comes with a cosmological constant
  that is not small.

## The measurement that would decide it

The paper names proton decay (p. 23) and new particles at the LHC (p. 30), with no rate and no mass. A proton-decay
eval from the Super-Kamiokande limits (arXiv:1610.03597 is in `~/Uploads/01c_arxiv-outsider-toes/gut-proton-decay/`)
would give every grand-unified row a cell; this row could answer it only with a lifetime formula it does not have.
