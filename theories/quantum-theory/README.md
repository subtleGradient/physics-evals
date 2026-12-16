# quantum-theory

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

## Scores (2026-12-15, quantum pack, no probes; all three cells are flagged `selected`)

| eval | verdict |
|---|---|
| quantum/bell-atoms-munich-2016 | PASS, χ²/dof 2.64 (2.7σ); marginal: the June run's four correlators are described less well by one visibility and one offset than the April run's |
| quantum/bell-photons-innsbruck-1998 | PASS, χ²/dof 1.12 |
| quantum/bell-photons-nist-2015 | PASS, 0.6σ (R = 1.096 against 1.109 ± 0.020) |

## What is honest to say

These passes were known in advance; the evals were added because of them. What the row shows is that
the framework gives the measured correlations with a handful of apparatus numbers, where any local model
is bound to fail (row [local-hidden-variables](../local-hidden-variables/)). It predicts nothing about
why a particular apparatus has the visibility it has.

Everywhere else it is out of scope, and says so.

Regenerate the borrowed files after the status quo changes:

    python3 theories/quantum-theory/derivations/sync_from_status_quo.py
