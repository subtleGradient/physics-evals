# fixer-2: integration fixes, session 3 (second pass)

Started 2026-12-15 20:46 PST, after fixer-1 (notes in [fixer-1.md](fixer-1.md)). One section per item of the brief.

## 1. Modules of the status quo assigned to parts (table `CUT` in sync_from_status_quo.py)

At 20:47 PST `tools/pre_run_sync.sh` listed two modules as not yet assigned.

| module | assigned to | why | doubt |
|---|---|---|---|
| `charge_neutrality.py` (`matter.net_charge`: particle/neutrality-of-matter-sf6; pk-limits) | `standard-model` | The module's derivation is the Standard Model's and nobody else's: the hypercharges of one generation of its fields are fixed, up to normalization, by the cancellation of the gauge anomalies, and the electron's mass term fixes the normalization. No other part has these fields. | One of the four conditions the module solves is the mixed anomaly of hypercharge with gravity, and the part says elsewhere that it "contains no gravity". I read that condition as a property of the field content (the sum of the hypercharges vanishes) that is required for the fields to be put consistently in a curved background, not as a calculation with gravity: no field equation of gravity and no value of G enters. A reader who holds that the condition is gravity's would move the module to `NO_SINGLE_PART` (standard-model and general-relativity); the three conditions without gravity leave a one-parameter family of hypercharges, in which the neutron need not be neutral. The module's own caveat (a right-handed neutrino with a Dirac mass only reopens that family) travels with it. |
| `quantum_hall.py` (`hall.plateau_resistance_difference`: electromagnetism/quantum-hall-graphene-gaas-2011; pk-cross) | `standard-model` | I read the module. What it computes is the Chern number of the filled bands of single electrons hopping on a square and on a honeycomb lattice in a magnetic field: the quantum mechanics of the electron with minimal coupling to the field, which is the non-relativistic limit of quantum electrodynamics, the same footing as the atomic and Zeeman modules this part already takes. Not `quantum-theory`: that part is the framework with no Hamiltonian of any system, and the integer comes out of two Hamiltonians. Not `maxwell-electrodynamics`: without a quantum of action the Hall resistance depends on the carrier density and has no steps (that answer is the row `classical-carrier-hall`, which fails); the part now declines with that reason. So it is not "quantum-theory + maxwell" as two parts either: neither half has an electron's wave equation in a field. | The lattice stands for a solid, and this part declines bulk matter elsewhere ("needs statistical mechanics as well"). The reason it is taken here all the same: the answer scored is the integer, which the module computes to be the same for two different lattices, and no thermal average or material constant enters. The two statements the module adopts as postulates (Thouless et al. 1982; Laughlin 1981) are results of quantum mechanics, named in the status quo's manifest as postulated and from memory; the part inherits that status, not "derived". |

Also added: two reasons by observable for `maxwell-electrodynamics` (the Hall steps; the neutrality of matter: "takes the
charge of every particle as an input"), in place of the pack's default, which would have read "no stable atom" on a
question about charge.

Checked without probes at 20:48 PST: standard-model PASS on both (0.5 sigma and 0.1 sigma; both the status quo's
module run again, so these are nesting, not evidence; the neutrality answer is a constant zero, "the cheap pass of a
null").
