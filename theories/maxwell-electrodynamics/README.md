# maxwell-electrodynamics

Maxwell's equations alone: one part of the status quo, shown as its own row so that the board says which
questions classical electrodynamics answers by itself.

Every answer is borrowed unchanged from `theories/status-quo/modules/history_em.py`; the cells are drawn as the
status quo's and add nothing to it.

| eval | answer | why |
|---|---|---|
| electromagnetism/inverse-square-cavendish-1773, inverse-square-maxwell-1879 | exponent excess d - 3 = 0 | Gauss's law in three dimensions |
| electromagnetism/hertz-wave-speed-air | distance over c | the field equations in empty space are a wave equation |
| electromagnetism/units-ratio-light-speed | the speed of light is the ratio of the units | both are 1/sqrt(epsilon_0 mu_0) |
| electromagnetism/blackbody-radiation-constants | none | needs a rule for sharing heat among the modes of the field; the classical rule diverges |

Everything else on the board is out of scope: the row has no quantum, no gravity and no theory of matter. The
table-top evals of the same pack that were decided against classical electrodynamics (the photoelectric effect, the
Compton shift, the gyromagnetic ratio) have their own classical rows, built by another helper
(`classical-wave-light`, `classical-orbital-magnetism`); this row does not answer them.
