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
