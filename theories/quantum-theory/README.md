# quantum-theory

> **Turn 5.** `theories/status-quo` is retired. This row no longer borrows from it: the modules it answered with are
> copied into its own `modules/` and `observables.d/` (trimmed to the answers this row gives where a module served
> several rows), its fit scripts into `derivations/`, and the row is charged for them. `observables.d/out_of_scope.yaml`
> is now kept by hand. What follows, written when the row was a generated part of the status quo, is kept as history;
> the current scope and tags are in `theory.yaml` and [docs/BLESSED.md](../../docs/BLESSED.md).


The general framework of quantum theory, as one part of the patchwork that
[theories/status-quo](../status-quo/) is. It owns no code: every answer is borrowed unchanged from the
status quo's module `modules/quantum_foundations.py` and is shown on the board as such. It is a separate
row from [quantum-mechanics](../quantum-mechanics/) (the historical non-relativistic theory of the atom)
because it contains no Hamiltonian at all.

## What is claimed

- **Q1.** The state of a pair of systems is a density matrix on the tensor product of the two state spaces.
- **Q2.** A two-outcome measurement is a pair of projectors; an outcome's probability is the trace of the
  state with its projector (Born rule); for two stations the projector is the tensor product of the local ones.

No constants, no parameters. What the postulates do not give is the apparatus (how pure the state is,
how the two stations' axes are aligned); where an eval offers a calibration sample those numbers are
fitted to it, and the harness counts them.

## What it answers

| observable | answer | status |
|---|---|---|
| `bell.correlations` | E(a,b) = V ⟨ψ| σ(a) ⊗ σ(b + η) |ψ⟩ by 4×4 matrices; V and η fitted to the calibration sample | derived; 2 numbers fitted per case |
| `bell.ch_ratio` | click probabilities of a|HH⟩ + b|VV⟩ behind two polarizers with the given efficiencies and backgrounds | derived, first order in the pair and background probabilities |
| `bell.correlation_scan` | four sinusoids of one period with additive phases; 8 apparatus numbers fitted to the calibration rows | derived; 8 numbers fitted |
| `ghz.fourth_correlation` | ⟨ψ| σ ⊗ σ ⊗ σ ⊗ σ |ψ⟩ by 16×16 matrices, times one visibility taken from the three given correlations | derived |
| `photon.delayed_choice_interferometer` | one excitation in two modes: α = 0, visibility 1 (paths recombined), 0 (apart), whenever the choice is made | derived, ideal source and optics |

## Scores (2026-12-15, quantum pack, no probes; every cell is flagged `selected`)

| eval | verdict |
|---|---|
| quantum/bell-atoms-munich-2016 | PASS, χ²/dof 2.64 (2.7σ); marginal: the June run's four correlators are described less well by one visibility and one offset than the April run's |
| quantum/bell-photons-innsbruck-1998 | PASS, χ²/dof 1.12 |
| quantum/bell-photons-nist-2015 | PASS, 0.6σ (R = 1.096 against 1.109 ± 0.020) |
| quantum/ghz-four-photons-2003 | PASS, 1.2σ (−0.803 against −0.789 ± 0.012) |
| quantum/delayed-choice-single-photon-2006 (not counted) | PASS, χ²/dof 0.6 with the eval's allowance of 0.1; with the printed error of α (0.01) the ideal answer 0 would be 12σ from the measured 0.12 |

## What is honest to say

These passes were known in advance; the evals were added because of them. What the row shows is that
the framework gives the measured correlations with a handful of apparatus numbers, where any local model
is bound to fail (row [local-hidden-variables](../local-hidden-variables/)). It predicts nothing about
why a particular apparatus has the visibility it has.

Everywhere else it is out of scope, and says so.

Regenerate the borrowed files after the status quo changes:

    python3 theories/quantum-theory/derivations/sync_from_status_quo.py
