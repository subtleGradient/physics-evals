# lattice-qcd

The part of the status quo that cannot be recomputed here: QCD on a space-time lattice. The row
holds published lattice results, typed with the page they are printed on, for questions where
`status-quo` itself declines. It is a lookup of other people's calculations and is declared as
one (`status: lookup`; every number is a `postulated` parameter whose digits are charged).

**What it holds now.** Five glueball masses of SU(3) gauge theory *without quarks* from
A. Athenodorou and M. Teper, arXiv:2007.06422, Table 18 (PDF p. 47): 0⁺⁺ 1.653(26), 0⁻⁺ 2.561(40),
2⁺⁺ 2.376(32), 2⁻⁺ 3.07(6), 1⁺⁻ 2.944(42) GeV, converted by the authors with r₀ = 0.472(5) fm,
"errors are statistical only". The same numbers with their printed strings are in
[data/glueballs-typed/typed.yaml](../../data/glueballs-typed/typed.yaml).

**What it answers.** `hadron.glueball_mass` in
[particle/glueball-spectrum](../../evals/particle/glueball-spectrum/) (not counted). Its stated
uncertainty is the printed one. It does not cover the absence of quarks or the assignment of MeV
to a theory without quarks; the paper says the latter is "strictly speaking ... not possible".

**What it is not.** Not a calculation. Not evidence that anything here can do lattice QCD. The
earlier calculations (Morningstar and Peardon 1999; Chen et al. 2006) are typed in the same data
file and compared in the eval's README; the row uses the most recent one, which is also the one
the PDG's 2026 review quotes, chosen by that rule and not by which fits the candidates best (the
older ones, with larger errors, are nearer the X(2370) in units of their errors).
