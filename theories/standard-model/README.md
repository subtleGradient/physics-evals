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

## Added in the third session

The status quo gained some twenty modules in one night. Those whose calculation is the Standard Model's are
borrowed by the same script (all cells identical to the status quo's):

- `leptons.py`, with `leptons_g2.py` loaded first as the status quo does: muonic Lamb shifts, the muon lifetime
  from the boson masses, tau polarisation, lepton pairs above the Z, the charge radius seen by electrons,
  and the muon's anomalous moment (through `particle.py`, whose muon branch declined in this row until the
  file was loaded). The muon anomaly and most of the muonic Lamb shift are NOT computed: they are the
  literature's Standard-Model values, typed piece by piece into parameters with status `postulated`, which
  this row copies with that word.
- `qcd.py`, with `qcd_tree.py` and `qcd_four_jet.py`: tree-level jets and the colour factors. Glueballs and
  exotic hadrons are declined there (lattice problems; see [lattice-qcd](../lattice-qcd/)).
- `radiation.py`: photons on free electrons, pair creation and annihilation.
- `atomic_xray.py`: K-alpha lines from Dirac orbitals in a statistical potential (a crude ancestor of the
  consensus calculation, flagged approximate).
- the particle side of `quantum_lab.py`: the Compton shift, the photoelectric effect, Stern-Gerlach,
  the Lande factor and Franck-Hertz (photon-electron kinematics and single atoms with the QED spin g-factor).
- `unification_tests.py`: the proton does not decay (baryon number is conserved in perturbation theory).
- the charge assignments: neutrality of matter (`classic_em.py`) and whole-number charges on any isolated
  body (`eras2_quantum.py`). The first is a postulate of the model, and is marked so.

Not taken, and why:

- the rest of `quantum_lab.py` (two slits with electrons, molecule diffraction, the two quantum Hall evals),
  `quantum_foundations.py`, `zenodo_quantum.py` and the collapse question of `outsider_tests.py`: general
  quantum theory or solid-state physics, not a calculation from the Standard Model's Lagrangian. The first
  two of those modules are the row [quantum-theory](../quantum-theory/). The line is a convention (the
  Standard Model is a quantum theory and does not contradict any of these answers); it costs this row the
  two counted quantum Hall evals.
- `radiation_lines.py` (gamma lines of nuclides) and the rest of the nuclear pack: as before.
- `classic_em.py` apart from neutrality, `eras_electromagnetism.py`, `eras_devices.py`, the thermal and
  matter modules: matter in bulk and classical fields, rows
  [classical-electrodynamics](../classical-electrodynamics/) and [thermodynamics](../thermodynamics/).
- everything that needs gravity, including the whole mechanics pack.

## Out of scope, by pack

| pack | | reason |
|---|---|---|
| particle | answered where the status quo computes | `higgs-mass`: the Higgs mass is a free parameter (the module declines), and so are the neutrino parameters. `total-cross-section-pp`: not computed from the Standard Model; the status quo's answer is a fitted Regge form, see [strong-phenomenology](../strong-phenomenology/). Glueballs and exotic hadrons: lattice problems, declined. `tau-mass` and `top-mass` are inputs |
| quantum | seven of twenty-three | the photon, electron and single-atom cells (see the section above); the rest is the general quantum theory or the solid state |
| electromagnetism | two of ten | the neutrality of matter and the ether-drift null; the rest is classical fields and media |
| mechanics, thermal, devices, matter | out of scope | no gravity; matter in bulk is not computed from the Standard Model here |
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

Particle pack (session 3: fifteen answered cells of twenty-three): thirteen pass strictly, the running of the
three-jet rate is in tension, and the Gell-Mann-Okubo relations fail (first-order symmetry breaking is good
to a per cent, the masses are known far better). The pack's closeness is nevertheless near one half, because
`total-cross-section-pp`, which this row declines, has many data points and carries a large share of the
pack's weight. The status quo earns that share with a six-parameter fit. The muon anomaly passes with a
value that is carried from the literature, not computed (status `postulated` on that cell).

Quantum pack: the five borrowed single-particle cells pass except the Lande factors
(`zeeman-lande-g`, not counted: one Russell-Saunders term per level against measurements good to parts in
a million). The X-ray lines (atomic pack) fail strictly: a statistical potential is good to a few per cent.

## Last run

Session 3, all evals, in the sandbox, without probes (`./pe run -t standard-model --no-probes`); the table is printed by
`python3 theories/general-relativity/derivations/last_run_table.py standard-model` from the cells in `results/`, and the
board is the authority where the two differ. Closeness is over the counted evals of a pack, an unanswered eval
counting as zero. A pack with fewer than three counted evals is a preview and enters no mean. The last column
checks the claim of this row: every cell it answers has the chi-squared of the status quo's cell.

| pack | closeness | strict passes / counted evals | strict verdicts, every eval of the pack | status quo, closeness | answered cells equal to the status quo's |
|---|---|---|---|---|---|
| atomic | 66.8% | 0 / 6 | 2 PASS, 2 TENSION, 7 FAIL, 2 unanswered | 66.8% | 11 of 11 |
| cosmology | 0.0% | 0 / 9 | 19 unanswered | 96.2% | 0 of 0 |
| cross | preview | 0 / 0 | 1 unanswered | preview | 0 of 0 |
| devices | preview | 0 / 0 | 4 unanswered | preview | 0 of 0 |
| dynamics | 0.0% | 0 / 7 | 11 unanswered | 99.8% | 0 of 0 |
| electromagnetism | 5.0% | 1 / 7 | 2 PASS, 8 unanswered | 65.8% | 2 of 2 |
| galaxies | 0.0% | 0 / 3 | 10 unanswered | 86.8% | 0 of 0 |
| gravity | 0.0% | 0 / 6 | 7 unanswered | 99.9% | 0 of 0 |
| lorentz | 78.5% | 5 / 7 | 5 PASS, 2 unanswered | 99.8% | 5 of 5 |
| matter | preview | 0 / 2 | 8 unanswered | preview | 0 of 0 |
| mechanics | 0.0% | 0 / 3 | 8 unanswered | 99.5% | 0 of 0 |
| nuclear | 0.1% | 1 / 7 | 1 PASS, 10 unanswered | 60.0% | 1 of 1 |
| particle | 53.8% | 9 / 18 | 13 PASS, 1 TENSION, 1 FAIL, 8 unanswered | 89.7% | 15 of 15 |
| quantum | 45.5% | 4 / 9 | 5 PASS, 2 FAIL, 16 unanswered | 98.2% | 7 of 7 |
| thermal | preview | 0 / 2 | 6 unanswered | preview | 0 of 0 |

Mean closeness over the 11 counted packs: **22.7%** (status quo: 87.5%). Strict passes on counted evals of counted packs: 20.
