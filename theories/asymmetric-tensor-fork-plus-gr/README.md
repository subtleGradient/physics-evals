# asymmetric-tensor-fork-plus-gr

**This is [`asymmetric-tensor-fork`](../asymmetric-tensor-fork/) with general relativity stapled in. It is a
comparison row: it is not the collaborator's model, not endorsed by him, and not a headline row.**

The owner asked what it would take for the fork to approach 100% without importing solutions from other theories.
The fork's own row answers that question with the model's own answers, pass or fail. This row shows the other
side: what an import buys and what it costs.

## What is stapled

One postulate, which the fork carried until its version 0.1 and then gave up:

- **F2.** The symmetric part of the tensor is a general ten-component strain and obeys Einstein's equations; the
  medium's rest frame does not enter them.

F2 is not derived from the medium. The author's own field equation (his eq. 29) becomes linearised general
relativity only when the strain is given six components that his tensor does not have, and the consistent
non-linear completion of that is Einstein's theory whole
([derivation](../asymmetric-tensor-fork/derivations/FIELD_EQUATION.md), Result 3). So F2 is general relativity
adopted, and its cells are borrowed from `status-quo` and drawn as the status quo's.

## What is whose

| cells | whose |
|---|---|
| static gravity, null tests (four), wave speed, cosmology, galaxies, atoms, the electron anomaly, the Bell tests | the fork's, borrowed unchanged (`borrows: asymmetric-tensor-fork`) |
| binary-pulsar orbital decay (both evals), double-pulsar timing, Nordtvedt effect, constancy of G, preferred-frame coefficients, delay of gravitational waves in a potential, isotropy of the electron's inertia | general relativity's and special relativity's, borrowed from `status-quo` (modules/dynamics.py, lorentz.py, white_dwarf_binaries.py) |
| polarization of gravitational waves | two lines here by F2; the answer is the status quo's |

This row has no answer of its own anywhere.

## What the import buys and costs (gravity that moves and the polarization test; runs without probes, 2026-12-15)

| eval | the fork, own answers | this row |
|---|---|---|
| dynamics/binary-pulsar-orbital-decay | FAIL 7% (1.3 × 10⁴σ; the double pulsar only) | PASS 99% (borrowed) |
| dynamics/pulsar-white-dwarf-orbital-decay (new on 15 December) | FAIL 80% (7.5σ): the scalar wave, a sixth of Einstein's rate | PASS 100% (borrowed) |
| dynamics/double-pulsar-post-keplerian | PARTIAL 70% (two of three parameters) | PASS 100% (borrowed) |
| dynamics/preferred-frame-gravity | PARTIAL 12% (α₁ only) | PASS 100% (borrowed) |
| lorentz/gw-polarization | FAIL 37% (9.0σ) | PASS 100% (= status quo) |
| dynamics/llr-nordtvedt, dynamics/gw170817-shapiro-delay | out of scope (the manuscripts do not say) | PASS (borrowed) |
| dynamics/g-dot, lorentz/electron-isotropy | PASS on the author's assertions | PASS (borrowed calculation) |

Bought: seven cells that fail, are incomplete or are unanswered become passes, every one of them general relativity's answer.

Not bought: `dynamics/saturn-external-field-quadrupole` stays a FAIL at 8.4σ in this row too. That failure is the
price of the fork's galaxy law F1 (completed to the quasi-linear MOND field equation, a declared import of the
fork's), not of its dynamics, and stapling general relativity on top does not remove it; a galaxy law of that
kind and Einstein's equations in the solar system are, besides, two different theories of gravity in one row.
Cost: the row now contains another theory. The board charges the borrowed files in its description length and
draws these cells pale; none of them counts as something the model adds. Two of the fork's sectors then
contradict each other inside one row: Einstein's equations for everything that moves, and an expansion law
that is not a solution of them with any source.

The manifest fragment `observables.d/all.yaml` is generated from the fork's by
[derivations/build_manifest.py](derivations/build_manifest.py); run it again after any change of the fork.
