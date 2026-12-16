# fluid4d: what was removed in version 0.5, one removal at a time

Each row is one commit. The numbers are the harness's, from `./pe run -t fluid4d` with probes on the
packs the removal touches and the scoreboard rebuilt; the cells of untouched packs are those of the
baseline run of version 0.4 made the same evening (2026-12-15). "Firm passes" are strict passes on
counted evals. "Own-code firm passes" are firm passes computed by the model's own code where the status
quo is silent or does worse. "Breadth" is the mean closeness over counted packs with out of scope
scored zero.

| step | description length (bits) | knob bits | shared core | imported share | firm passes | own-code firm passes | answers on counted evals | breadth |
|---|---|---|---|---|---|---|---|---|
| 0.4 as found | 74,756 | 219.7 | 0.03 | 0.51 | 27 | 0 | 38 | 58.9% |
| 1. P11 (liquid drop) and the `matter` borrow removed | 62,485 | 100.1 | 0.06 | 0.52 | 27 | 0 | 34 | 53.9% |
| 2. P9, P10 and the Dirac form of P8 removed; P8 cut back to the one-body Madelung case | 40,370 | 80.5 | 0.03 | 0.65 | 26 (see note) | 0 | 31 | 49.8% |

Note on the count of firm passes: between steps 1 and 2 a reviewer's commit (8de0ae3) made
`electromagnetism/michelson-morley` shown, not counted. That eval was one of the 27; the model still
passes it with the borrowed calculation. No firm pass was lost to a removal in steps 1 and 2.

## 1. P11, the liquid drop, and the borrowed thermodynamic identities

Removed: `modules/nuclear.py` and `observables.d/nuclear.yaml` (a borrow of `liquid-drop`'s module with
five fitted coefficients and six fitted error bars, 120 knob bits and 9,768 bits of borrowed code), and
`modules/matter.py` with `observables.d/matter.yaml` (a borrow of the status quo's thermodynamic
identities, 5,136 bits).

Cells lost: four counted nuclear cells, all of which failed strictly (binding energies 50.6% closeness,
charge radii 64.6%, separation energies 44.8%, shell gaps 47.0%), three uncounted nuclear cells (mirror
differences, light nuclei, excitation energies), and two uncounted `matter` cells that passed as the
status quo's own calculation. No firm pass was lost.

Why: nothing in P1–P10 constrains a nucleus. The drop's coefficients were another row's fit, two of its
five terms are not continuum mechanics, and the stated errors were residuals of that fit. The model is
out of scope on nuclei and on bulk matter, and the row now says so.

## 2. P9, P10 and the Dirac form of P8

Removed: `modules/fluctuations.py` (Bethe's mean excitation energy), `modules/twoelectron.py`
(Hylleraas's variational calculation and the first-order methods), the Dirac levels, the invariant-mass
recoil rule, the finite-size shift and the Bethe–Welton shift in `modules/atomic.py`, the charge of
3 bits for Bethe's cutoff, the 17-bit grid literal, and `modules/particle.py` with its one declined
observable (its reason cited P9). The derivation scripts 04 and 05, which checked the removed modules,
went with them. Own code fell from 39,248 to 17,024 bits.

Kept: the one-body non-relativistic levels, E_n = −μc²(Zα)²/2n². This is what the medium's own
structure contains of quantum mechanics: Madelung's theorem (1927) that an irrotational flow with
capillarity ħ²/(4m²ρ) and a compact phase obeys the one-body Schrödinger equation. It is the 0.3 form
of P8, the one the Lean files cover. It is still a postulate (the capillarity and ħ are put in), it is
still the status quo's physics at a lower order (`same_physics_as: status-quo`), and its cells are the
same as the rows `bohr` and `quantum-mechanics` give for one electron.

What does not follow from the medium, and is therefore gone: spin and Dirac's equation (Takabayasi's
variables are a rewriting, not a derivation); the electromagnetic field and its zero-point motion (not a
mode of this medium); two electrons (one wave in six dimensions; a flow in three gives Hartree's mean
field only).

Cells lost or worsened, all of them strict FAILs before and after:

| eval | counted | 0.4 | now |
|---|---|---|---|
| `atomic/hydrogen-levels` | yes | FAIL, closeness 79.9% | FAIL, 46.6% |
| `atomic/helium-ionization` | yes | FAIL, 57.0% | out of scope |
| `atomic/heliumlike-term-values` | yes | FAIL, 74.4% | out of scope |
| `atomic/hydrogenlike-ionization` | no | FAIL, 68.6% | FAIL, 41.8% |
| `atomic/heliumlike-ionization` | no | FAIL, 56.3% | out of scope |
| `atomic/hydrogen-fine-structure` | no | FAIL, 73.7% | FAIL, −17.5% (answered as zero: the flow has no spin) |
| `atomic/hydrogen-lamb-shift` | no | FAIL, 53.7% | FAIL, −16.6% (answered as zero) |

The stated uncertainties of version 0.4 are gone as well: the one-body postulate leaves nothing
uncomputed, so it states none, and what it lacks is simply wrong.
