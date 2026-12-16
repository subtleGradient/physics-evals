# fixer-1: integration fixes, session 3

Started 2026-12-15 20:19 PST. Integration work the eval and theory builders left behind. One section per item.

## 1. standard-model README

The section "What is borrowed" named 5 modules; the generator takes 21 modules and 4 helper files (48 observables),
listed in `theories/standard-model/observables.d/borrowed.yaml`. The section now lists them by pack and says how to
read the count: the row went from 8 to about 34 firm passes because it now contains quantum theory and classical
electrodynamics as limits (nesting), not because of new evidence; every answer is the status quo's code; the counts
of the parts cannot be added.

## 2. Modules of the status quo assigned to parts (table `CUT` in sync_from_status_quo.py)

At 20:19 PST the generator listed one module as not yet assigned.

| module | assigned to | why |
|---|---|---|
| `time_dilation.py` (`cosmo.time_dilation`: evals cosmology/supernova-time-dilation, cosmology/supernova-spectral-aging; added by pk-decisive, committed about 20:20 PST) | `general-relativity` and `lambda-cdm` (through the function `relativity()` both share) | The module's own derivation uses only light on null geodesics of a Robertson-Walker metric: an interval stretches as the wavelength does, whatever the expansion history, the curvature or the fitted numbers. That is general relativity with a homogeneous universe and needs none of Lambda-CDM's six numbers, so the smaller part has it too. It is an exception to general-relativity's pack reason for cosmology ("the matter content and Lambda are inputs"), because nothing fitted enters. |
| `wide_binaries.py` (`binary.internal_acceleration_ratio`: the two uncounted wide-binary evals of the galaxies pack; added by pk-decisive) | `general-relativity` and `lambda-cdm` (also through `relativity()`) | The module is Newton's two-body problem in an external field, where the uniform part of the field cancels from the relative motion; in general relativity that is the strong equivalence principle. No dark matter and no fitted number enter (the module says a smooth halo adds only to the tide, which it does not compute). |

One change to how reasons are generated came with this. A new eval in one of relativity's own packs (gravity,
dynamics, lorentz, cosmology, galaxies) that no taken module answers used to be declined with the default reason, "no
quantum theory of matter", or, in general-relativity's dynamics pack, with the reason written for the one eval about
the push of Lambda on the planets. Both were false for the evals that landed tonight (dynamics/saturn-external-field-quadrupole,
the wide binaries). Those packs now carry no generated reason in lambda-cdm (and none for dynamics, gravity and lorentz in
general-relativity): an unassigned question there shows as a plain abstention and is listed under "not yet assigned" in
docs/PARTS.md until it is assigned. The Lambda reason is now attached to its observable, `orbit.anomalous_acceleration`.

The atomic modules the brief names (`atomic_collisions`, `zeeman`, `atomic_alkali`, `xray_lines`, `history_atomic`) were
already in `standard-model`'s take when I started; `dark_energy` and `relativistic_species` were already in `lambda-cdm`'s.
Spot check after the change (no probes): general-relativity PASS on both supernova time-dilation evals
(0.2 sigma each, borrowed); lambda-cdm's cosmology pack unchanged apart from those two cells.

## 7. 'energy_budget: not addressed' for strong-phenomenology and thermodynamics

The claims block of a part is hand-written in its `theory.yaml`; the generator does not write it. I added the key to
the two manifests by hand and put a guard in the generator: a part that takes neither the gravity nor the cosmology
module and lists nothing unseen must carry `energy_budget: not addressed`, or the generator stops with the names
(it stopped on exactly these two before the edit). general-relativity keeps its empty list without the key: for a
row that answers questions about galaxies, "nothing unseen" is a claim.
