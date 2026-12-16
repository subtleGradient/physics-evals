# wolfram-model

The Wolfram model of fundamental physics. Sources in `~/Uploads/01a_arxiv-outsider-toes/wolfram-physics/`:
S. Wolfram, arXiv:2004.08210 (448 pages); J. Gorard, arXiv:2004.14810; and S. Aaronson's review of *A New Kind of
Science*, arXiv:quant-ph/0206089, which criticizes the 2002 precursor. Page numbers are of those PDFs.

## What is claimed

- Space is a hypergraph; a fixed rule rewrites it; the rewriting events and their causal relations form a causal
  graph, which is space-time. Quantum mechanics is to arise from the "multiway" graph of all possible rewriting
  orders. The rule of our universe is not known.
- For classes of rules (Gorard, abstract; Sects. 2.3-3.3): causal invariance is a discrete general covariance and
  gives discrete Lorentz covariance; with "asymptotic dimensionality preservation" (p. 36) the continuum limit
  obeys a discrete form of Einstein's field equations.
- "Both general relativity and quantum mechanics arise with great generality in models of our type" while "the
  effective dimension of space, the local gauge group, and the specific masses and couplings of particles" are
  specific to the rule (Wolfram, p. 419).
- Order-of-magnitude estimates "subject to many assumptions" (pp. 414-418): about 1e116 branches of the universe
  today; elementary length 1e-93 m, time 1e-101 s, energy 1e-30 eV; an electron of 1e35 elements and radius 1e-81 m;
  "oligon" particles with masses of small multiples of 1e-30 eV that "could play a role in dark matter"; a maximum
  entanglement speed of about 1e5 solar masses per second.

## What the row does, and whose the answers are

| pack | answer | whose |
|---|---|---|
| gravity, dynamics, Lorentz (20 observables) | general relativity's | **borrowed** whole from `theories/status-quo`; the continuum limit is taken as a postulate on Gorard's statement |
| cosmology | declined | neither matter content nor cosmological constant is fixed |
| galaxies | declined | dark matter is "(possibly) relic oligons" (p. 357); nothing is computed |
| particles, constants | declined | depend on the unknown rule |
| Bell, GHZ, delayed choice | declined | no correlation function is derived in the papers here |

Nothing in this row is computed from a hypergraph. `derivations/sync_borrowed.py` regenerates the borrowed list.

## Results (run of 2026-12-15, no probes)

All 20 borrowed cells of the gravity, dynamics and Lorentz packs are PASS, identical to the status quo's and drawn
as borrowed. Every other eval is out of scope. The row has no answer of its own.

## What is honest to claim, and what is not

- **The passes are general relativity's.** They show that the model's authors claim the right limit. They do not
  test the claim: Gorard's result is for classes of rules under assumptions (causal invariance, dimension
  preservation, and in his derivation a further ergodicity-type averaging), not a derivation for a rule known to
  describe the world.
- On Lorentz invariance the row answers "exact" (borrowed), on the authors' statement. A discrete structure that
  singled out a frame would show up in `lorentz/vacuum-dispersion-grb` and the isotropy evals; the authors claim
  it does not, and give no size for any residual effect.
- On entanglement the 2020 papers reinterpret it (branches of the multiway system) and compute no Bell correlation.
  Aaronson's theorem (Sect. 3.2, p. 9) is about the 2002 proposal of deterministic evolution with "long-range
  threads": it cannot be made compatible with both special relativity and Bell-inequality violations. Whether the
  2020 multiway construction escapes it is not something the papers on this machine let us score; the cells are
  out of scope, not failed.
- The model's own numbers are far from any measurement on this board. One of them meets a bound it quotes itself:
  oligons of about 1e-30 eV against "current data indicates only that particles constituting dark matter probably
  have masses >~ 1e-22 eV" (p. 418).

## What would decide it

A rule. With a specific rule the dimension of space, the gauge group and the particle masses become computable in
principle (p. 419), and every particle eval on this board becomes a test. Without one, the measurable handles the
papers name are the maximum entanglement speed (p. 418) and local changes of dimension; neither comes with a
proposed experiment or a magnitude that present data reach.
