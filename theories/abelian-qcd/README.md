# abelian-qcd

The strong force as an abelian gauge theory: quarks in three colours, every colour with the same
charge under one U(1), and a single spin-1 gluon that carries no colour. It is QED with the
electron replaced by three copies of each quark. The LEP experiments used it as the foil for
their four-jet analyses: it contains no three-gluon vertex.

**Postulate.** One generator, the unit matrix on the three colours. The colour factors follow by
the same routine that gives QCD's from the Gell-Mann matrices: C_F = 1, C_A = 0, T_F = 3
(against 4/3, 3, 1/2). All of the tree-level machinery is the status quo's, borrowed and
declared; the row's own content is the generator and what follows from it.

**What it answers and how it fares** (2026-12-15):

| eval | verdict | what happens |
|---|---|---|
| [particle/three-jet-angular](../../evals/particle/three-jet-angular/) (not counted) | same answer as QCD | one radiated gluon does not know whether gluons carry colour |
| [particle/colour-factors](../../evals/particle/colour-factors/) | FAIL, 39σ | C_A/C_F = 0 and T_F/C_F = 3 against fitted 2.2 and 0.3 |
| [particle/three-jet-rate-running](../../evals/particle/three-jet-rate-running/) | FAIL | with C_A = 0 the coupling grows with energy; the three-jet fraction is predicted to rise from 22 to 44 GeV and falls; the one-loop coupling diverges before the Z for five of eight resolutions, where the row declines |
| [particle/four-jet-angles](../../evals/particle/four-jet-angles/) (not counted) | FAIL under the eval's own 5% errors | no gluon splitting into gluons, 37% quark pairs: the Bengtsson–Zerwas and Nachtmann–Reiter distributions come out too flat by 20–30% |

**Why it is here.** It is the wrong answer that shows which measurements need the gluon
self-coupling and which do not.

**A note on the name.** "U(1)³", one U(1) per colour, is a different abelian theory with T_F = 1
instead of 3; it is excluded as well (χ² = 359 for the 8 numbers of particle/colour-factors) and
is not a row.
