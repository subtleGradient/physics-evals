# standard-model

The Standard Model of particle physics by itself, as one part of the patchwork that
[status-quo](../status-quo/) is.

## What the theory is

The SU(3) x SU(2) x U(1) quantum field theory in flat spacetime: QED, QCD and the electroweak
theory, with measured inputs (alpha, G_F, the masses of the Z, the top and the leptons, the Rydberg
constant) and one number fitted here, alpha_s at the Z mass. The parameters are declared exactly as
the status quo declares them (copied by `derivations/sync_from_status_quo.py`).

## What is borrowed

Everything. The modules `atomic.py`, `atomic_bethe.py`, `atomic_twoelectron.py`, `particle.py` and
`lorentz.py` of theories/status-quo are borrowed and declared, so every cell of this row is drawn as
identical to the status quo's.

- particle pack: the running of alpha_s, the R ratio, the W mass from alpha, G_F and M_Z, the electron
  anomaly through five loops, the leptonic decay rates, and the Gell-Mann-Okubo mass relations (a
  first-order consequence of the approximate flavour symmetry of QCD, not a calculation from the Lagrangian).
- atomic pack: bound-state QED for one electron, and a Hylleraas variational calculation with
  relativistic and radiative corrections for two.
- lorentz pack: the four special-relativity cells (isotropy of light and of the electron, time
  dilation, no vacuum dispersion), which hold because the Lagrangian is Poincare invariant.

## Out of scope, by pack

| pack | | reason |
|---|---|---|
| particle | answered, except two | `higgs-mass`: the Higgs mass is a free parameter (the module declines). `total-cross-section-pp`: not computed from the Standard Model; the status quo's answer is a fitted Regge form, see [strong-phenomenology](../strong-phenomenology/) |
| atomic | answered, except two | alpha and the proton-to-electron mass ratio are inputs, not predictions; the row does not implement them |
| lorentz | four of six | free fall and gravitational-wave polarizations need gravity |
| gravity | out of scope | the Standard Model contains no gravity |
| dynamics | out of scope | the same |
| cosmology | out of scope | no gravity, hence no expansion history; no dark matter and no dark energy |
| galaxies | out of scope | no gravity and no dark matter |
| nuclear | out of scope | nuclei are bound states of QCD where it cannot be expanded in its coupling. Lattice QCD reaches the lightest nuclei in principle; nothing of the kind is computed here, and the status quo's nuclear answers are fitted models, see [strong-phenomenology](../strong-phenomenology/) |

## What fails inside its own packs

Atomic pack: one strict pass (the hydrogen fine structure) and one tension; the others are close and
fail strictly at the precision of spectroscopy, because the status quo's atomic module truncates the
QED series (see its notes). That is a limit of the implementation, not of QED.

Particle pack: five of the six answered cells pass strictly, and the Gell-Mann-Okubo relations fail
(first-order symmetry breaking is good to a per cent, the masses are known far better). The pack's
closeness is nevertheless below one half, because `total-cross-section-pp`, which this row declines,
has many data points and carries about half of the pack's weight. The status quo earns that half with a
six-parameter fit.

## Last run

Run with probes, all evals, in the sandbox (`./pe run -t standard-model -q`). Closeness is over the counted evals of a pack, an
unanswered eval counting as zero; a firm pass is a strict PASS that is not flagged as marginal.

| pack | closeness | firm passes / counted evals | strict verdicts, every eval of the pack | status quo, closeness |
|---|---|---|---|---|
| atomic | 76.3% | 0 / 5 | 1 PASS, 1 TENSION, 5 FAIL, 2 unanswered | 76.3% |
| cosmology | 0.0% | 0 / 8 | 16 unanswered | 96.4% |
| dynamics | 0.0% | 0 / 7 | 8 unanswered | 99.9% |
| galaxies | 0.0% | 0 / 3 | 6 unanswered | 86.8% |
| gravity | 0.0% | 0 / 6 | 6 unanswered | 99.9% |
| lorentz | 77.7% | 4 / 6 | 4 PASS, 2 unanswered | 99.8% |
| nuclear | 0.0% | 0 / 5 | 8 unanswered | 61.1% |
| particle | 47.1% | 4 / 8 | 5 PASS, 1 FAIL, 2 unanswered | 96.5% |

Mean closeness over the 8 packs: **25.1%** (status quo: 89.6%). Firm passes on counted evals: 8, of which 0 are not borrowed. Numbers carried: 718 knob bits, 8 declared parameters.
