Board built at commit `a96bb25436617406227f73ea0ca88a3abad7b2c9`, 2026-12-21T11:30:42-0500; results/ as on disk (other rows: their last run).

| official, within own scope | aylott | quantum-theory |
|---|---:|---:|
| claimed packs | quantum | quantum |
| counted evals in scope | 7 | 7 |
| firm pass | 3 | 6 |
| of them its own | 0 | 0 |
| neither | 1 | 1 |
| FAIL | 0 | 0 |
| TODO | 3 | 0 |
| gap | 0 | 0 |
| not run | 0 | 0 |
| pass share | 0.429 | 0.857 |
| own share | 0 | 0 |
| fail share | 0 | 0 |
| description, bits | 75,682 | 54,976 |
| knob bits | 2 | 39.9 |
| adds (distinct firm pass) | 0 | 0 |
| = blessed answers | 2 | 0 |

| ThingBadness (lower is better) | aylott | quantum-theory | method |
|---|---:|---:|---|
| prediction_error.fails | 0 evals | 0 evals | strict FAIL in scope (harness verdict) |
| prediction_error.neither | 1 evals | 1 evals | marginal PASS, TENSION, PARTIAL, ERROR in scope |
| prediction_error.one_minus_mean_closeness | 0.0562 share | 0.0422 share | 1 - mean closeness over answered cells in scope |
| coverage_gaps.todo | 3 evals | 0 evals | abstentions starting 'todo:' |
| coverage_gaps.gap | 0 evals | 0 evals | other abstentions in claimed packs |
| coverage_gaps.not_run | 0 evals | 0 evals | no result / library missing |
| description_burden | 75,682 bits | 54,976 bits | harness/complexity.py description length of the staged row |
| unexplained_information.knob_bits | 2 bits | 39.9 bits | charged literals + declared parameters + declared charges |
| unexplained_information.carries_answer_cells | 0 cells | 0 cells | harness answer scan |
| unexplained_information.matches_measurement_cells | 0 cells | 0 cells | harness flag |
| freedom_to_fit.runtime_fit_rank | 9 numbers | 9 numbers | fit-rank probe, summed over counted scored cells |
| freedom_to_fit.fits_many_numbers_cells | 1 cells | 1 cells | probe ceiling reached |
| freedom_to_fit.declared_parameters | — | — | theory.yaml parameters |
| freedom_to_fit.declared_charge_bits | 2 bits | 0 bits | theory.yaml charges (declared data-driven choices) |
| fragility | 0 flags | 0 flags | rough-response/nondeterministic/discontinuous/order-dependent/lookup-like |
| cannot_fail_cells | 2 cells | 7 cells | cells with a flag that makes a pass not its own |
| computational_burden | 0.39 s | 2.65 s | seconds inside the theory, counted evals |
| imported | 0 share | 0 share | borrowed share of code bits |
| bits_per_firm_pass | 25227 bits/pass | 9163 bits/pass | derived: description bits / firm passes in scope |
| bits_per_own_firm_pass | — | — | derived: description bits / own firm passes (null when no own pass) |
| unique_machinery | — | — | unmeasured: needs per-eval code attribution |
| unused_machinery | — | — | unmeasured: needs ablation runs |
| transfer_cost | — | — | unmeasured: needs a frozen core and an omitted eval |
| inconsistency | — | — | unmeasured by this script: see row-specific checks |
| physical_assumptions | — | — | manual: count postulates from README/theory.yaml |
| unsupported_claims | — | — | manual: claims block vs proofs/checks |

### aylott: own staged files (joint 75168 bits; harness adds command, SDK, parameters, charges)

| file | alone, bits | leave-out saving, bits | opaque bits | theorems |
|---|---:|---:|---:|---:|
| Aylott/Bell.lean | 30560 | 25760 | — | 0 |
| Aylott/Medium.lean | 20032 | 16096 | — | 0 |
| Aylott/Balance.lean | 14672 | 11968 | — | 12 |
| Aylott/Apparatus.lean | 8096 | 5440 | — | 0 |
| Aylott/Laws.lean | 7664 | 5120 | — | 15 |
| Main.lean | 4608 | 3008 | — | 0 |
| lakefile.toml | 1024 | 576 | — | — |
| lake-manifest.json | 912 | 576 | — | — |
| lean-toolchain | — | — | 344 | — |
| group **proofs** (Aylott/Balance.lean, Aylott/Laws.lean) | | 18112 | | |

### aylott v0.2.1: cells in scope

| eval | state | verdict | closeness | χ²/dof | σ | fit-rank | flags |
|---|---|---|---:|---:|---:|---:|---|
| quantum/bell-atoms-munich-2016 | rest | PASS (marginal) | 0.882 | 2.64 | 2.71 | 4 | insensitive |
| quantum/bell-photons-innsbruck-1998 | firm | PASS | 0.961 | 1.12 | 1.23 | 5 | fits-many-numbers |
| quantum/bell-photons-nist-2015 | firm | PASS | 0.99 | 1.1 | 1.05 | — |  |
| quantum/collapse-radiation-gran-sasso | todo | ABSTAIN | 0 | — | — | — |  |
| quantum/contextuality-ions-2009 | todo | ABSTAIN | 0 | — | — | — |  |
| quantum/ghz-four-photons-2003 | firm | PASS | 0.943 | 1.54 | 1.24 | — |  |
| quantum/multipath-interference-2017 | todo | ABSTAIN | 0 | — | — | — |  |

### quantum-theory: own staged files (joint 54976 bits; harness adds command, SDK, parameters, charges)

| file | alone, bits | leave-out saving, bits | opaque bits | theorems |
|---|---:|---:|---:|---:|
| modules/quantum_foundations.py | 30528 | 26872 | — | — |
| modules/out_of_scope.py | 16808 | 15648 | — | — |
| modules/photon_counting.py | 10744 | 7808 | — | — |
| modules/collapse_radiation.py | 1072 | 448 | — | — |
| main.py | 808 | 384 | — | — |

### quantum-theory v0.1: cells in scope

| eval | state | verdict | closeness | χ²/dof | σ | fit-rank | flags |
|---|---|---|---:|---:|---:|---:|---|
| quantum/bell-atoms-munich-2016 | rest | PASS (marginal) | 0.882 | 2.64 | 2.71 | 4 | insensitive, approximate |
| quantum/bell-photons-innsbruck-1998 | firm | PASS | 0.961 | 1.12 | 1.24 | 5 | fits-many-numbers, approximate |
| quantum/bell-photons-nist-2015 | firm | PASS | 1 | 0.405 | 0.637 | — | approximate |
| quantum/collapse-radiation-gran-sasso | firm | PASS | 0.919 | 4.53 | 2.13 | — | insensitive |
| quantum/contextuality-ions-2009 | firm | PASS | 1 | 0.04 | 0.2 | — | approximate |
| quantum/ghz-four-photons-2003 | firm | PASS | 0.943 | 1.54 | 1.24 | — | approximate |
| quantum/multipath-interference-2017 | firm | PASS | 1 | 0.513 | 0.168 | — | insensitive |
