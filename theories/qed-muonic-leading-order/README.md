# qed-muonic-leading-order

The status quo's calculation of the muonic Lamb shift, stopped at the two terms this repository computes
itself:

1. **Vacuum polarization at one loop.** The Uehling potential in first-order perturbation theory with the
   Schrödinger 2S and 2P states of a muon and a nucleus of finite mass: one numerical integral over the
   pair spectrum. Result for muonic hydrogen 205.0074 meV, muonic deuterium 227.6347 meV, as printed in the
   literature (arXiv:2205.10076, p.35; arXiv:1506.01298, p.4).
2. **Finite nuclear size at leading order.** −(Zα)⁴ m_r³ r²/12: −5.1975 r² meV/fm² for muonic hydrogen.

The code is `theories/status-quo/modules/leptons.py`, borrowed; no typed coefficient is read (the manifest
has no parameters). The stated uncertainty is one more power of α times the result, 0.73%.

**What is claimed.** That 99.5% of the muonic Lamb shift is a twenty-line calculation, and that what remains
(two-loop vacuum polarization +1.5 meV in hydrogen, the muon's self-energy −0.7 meV, recoil, nuclear
polarizability +1.7 meV in deuterium) is within the truncation it states. On
[`atomic/muonic-lamb-shift`](../../evals/atomic/muonic-lamb-shift/README.md) it is low by 1.0 to 1.4 meV in
hydrogen, 2.8 to 3.0 meV in deuterium and 15.8 meV in helium-3: FAIL against the data's errors (41.9σ),
PASS within its own (1.8σ), closeness 71%.

**What is borrowed.** The physics is the status quo's (`same_physics_as: status-quo`, `built_here: true`,
lineage status-quo): nothing here counts as an addition. The row exists so that the board shows what was
computed here next to the status-quo cell that carries typed theory.

**What it cannot see.** The proton radius puzzle is 0.35 meV, a quarter of this row's truncation.
