# quantum-theory: quantum mechanics of systems prepared together (a part of the status quo)

**What it is.** The part of the status quo that answers the foundations evals of `evals/quantum`: a composite
system has a state in the tensor product of its parts' state spaces, a measurement along a direction is a
projection with Born-rule probabilities, and imperfect apparatus is classical noise on top. Every answer is the
status quo's module `quantum_foundations.py`, borrowed unchanged; the row exists so that the page shows which
part of the patchwork earns these cells.

**What it takes as given.** The state and the apparatus. The evals hand over the source as the experimenters
characterised it (two correlations, a visibility, a fidelity, detection efficiencies) and the settings. The
theory has no constant and no parameter of its own here.

**What it does not do.** It does not say what an outcome is or when one happens (the measurement problem), and
no eval here separates its interpretations: `pilot-wave` and `superdeterminism` give the same numbers and are
drawn as borrowing them. Where an experiment prints no characterisation of its source, the eval gives the
contrast of a preceding run, and the "prediction" is then only that the apparatus repeats itself.

**Stances.** Entanglement is real and its correlations are not those of any local model; they carry no signal.

## Where it stands (2026-12-15, first run)

| eval | counted | this row | local-hidden-variables |
|---|---|---|---|
| quantum/bell-chsh (Innsbruck, Delft, Munich) | yes | PASS, χ²/dof 1.7 | FAIL, 30σ |
| quantum/bell-human-choices (BIG Bell Test) | yes | PASS, χ²/dof 0.18 | FAIL, 65σ |
| quantum/ghz-mermin | yes | PASS, 2.0σ (TENSION, 3.1σ, on printed errors alone) | FAIL, 101σ |
| quantum/leggett-inequality | no | PASS, 0.5σ | out of scope (leggett-nonlocal-realism: TENSION, 3.2σ; 1.8σ with the visibility's error) |
| quantum/bell-nist-published | no | PASS, 0.7σ | FAIL, 5.4σ |
| quantum/bell-nist-raw (six further runs) | no | **FAIL, χ²/dof 10.9**: the published parameters over-predict five runs of six | FAIL, χ²/dof 7.3: below all six |
| quantum/bell-munich-raw | no | PASS, 2.2σ | TENSION, 4.1σ |
| quantum/delayed-choice | no | PASS by construction of the error | out of scope |

Every cell of this row is flagged `selected`: the evals were added by someone who knew these answers.

## Status-quo modules of the third session that this row does not cover

The row is cut by hand: it borrows `quantum_foundations.py` and `zenodo_quantum.py` (photon counting behind
beam splitters, `quantum/hom-quantum-dot`). It leaves out, of what the status quo gained in the third session:

- `quantum_lab.py`. Five of its nine observables (the Compton shift, the photoelectric effect, Stern-Gerlach,
  the Lande factor, Franck-Hertz) are carried by [standard-model](../standard-model/), which has the
  photon, the electron and its spin g-factor. The other four are carried by NO part: two slits with
  electrons and the diffraction of molecules (`matterwave.*`), which are plain quantum mechanics and would
  belong here, and the two quantum Hall evals (`hall.*`), which are counted and need the solid state as
  well. They were not borrowed because this row declares no constants (h, e, m_e would have to be added)
  and was written for the foundations evals; adding the two matter-wave cells is one borrow line with
  `only=` and three constants.
- `outsider_tests.py`, observable `matter.spontaneous_radiation` (no radiation from matter at rest, against
  the collapse models): a statement of unitary quantum theory that would belong here; not borrowed yet. Its
  eval is a limit scored as a measurement and is not counted.
- `eras2_quantum.py` (whole-number charges on a drop): carried by standard-model.
- `radiation.py`, `atomic_xray.py`, `leptons.py`, `qcd.py`: quantum field theory of particular particles;
  standard-model.
- everything classical (mechanics, electromagnetism, heat, devices) and everything with gravity.
