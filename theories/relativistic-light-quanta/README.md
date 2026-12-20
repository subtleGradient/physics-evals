# relativistic-light-quanta

> **Turn 5.** `theories/status-quo` is retired. This row no longer borrows from it: the modules it answered with are
> copied into its own `modules/` and `observables.d/` (trimmed to the answers this row gives where a module served
> several rows), its fit scripts into `derivations/`, and the row is charged for them. `observables.d/out_of_scope.yaml`
> is now kept by hand. What follows, written when the row was a generated part of the status quo, is kept as history;
> the current scope and tags are in `theory.yaml` and [docs/BLESSED.md](../../docs/BLESSED.md).


A part of the status quo shown as its own row: special relativity plus the light quantum, and
nothing else. It exists to show how much of gamma-ray spectroscopy is kinematics.

**Postulates.** A light quantum has energy hν and momentum hν/c. A particle of mass m has rest energy
mc² and obeys E² = (pc)² + (mc²)². Energy and momentum are conserved. For the pair peaks one more
assumption is adopted and marked as such: electrons and positrons of equal mass are created from and
annihilate into radiation.

**What it answers.** The Compton edge; the escape peaks and the annihilation line; the Compton shift
of 1923; the photoelectric slope of 1916. Every answer is the status quo's own code
(`theories/status-quo/modules/gamma_rays.py`, `tabletop.py`), borrowed and declared, so every cell
is drawn as the status quo's and none counts as something this row adds.

**What it cannot answer.** Anything that needs a rate, a cross section, an atom or a field: it is
out of scope on every other eval, including the Compton cross section and the X-ray lines of its own
pack.

The evals `radiation/compton-edge-hpge` and `radiation/pair-escape-peaks-hpge` name this row under
`selected_for`: it was written knowing it would pass them.
