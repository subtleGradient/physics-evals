Board built at commit `cc0d049fb231ba74f60929ddc1608f7162c013f2`, 2026-12-20T21:14:12-0500; results/ as on disk (other rows: their last run).

| official, within own scope | aylott | quantum-theory | _golf_ablate_aylott_noproofs | asymmetric-tensor | _golf_ablate_at_noupstream |
|---|---:|---:|---:|---:|---:|
| claimed packs | quantum | quantum | quantum | atomic, cosmology, dynamics, galaxies, gravity, lorentz, nuclear, particle | atomic, cosmology, dynamics, galaxies, gravity, lorentz, nuclear, particle |
| counted evals in scope | 7 | 7 | 7 | 82 | 82 |
| firm pass | 3 | 6 | 3 | 16 | 16 |
| of them its own | 0 | 0 | 1 | 1 | 1 |
| neither | 1 | 1 | 1 | 3 | 3 |
| FAIL | 0 | 0 | 0 | 8 | 8 |
| TODO | 0 | 0 | 0 | 1 | 1 |
| gap | 3 | 0 | 3 | 54 | 54 |
| not run | 0 | 0 | 0 | 0 | 0 |
| pass share | 0.429 | 0.857 | 0.429 | 0.195 | 0.195 |
| own share | 0 | 0 | 0.143 | 0.0122 | 0.0122 |
| fail share | 0 | 0 | 0 | 0.0976 | 0.0976 |
| description, bits | 75,938 | 54,976 | 57,698 | 2,632,244 | 79,036 |
| knob bits | 2 | 39.9 | 2 | 312,667 | 126 |
| adds (distinct firm pass) | 0 | 0 | 0 | 0 | 0 |
| = blessed answers | 2 | 0 | 2 | 4 | 4 |

| ThingBadness (lower is better) | aylott | quantum-theory | _golf_ablate_aylott_noproofs | asymmetric-tensor | _golf_ablate_at_noupstream | method |
|---|---:|---:|---:|---:|---:|---|
| prediction_error.fails | 0 evals | 0 evals | 0 evals | 8 evals | 8 evals | strict FAIL in scope (harness verdict) |
| prediction_error.neither | 1 evals | 1 evals | 1 evals | 3 evals | 3 evals | marginal PASS, TENSION, PARTIAL, ERROR in scope |
| prediction_error.one_minus_mean_closeness | 0.0562 share | 0.0422 share | 0.0562 share | 0.146 share | 0.146 share | 1 - mean closeness over answered cells in scope |
| coverage_gaps.todo | 0 evals | 0 evals | 0 evals | 1 evals | 1 evals | abstentions starting 'todo:' |
| coverage_gaps.gap | 3 evals | 0 evals | 3 evals | 54 evals | 54 evals | other abstentions in claimed packs |
| coverage_gaps.not_run | 0 evals | 0 evals | 0 evals | 0 evals | 0 evals | no result / library missing |
| description_burden | 75,938 bits | 54,976 bits | 57,698 bits | 2,632,244 bits | 79,036 bits | harness/complexity.py description length of the staged row |
| unexplained_information.knob_bits | 2 bits | 39.9 bits | 2 bits | 312,667 bits | 126 bits | charged literals + declared parameters + declared charges |
| unexplained_information.carries_answer_cells | 0 cells | 0 cells | 0 cells | 3 cells | 0 cells | harness answer scan |
| unexplained_information.matches_measurement_cells | 0 cells | 0 cells | 0 cells | 0 cells | 0 cells | harness flag |
| freedom_to_fit.runtime_fit_rank | 9 numbers | 8 numbers | 9 numbers | 0 numbers | 0 numbers | fit-rank probe, summed over counted scored cells |
| freedom_to_fit.fits_many_numbers_cells | 1 cells | 1 cells | 1 cells | 0 cells | 0 cells | probe ceiling reached |
| freedom_to_fit.declared_parameters | — | — | — | — | — | theory.yaml parameters |
| freedom_to_fit.declared_charge_bits | 2 bits | 0 bits | 2 bits | 0 bits | 0 bits | theory.yaml charges (declared data-driven choices) |
| fragility | 0 flags | 0 flags | 0 flags | 0 flags | 0 flags | rough-response/nondeterministic/discontinuous/order-dependent/lookup-like |
| cannot_fail_cells | 2 cells | 7 cells | 2 cells | 13 cells | 10 cells | cells with a flag that makes a pass not its own |
| computational_burden | 0.42 s | 6.31 s | 0.39 s | 1.12 s | 0.64 s | seconds inside the theory, counted evals |
| imported | 0 share | 0 share | 0 share | 0 share | 0 share | borrowed share of code bits |
| bits_per_firm_pass | 25313 bits/pass | 9163 bits/pass | 19233 bits/pass | 164515 bits/pass | 4940 bits/pass | derived: description bits / firm passes in scope |
| bits_per_own_firm_pass | — | — | 57698 bits/pass | 2632244 bits/pass | 79036 bits/pass | derived: description bits / own firm passes (null when no own pass) |
| unique_machinery | — | — | — | — | — | unmeasured: needs per-eval code attribution |
| unused_machinery | — | — | — | — | — | unmeasured: needs ablation runs |
| transfer_cost | — | — | — | — | — | unmeasured: needs a frozen core and an omitted eval |
| inconsistency | — | — | — | — | — | unmeasured by this script: see row-specific checks |
| physical_assumptions | — | — | — | — | — | manual: count postulates from README/theory.yaml |
| unsupported_claims | — | — | — | — | — | manual: claims block vs proofs/checks |

### aylott: own staged files (joint 75424 bits; harness adds command, SDK, parameters, charges)

| file | alone, bits | leave-out saving, bits | opaque bits | theorems |
|---|---:|---:|---:|---:|
| Aylott/Bell.lean | 30848 | 26016 | — | 0 |
| Aylott/Medium.lean | 20032 | 16096 | — | 0 |
| Aylott/Balance.lean | 14672 | 12032 | — | 12 |
| Aylott/Apparatus.lean | 8096 | 5376 | — | 0 |
| Aylott/Laws.lean | 7664 | 5120 | — | 15 |
| Main.lean | 4608 | 2976 | — | 0 |
| lake-manifest.json | 912 | 608 | — | — |
| lakefile.toml | 1024 | 576 | — | — |
| lean-toolchain | — | — | 344 | — |
| group **proofs** (Aylott/Balance.lean, Aylott/Laws.lean) | | 18080 | | |

### aylott v0.2: cells in scope

| eval | state | verdict | closeness | χ²/dof | σ | fit-rank | flags |
|---|---|---|---:|---:|---:|---:|---|
| quantum/bell-atoms-munich-2016 | rest | PASS (marginal) | 0.882 | 2.64 | 2.71 | 4 | insensitive |
| quantum/bell-photons-innsbruck-1998 | firm | PASS | 0.961 | 1.12 | 1.23 | 5 | fits-many-numbers |
| quantum/bell-photons-nist-2015 | firm | PASS | 0.99 | 1.1 | 1.05 | — |  |
| quantum/collapse-radiation-gran-sasso | gap | ABSTAIN | 0 | — | — | — |  |
| quantum/contextuality-ions-2009 | gap | ABSTAIN | 0 | — | — | — |  |
| quantum/ghz-four-photons-2003 | firm | PASS | 0.943 | 1.54 | 1.24 | — |  |
| quantum/multipath-interference-2017 | gap | ABSTAIN | 0 | — | — | — |  |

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
| quantum/bell-atoms-munich-2016 | rest | PASS (marginal) | 0.882 | 2.64 | 2.71 | 3 | insensitive, approximate |
| quantum/bell-photons-innsbruck-1998 | firm | PASS | 0.961 | 1.12 | 1.24 | 5 | fits-many-numbers, approximate |
| quantum/bell-photons-nist-2015 | firm | PASS | 1 | 0.405 | 0.637 | — | approximate |
| quantum/collapse-radiation-gran-sasso | firm | PASS | 0.919 | 4.53 | 2.13 | — | insensitive |
| quantum/contextuality-ions-2009 | firm | PASS | 1 | 0.04 | 0.2 | — | approximate |
| quantum/ghz-four-photons-2003 | firm | PASS | 0.943 | 1.54 | 1.24 | — | approximate |
| quantum/multipath-interference-2017 | firm | PASS | 1 | 0.513 | 0.168 | — | insensitive |

### _golf_ablate_aylott_noproofs: own staged files (joint 57248 bits; harness adds command, SDK, parameters, charges)

| file | alone, bits | leave-out saving, bits | opaque bits | theorems |
|---|---:|---:|---:|---:|
| Aylott/Bell.lean | 30848 | 25952 | — | 0 |
| Aylott/Medium.lean | 20032 | 16512 | — | 0 |
| Aylott/Apparatus.lean | 8096 | 5376 | — | 0 |
| Main.lean | 4520 | 2944 | — | 0 |
| lakefile.toml | 1024 | 672 | — | — |
| lake-manifest.json | 912 | 640 | — | — |
| lean-toolchain | — | — | 344 | — |

### _golf_ablate_aylott_noproofs v0.2: cells in scope

| eval | state | verdict | closeness | χ²/dof | σ | fit-rank | flags |
|---|---|---|---:|---:|---:|---:|---|
| quantum/bell-atoms-munich-2016 | rest | PASS (marginal) | 0.882 | 2.64 | 2.71 | 4 | insensitive |
| quantum/bell-photons-innsbruck-1998 | firm | PASS | 0.961 | 1.12 | 1.23 | 5 | fits-many-numbers |
| quantum/bell-photons-nist-2015 | firm | PASS | 0.99 | 1.1 | 1.05 | — |  |
| quantum/collapse-radiation-gran-sasso | gap | ABSTAIN | 0 | — | — | — |  |
| quantum/contextuality-ions-2009 | gap | ABSTAIN | 0 | — | — | — |  |
| quantum/ghz-four-photons-2003 | firm | PASS | 0.943 | 1.54 | 1.24 | — |  |
| quantum/multipath-interference-2017 | gap | ABSTAIN | 0 | — | — | — |  |

### asymmetric-tensor: own staged files (joint 2377760 bits; harness adds command, SDK, parameters, charges)

| file | alone, bits | leave-out saving, bits | opaque bits | theorems |
|---|---:|---:|---:|---:|
| upstream/issues.json | 1891136 | 1826624 | — | — |
| upstream/prs.json | 474880 | 410272 | — | — |
| upstream/tom-fixes.tex | — | — | 203808 | — |
| upstream/commits.txt | 61088 | 50592 | — | — |
| modules/galaxies.py | 7784 | 4928 | — | — |
| modules/dynamics.py | 7296 | 3872 | — | — |
| modules/atomic.py | 4904 | 3008 | — | — |
| modules/cosmology.py | 3648 | 1984 | — | — |
| modules/lorentz.py | 3104 | 1792 | — | — |
| modules/particle.py | 3728 | 1568 | — | — |
| modules/gravity.py | 3016 | 1408 | — | — |
| modules/nuclear.py | 2904 | 1152 | — | — |
| main.py | 808 | 128 | — | — |
| upstream/commit-comments.json | 176 | -256 | — | — |
| group **upstream-notes** (upstream/commit-comments.json, upstream/commits.txt, upstream/issues.json, upstream/prs.json) | | 2349000 | | |

### asymmetric-tensor v0.2: cells in scope

| eval | state | verdict | closeness | χ²/dof | σ | fit-rank | flags |
|---|---|---|---:|---:|---:|---:|---|
| atomic/fine-structure-constant | gap | ABSTAIN | 0 | — | — | — |  |
| atomic/franck-hertz-1914 | gap | ABSTAIN | 0 | — | — | — |  |
| atomic/helium-ionization | fail | FAIL | 0.42 | 53,469,120,884 | 231,234 | — |  |
| atomic/heliumlike-term-values | gap | ABSTAIN | 0 | — | — | — |  |
| atomic/hydrogen-levels | fail | FAIL | 0.312 | 71,785,767,090,437,824,512 | 44,025,171,339 | — | insensitive |
| atomic/muonic-hydrogen-lamb-shift | gap | ABSTAIN | 0 | — | — | — |  |
| atomic/proton-electron-mass-ratio | gap | ABSTAIN | 0 | — | — | — |  |
| atomic/rydberg-from-e-m-h-1924 | gap | ABSTAIN | 0 | — | — | — |  |
| atomic/sodium-term-values | gap | ABSTAIN | 0 | — | — | — |  |
| atomic/valence-electron-ionization | gap | ABSTAIN | 0 | — | — | — |  |
| cosmology/cmb-acoustic-peak-heights | gap | ABSTAIN | 0 | — | — | — |  |
| cosmology/cmb-spectrum-firas | gap | ABSTAIN | 0 | — | — | — |  |
| cosmology/cmb-temperature | gap | ABSTAIN | 0 | — | — | — |  |
| cosmology/cosmic-chronometers | firm | PASS | 0.86 | 1.04 | 0.822 | — |  |
| cosmology/des-dovekie-nodes | rest | TENSION (marginal) | 0.951 | 2.39 | 3.43 | — |  |
| cosmology/desi-dr2-bao | fail | FAIL | 0.651 | 58.3 | 25.4 | — |  |
| cosmology/pantheonplus-nodes | fail | FAIL (marginal) | 0.923 | 3.69 | 5.35 | — | in-sample |
| cosmology/planck2018-acoustic-scale | gap | ABSTAIN | 0 | — | — | — |  |
| cosmology/planck2018-primordial | gap | ABSTAIN | 0 | — | — | — |  |
| cosmology/shoes-distance-ladder | firm | PASS | 0.964 | 1.4 | 1.2 | — | in-sample |
| cosmology/supernova-spectral-aging | gap | ABSTAIN | 0 | — | — | — |  |
| cosmology/supernova-time-dilation | gap | ABSTAIN | 0 | — | — | — |  |
| dynamics/binary-pulsar-orbital-decay | todo | ABSTAIN | 0 | — | — | — |  |
| dynamics/double-pulsar-post-keplerian | gap | ABSTAIN | 0 | — | — | — |  |
| dynamics/g-dot | gap | ABSTAIN | 0 | — | — | — |  |
| dynamics/gw-graviton-mass | gap | ABSTAIN | 0 | — | — | — |  |
| dynamics/gw170817-speed | firm | PASS | 0.996 | 1.27 | 1.13 | — | insensitive |
| dynamics/gw250114-ringdown | gap | ABSTAIN | 0 | — | — | — |  |
| dynamics/llr-nordtvedt | gap | ABSTAIN | 0 | — | — | — |  |
| dynamics/preferred-frame-gravity | gap | ABSTAIN | 0 | — | — | — |  |
| dynamics/pulsar-white-dwarf-orbital-decay | gap | ABSTAIN | 0 | — | — | — |  |
| dynamics/saturn-external-field-quadrupole | gap | ABSTAIN | 0 | — | — | — |  |
| dynamics/solar-system-extra-acceleration | firm | PASS | 1 | 0 | 0 | — | insensitive |
| galaxies/bullet-cluster-2006 | gap | ABSTAIN | 0 | — | — | — |  |
| galaxies/kids-lensing-rar | rest | TENSION (marginal) | 0.789 | 2.07 | 3.42 | — |  |
| galaxies/kmos3d-peak-speed | fail | FAIL | 0.55 | 8.75 | 25.5 | — |  |
| galaxies/slacs-light-vs-matter | firm | PASS | 1 | 0.399 | 0.19 | — |  |
| galaxies/sparc-rotation-curves | fail | FAIL | 0.858 | 18.7 | 200 | — |  |
| gravity/black-hole-shadows | firm | PASS | 1 | 0.605 | 0.604 | — | implied |
| gravity/cassini-shapiro-delay | firm | PASS | 1 | 0.461 | 0.679 | — | implied |
| gravity/gravitational-redshift | firm | PASS | 0.999 | 0.352 | 0.269 | — |  |
| gravity/gyroscope-precession | rest | PARTIAL | 0.848 | 0.0716 | 0.0867 | — | implied |
| gravity/mercury-perihelion | firm | PASS | 1 | 0.0218 | 0.148 | — | carries-answer |
| gravity/short-range-inverse-square | gap | ABSTAIN | 0 | — | — | — |  |
| gravity/solar-light-deflection | firm | PASS | 0.997 | 0.82 | 0.771 | — | carries-answer |
| lorentz/electron-isotropy | gap | ABSTAIN | 0 | — | — | — |  |
| lorentz/fine-structure-drift | gap | ABSTAIN | 0 | — | — | — |  |
| lorentz/free-fall-universality | firm | PASS | 1 | 0.218 | 0.146 | — | asserted-null |
| lorentz/gw-polarization | firm | PASS | 1 | 0 | 0 | — |  |
| lorentz/light-speed-isotropy | firm | PASS | 0.995 | 0.625 | 0.461 | — | asserted-null |
| lorentz/time-dilation-ives-stilwell | firm | PASS | 1 | 0.411 | 0.641 | — |  |
| lorentz/vacuum-dispersion-grb | firm | PASS | 0.998 | 0.698 | 0.394 | — | insensitive |
| lorentz/vacuum-dispersion-lhaaso | firm | PASS | 1 | 0.00287 | 0.0036 | — | insensitive |
| nuclear/ame2020-binding-energies | gap | ABSTAIN | 0 | — | — | — |  |
| nuclear/charge-radii | gap | ABSTAIN | 0 | — | — | — |  |
| nuclear/excitation-energies | gap | ABSTAIN | 0 | — | — | — |  |
| nuclear/light-nuclei-binding | gap | ABSTAIN | 0 | — | — | — |  |
| nuclear/np-total-cross-section | gap | ABSTAIN | 0 | — | — | — |  |
| particle/alpha-s-jets | gap | ABSTAIN | 0 | — | — | — |  |
| particle/alpha-s-running | gap | ABSTAIN | 0 | — | — | — |  |
| particle/colour-factors | gap | ABSTAIN | 0 | — | — | — |  |
| particle/electron-anomaly | fail | FAIL | 0.335 | 6,531,655,522,691 | 2,555,710 | — |  |
| particle/gauge-coupling-unification | gap | ABSTAIN | 0 | — | — | — |  |
| particle/hadron-mass-relations | gap | ABSTAIN | 0 | — | — | — |  |
| particle/higgs-mass | fail | FAIL | 0.613 | 336 | 18.3 | — | carries-answer |
| particle/lepton-universality | gap | ABSTAIN | 0 | — | — | — |  |
| particle/leptonic-decay-rates | gap | ABSTAIN | 0 | — | — | — |  |
| particle/muon-anomaly | gap | ABSTAIN | 0 | — | — | — |  |
| particle/muon-decay-parameters | gap | ABSTAIN | 0 | — | — | — |  |
| particle/muon-pair-asymmetry | gap | ABSTAIN | 0 | — | — | — |  |
| particle/neutrality-of-matter-sf6 | gap | ABSTAIN | 0 | — | — | — |  |
| particle/neutrino-oscillations | gap | ABSTAIN | 0 | — | — | — |  |
| particle/parton-sums | gap | ABSTAIN | 0 | — | — | — |  |
| particle/proton-decay-superkamiokande | gap | ABSTAIN | 0 | — | — | — |  |
| particle/r-ratio-continuum | gap | ABSTAIN | 0 | — | — | — |  |
| particle/regge-trajectories | gap | ABSTAIN | 0 | — | — | — |  |
| particle/tau-mass | gap | ABSTAIN | 0 | — | — | — |  |
| particle/three-jet-rate-energy | gap | ABSTAIN | 0 | — | — | — |  |
| particle/top-mass | gap | ABSTAIN | 0 | — | — | — |  |
| particle/total-cross-section-pp | gap | ABSTAIN | 0 | — | — | — |  |
| particle/w-mass | gap | ABSTAIN | 0 | — | — | — |  |
| particle/z-pole-tau-polarization | gap | ABSTAIN | 0 | — | — | — |  |

### _golf_ablate_at_noupstream: own staged files (joint 28760 bits; harness adds command, SDK, parameters, charges)

| file | alone, bits | leave-out saving, bits | opaque bits | theorems |
|---|---:|---:|---:|---:|
| modules/galaxies.py | 7784 | 6040 | — | — |
| modules/dynamics.py | 7296 | 5336 | — | — |
| modules/atomic.py | 4904 | 3408 | — | — |
| modules/cosmology.py | 3648 | 2440 | — | — |
| modules/particle.py | 3728 | 2280 | — | — |
| modules/lorentz.py | 3104 | 2072 | — | — |
| modules/gravity.py | 3016 | 2040 | — | — |
| modules/nuclear.py | 2904 | 1976 | — | — |
| main.py | 808 | 352 | — | — |

### _golf_ablate_at_noupstream v0.2: cells in scope

| eval | state | verdict | closeness | χ²/dof | σ | fit-rank | flags |
|---|---|---|---:|---:|---:|---:|---|
| atomic/fine-structure-constant | gap | ABSTAIN | 0 | — | — | — |  |
| atomic/franck-hertz-1914 | gap | ABSTAIN | 0 | — | — | — |  |
| atomic/helium-ionization | fail | FAIL | 0.42 | 53,469,120,884 | 231,234 | — |  |
| atomic/heliumlike-term-values | gap | ABSTAIN | 0 | — | — | — |  |
| atomic/hydrogen-levels | fail | FAIL | 0.312 | 71,785,767,090,437,824,512 | 44,025,171,339 | — | insensitive |
| atomic/muonic-hydrogen-lamb-shift | gap | ABSTAIN | 0 | — | — | — |  |
| atomic/proton-electron-mass-ratio | gap | ABSTAIN | 0 | — | — | — |  |
| atomic/rydberg-from-e-m-h-1924 | gap | ABSTAIN | 0 | — | — | — |  |
| atomic/sodium-term-values | gap | ABSTAIN | 0 | — | — | — |  |
| atomic/valence-electron-ionization | gap | ABSTAIN | 0 | — | — | — |  |
| cosmology/cmb-acoustic-peak-heights | gap | ABSTAIN | 0 | — | — | — |  |
| cosmology/cmb-spectrum-firas | gap | ABSTAIN | 0 | — | — | — |  |
| cosmology/cmb-temperature | gap | ABSTAIN | 0 | — | — | — |  |
| cosmology/cosmic-chronometers | firm | PASS | 0.86 | 1.04 | 0.822 | — |  |
| cosmology/des-dovekie-nodes | rest | TENSION (marginal) | 0.951 | 2.39 | 3.43 | — |  |
| cosmology/desi-dr2-bao | fail | FAIL | 0.651 | 58.3 | 25.4 | — |  |
| cosmology/pantheonplus-nodes | fail | FAIL (marginal) | 0.923 | 3.69 | 5.35 | — | in-sample |
| cosmology/planck2018-acoustic-scale | gap | ABSTAIN | 0 | — | — | — |  |
| cosmology/planck2018-primordial | gap | ABSTAIN | 0 | — | — | — |  |
| cosmology/shoes-distance-ladder | firm | PASS | 0.964 | 1.4 | 1.2 | — | in-sample |
| cosmology/supernova-spectral-aging | gap | ABSTAIN | 0 | — | — | — |  |
| cosmology/supernova-time-dilation | gap | ABSTAIN | 0 | — | — | — |  |
| dynamics/binary-pulsar-orbital-decay | todo | ABSTAIN | 0 | — | — | — |  |
| dynamics/double-pulsar-post-keplerian | gap | ABSTAIN | 0 | — | — | — |  |
| dynamics/g-dot | gap | ABSTAIN | 0 | — | — | — |  |
| dynamics/gw-graviton-mass | gap | ABSTAIN | 0 | — | — | — |  |
| dynamics/gw170817-speed | firm | PASS | 0.996 | 1.27 | 1.13 | — | insensitive |
| dynamics/gw250114-ringdown | gap | ABSTAIN | 0 | — | — | — |  |
| dynamics/llr-nordtvedt | gap | ABSTAIN | 0 | — | — | — |  |
| dynamics/preferred-frame-gravity | gap | ABSTAIN | 0 | — | — | — |  |
| dynamics/pulsar-white-dwarf-orbital-decay | gap | ABSTAIN | 0 | — | — | — |  |
| dynamics/saturn-external-field-quadrupole | gap | ABSTAIN | 0 | — | — | — |  |
| dynamics/solar-system-extra-acceleration | firm | PASS | 1 | 0 | 0 | — | insensitive |
| galaxies/bullet-cluster-2006 | gap | ABSTAIN | 0 | — | — | — |  |
| galaxies/kids-lensing-rar | rest | TENSION (marginal) | 0.789 | 2.07 | 3.42 | — |  |
| galaxies/kmos3d-peak-speed | fail | FAIL | 0.55 | 8.75 | 25.5 | — |  |
| galaxies/slacs-light-vs-matter | firm | PASS | 1 | 0.399 | 0.19 | — |  |
| galaxies/sparc-rotation-curves | fail | FAIL | 0.858 | 18.7 | 200 | — |  |
| gravity/black-hole-shadows | firm | PASS | 1 | 0.605 | 0.604 | — | implied |
| gravity/cassini-shapiro-delay | firm | PASS | 1 | 0.461 | 0.679 | — | implied |
| gravity/gravitational-redshift | firm | PASS | 0.999 | 0.352 | 0.269 | — |  |
| gravity/gyroscope-precession | rest | PARTIAL | 0.848 | 0.0716 | 0.0867 | — | implied |
| gravity/mercury-perihelion | firm | PASS | 1 | 0.0218 | 0.148 | — |  |
| gravity/short-range-inverse-square | gap | ABSTAIN | 0 | — | — | — |  |
| gravity/solar-light-deflection | firm | PASS | 0.997 | 0.82 | 0.771 | — |  |
| lorentz/electron-isotropy | gap | ABSTAIN | 0 | — | — | — |  |
| lorentz/fine-structure-drift | gap | ABSTAIN | 0 | — | — | — |  |
| lorentz/free-fall-universality | firm | PASS | 1 | 0.218 | 0.146 | — | asserted-null |
| lorentz/gw-polarization | firm | PASS | 1 | 0 | 0 | — |  |
| lorentz/light-speed-isotropy | firm | PASS | 0.995 | 0.625 | 0.461 | — | asserted-null |
| lorentz/time-dilation-ives-stilwell | firm | PASS | 1 | 0.411 | 0.641 | — |  |
| lorentz/vacuum-dispersion-grb | firm | PASS | 0.998 | 0.698 | 0.394 | — | insensitive |
| lorentz/vacuum-dispersion-lhaaso | firm | PASS | 1 | 0.00287 | 0.0036 | — | insensitive |
| nuclear/ame2020-binding-energies | gap | ABSTAIN | 0 | — | — | — |  |
| nuclear/charge-radii | gap | ABSTAIN | 0 | — | — | — |  |
| nuclear/excitation-energies | gap | ABSTAIN | 0 | — | — | — |  |
| nuclear/light-nuclei-binding | gap | ABSTAIN | 0 | — | — | — |  |
| nuclear/np-total-cross-section | gap | ABSTAIN | 0 | — | — | — |  |
| particle/alpha-s-jets | gap | ABSTAIN | 0 | — | — | — |  |
| particle/alpha-s-running | gap | ABSTAIN | 0 | — | — | — |  |
| particle/colour-factors | gap | ABSTAIN | 0 | — | — | — |  |
| particle/electron-anomaly | fail | FAIL | 0.335 | 6,531,655,522,691 | 2,555,710 | — |  |
| particle/gauge-coupling-unification | gap | ABSTAIN | 0 | — | — | — |  |
| particle/hadron-mass-relations | gap | ABSTAIN | 0 | — | — | — |  |
| particle/higgs-mass | fail | FAIL | 0.613 | 336 | 18.3 | — |  |
| particle/lepton-universality | gap | ABSTAIN | 0 | — | — | — |  |
| particle/leptonic-decay-rates | gap | ABSTAIN | 0 | — | — | — |  |
| particle/muon-anomaly | gap | ABSTAIN | 0 | — | — | — |  |
| particle/muon-decay-parameters | gap | ABSTAIN | 0 | — | — | — |  |
| particle/muon-pair-asymmetry | gap | ABSTAIN | 0 | — | — | — |  |
| particle/neutrality-of-matter-sf6 | gap | ABSTAIN | 0 | — | — | — |  |
| particle/neutrino-oscillations | gap | ABSTAIN | 0 | — | — | — |  |
| particle/parton-sums | gap | ABSTAIN | 0 | — | — | — |  |
| particle/proton-decay-superkamiokande | gap | ABSTAIN | 0 | — | — | — |  |
| particle/r-ratio-continuum | gap | ABSTAIN | 0 | — | — | — |  |
| particle/regge-trajectories | gap | ABSTAIN | 0 | — | — | — |  |
| particle/tau-mass | gap | ABSTAIN | 0 | — | — | — |  |
| particle/three-jet-rate-energy | gap | ABSTAIN | 0 | — | — | — |  |
| particle/top-mass | gap | ABSTAIN | 0 | — | — | — |  |
| particle/total-cross-section-pp | gap | ABSTAIN | 0 | — | — | — |  |
| particle/w-mass | gap | ABSTAIN | 0 | — | — | — |  |
| particle/z-pole-tau-polarization | gap | ABSTAIN | 0 | — | — | — |  |
