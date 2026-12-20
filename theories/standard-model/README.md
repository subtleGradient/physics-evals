# standard-model

> **Turn 5.** `theories/status-quo` is retired. This row no longer borrows from it: the modules it answered with are
> copied into its own `modules/` and `observables.d/` (trimmed to the answers this row gives where a module served
> several rows), its fit scripts into `derivations/`, and the row is charged for them. `observables.d/out_of_scope.yaml`
> is now kept by hand. What follows, written when the row was a generated part of the status quo, is kept as history;
> the current scope and tags are in `theory.yaml` and [docs/BLESSED.md](../../docs/BLESSED.md).


The Standard Model of particle physics by itself, as one part of the patchwork that
[status-quo](../status-quo/) is.

## What the theory is

The SU(3) x SU(2) x U(1) quantum field theory in flat spacetime: QED, QCD and the electroweak
theory, with measured inputs (alpha, G_F, the masses of the Z, the top and the leptons, the Rydberg
constant) and one number fitted here, alpha_s at the Z mass. The parameters are declared exactly as
the status quo declares them (copied by `derivations/sync_from_status_quo.py`).

## What is borrowed

Everything. This row has no code of its own: `derivations/sync_from_status_quo.py` (the table `CUT` in it)
takes 21 modules of theories/status-quo with 4 helper files that travel with them, 48 observables in all,
and declares each one `borrows: status-quo`, so every cell of this row is drawn as identical to the status
quo's. The list is generated into `observables.d/borrowed.yaml`, and the table of every module and the parts
that take it is [docs/BLESSED.md](../../docs/BLESSED.md) (formerly docs/PARTS.md). The modules, by pack:

- atomic: `atomic.py` (with `atomic_bethe.py` and `atomic_twoelectron.py`: bound-state QED for one electron, a
  Hylleraas variational calculation with relativistic and radiative corrections for two), `atomic_alkali.py`
  (frozen-core Hartree-Fock for sodium and other one-valence-electron atoms), `atomic_collisions.py` (Franck
  and Hertz), `history_atomic.py` (the Rydberg constant from e, m and h), `zeeman.py` (Lande g factors),
  `xray_lines.py` (K-alpha lines).
- particle: `particle.py` without the total cross section (the running of alpha_s, the R ratio, the W mass
  from alpha, G_F and M_Z, the electron anomaly through five loops, leptonic decay rates, the Gell-Mann-Okubo
  relations, which are a first-order consequence of the approximate flavour symmetry of QCD and not a
  calculation from the Lagrangian) with `muon.py`, `muon_pairs.py`, `z_pole.py`, `weak_decays.py` with
  `four_fermion.py`, `neutrino.py` (which itself declines), `qcd_jets.py`, `qcd_three_jet.py`, `parton_sums.py`,
  `glueballs.py` (three masses quoted from lattice QCD: a lookup).
- radiation: `gamma_rays.py`, `photon_cross_sections.py`.
- electromagnetism: `tabletop.py` and `history_em.py` (the photon, the electron's spin, and classical
  electrodynamics as the limit of QED).
- lorentz: four observables of `lorentz.py` (isotropy of light and of the electron, time dilation, no vacuum
  dispersion), which hold because the Lagrangian is Poincare invariant.
- quantum: `quantum_foundations.py` (the Bell and GHZ tests; a quantum field theory is a quantum theory).

**How to read the count.** Before this session the row had 8 firm passes; on tonight's runs it has about 34.
That jump is nesting and nothing else. The row now includes quantum theory and classical electrodynamics,
which are limits of the Standard Model, so it takes the cells that the rows `quantum-theory` and
`maxwell-electrodynamics` answer correctly, and the new atomic, particle and radiation modules. It is not new
evidence for the Standard Model: no measurement was added on its account, and every one of its answers is
computed by the status quo's code, not by anything in this directory. The counts of the parts cannot be added
either: a cell that `standard-model`, `maxwell-electrodynamics` and `quantum-theory` all answer is one cell of
the status quo, counted once there and once in each part that contains it.

## Out of scope, by pack

This table covers the packs of the first two sessions. For the packs added since (quantum, electromagnetism,
mechanics, radiation, matter, cross) the reasons are in [docs/BLESSED.md](../../docs/BLESSED.md) (formerly docs/PARTS.md), generated from the
same table as `observables.d/out_of_scope.yaml`.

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

## Added in session 3

The status quo gained many additive modules; those that are quantum field theory in flat spacetime, or a limit of it, are borrowed here: the sodium atom in the Hartree-Fock approximation, the weak decays and the Z pole, jets and colour factors, the muon's anomaly with its quoted hadronic input, three glueball masses quoted from lattice QCD (a lookup), the kinematics and the cross section of Compton scattering, pair creation, the table-top classics that need the photon or the electron's spin, the classical-electrodynamics answers (the limit of QED), and the Bell tests (a quantum field theory is a quantum theory; the row quantum-theory is the framework alone). The row therefore now covers the electromagnetism, quantum and radiation packs as well. Declined with reasons: alpha decay and Regge trajectories (row strong-phenomenology), the black body, Brownian motion and sound (statistical mechanics as well: row thermodynamics), and everything that needs gravity. The table of modules and reasons for every part is [docs/BLESSED.md](../../docs/BLESSED.md) (formerly docs/PARTS.md).

This changes what the row's count means. Before tonight it had 8 firm passes; most of the cells below are passes, and all are the status quo's code. They show where the status quo's answers come from, not new evidence.

| eval | strict verdict (2026-12-15, about 20:05 PST, no probes) |
|---|---|
| atomic/sodium-term-values | FAIL, 855854.9 sigma (frozen-core Hartree-Fock, no uncertainty stated; module atomic_alkali, committed 20:07 PST) |
| atomic/sodium-doublets (not counted) | FAIL, 72492.3 sigma |
| atomic/valence-electron-ionization (eval added 20:10 PST) | FAIL, 2320213.2 sigma (the same module) |
| atomic/franck-hertz-1914 | PASS, 0.1 sigma |
| atomic/mercury-lande-g | FAIL, 6069.1 sigma |
| atomic/rydberg-from-e-m-h-1924 | PASS, 0.5 sigma |
| particle/alpha-s-jets | PASS, 2.1 sigma |
| particle/colour-factors | PASS, 0.0 sigma |
| particle/glueball-candidates (not counted) | PASS, 1.0 sigma |
| particle/lepton-universality | PASS, 1.0 sigma |
| particle/muon-anomaly | PASS, 2.6 sigma [approximate] |
| particle/muon-decay-parameters | PASS, 0.8 sigma |
| particle/muon-pair-asymmetry | PASS, 1.7 sigma |
| particle/neutrino-oscillations | declined by the status quo itself: masses and mixings are inputs of the three-neutrino extension of the S… |
| particle/three-jet-energy-sharing (not counted) | FAIL, 11.0 sigma [approximate] |
| particle/three-jet-rate-energy | PASS, 2.1 sigma [approximate] |
| particle/z-pole-tau-polarization | PASS, 2.4 sigma [approximate] |
| electromagnetism/cathode-rays-thomson-1897 | PASS, 1.9 sigma |
| electromagnetism/compton-shift-1923 | PASS, 0.4 sigma |
| electromagnetism/fizeau-drag-1886 | PASS, 0.7 sigma |
| electromagnetism/gyromagnetic-barnett-1915 | PASS, 1.1 sigma |
| electromagnetism/hertz-wave-speed-air (not counted) | PASS, 0.3 sigma |
| electromagnetism/inverse-square-cavendish-1773 (not counted) | PASS, 0.0 sigma |
| electromagnetism/inverse-square-maxwell-1879 | PASS, 0.0 sigma |
| electromagnetism/photoelectric-millikan-1916 | PASS, 0.1 sigma |
| electromagnetism/stellar-aberration-1729 | PASS, 1.1 sigma |
| electromagnetism/stern-gerlach-1922 | PASS, 0.9 sigma |
| electromagnetism/triboelectric-sign-inorganic (not counted) | FAIL, 10.4 sigma |
| electromagnetism/units-ratio-light-speed | PASS, 1.1 sigma |
| quantum/bell-atoms-munich-2016 | PASS, 2.7 sigma [approximate] |
| quantum/bell-photons-innsbruck-1998 | PASS, 1.2 sigma [approximate] |
| quantum/bell-photons-nist-2015 | PASS, 0.6 sigma [approximate] |
| quantum/delayed-choice-single-photon-2006 (not counted) | PASS, 0.5 sigma [approximate] |
| quantum/ghz-four-photons-2003 | PASS, 1.2 sigma [approximate] |
| radiation/compton-cross-section-xcom (not counted) | FAIL, 35.3 sigma [approximate] |
| radiation/compton-edge-hpge | PASS, 0.1 sigma |
| radiation/pair-escape-peaks-hpge | PASS, 0.1 sigma |

The tables further down are from the run with probes made before these packs existed; the next full run replaces them.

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
