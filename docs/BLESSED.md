# The blessed rows

Hand-written (turn 5). `theories/status-quo`, the patchwork of today's working theories used together, is retired;
its modules now live in the rows of the theories that answer with them, each row charged for its own copy. The rows
that today's scientific community accepts as the working theory within their stated domain carry the tag `blessed`
(vocabulary in [TAGS.md](TAGS.md); the plan in [DECOMPOSITION.md](DECOMPOSITION.md)). No row combines them: where
two blessed rows answer the same eval, each does so from its own core concept, and an eval that needs two of them in
one calculation is answered by none (listed below).

| row | `scope:` (packs claimed) | era | also answers | declines, and why |
|---|---|---|---|---|
| `general-relativity` | gravity, dynamics, lorentz | 1900-1929 | mechanics: the two Newtonian questions (its weak-field limit); electromagnetism: aberration and Fizeau's drag (kinematics of light); cosmology: the background temperature at z and supernova time dilation; galaxies: the lens-to-dynamical mass ratio and wide binaries (answers that need the metric and not the matter content) | the rest of cosmology and galaxies (the matter content and Lambda are inputs, not predictions: `lambda-cdm`); the planets' extra acceleration (Lambda); the Cavendish experiment (G is its input); atoms, nuclei, particles, charges and matter in bulk (no quantum theory of matter, no theory of the constitution of matter) |
| `lambda-cdm` (`extends: general-relativity`) | cosmology, galaxies | 1975-today | dynamics: the planets' extra acceleration (the push of its cosmological constant); cross: primordial helium (the hot big bang: its own nucleosynthesis code) | gravity, dynamics, lorentz and mechanics (isolated systems are `general-relativity`'s; this row extends it and does not repeat them); atoms, nuclei, particles, charges, matter in bulk |
| `standard-model` | atomic, particle, electromagnetism, quantum | 1930-1974 | lorentz: the four special-relativistic cells; radiation: the gamma-ray and X-ray questions; matter: the optics of gases and condensed rare gases; the drift of alpha (constant couplings) | gravity in every form; nuclei, Regge trajectories, total hadronic cross sections and alpha decay (not computed from QCD here: `strong-phenomenology`); the black body and matter in bulk (statistical mechanics: `thermodynamics`); the condensate (`quantum-hydrodynamics`); gauge-coupling unification (no relation among its couplings) |
| `sm-hvp-lattice-2025` (`extends: standard-model`) | none | 1975-today | particle: the muon anomaly (2025 White Paper) | everything else |
| `quantum-theory` | quantum | 1900-1929 | | everything that needs a Hamiltonian of a particular system, gravity or spacetime |
| `thermodynamics` | matter | 1800-1899 | mechanics: the speed of sound in air; electromagnetism: the black body (Planck's modes, its own statistics) | fields, gravity and spacetime; the constituents (atoms, nuclei, particles); the background spectrum (needs the expansion: `lambda-cdm`) |
| `strong-phenomenology` | nuclear | 1930-1974 | particle: total pp cross section, Regge trajectories; radiation: alpha decay | everything outside nuclei and hadron scattering. It is a set of fitted models (mass formula, radius formula, effective range, Regge forms, barrier penetration), not one theory: a candidate for decomposition |
| `stellar-structure` | none | 1930-1974 | cross: the white-dwarf mass-radius relation (no data yet) | everything else |
| `quantum-hydrodynamics` | none | 1930-1974 | matter: the vortex dipole of a condensate | everything else |

The reasons are in each row's `observables.d/out_of_scope.yaml`, kept by hand: an observable of a new eval that is
not listed there abstains as "not implemented" until the row's maintainer adds it or answers it.

Rows that were parts of the status quo and are not blessed: `maxwell-electrodynamics` (`superseded`: classical
electrodynamics is the classical limit of quantum electrodynamics, as Newton's gravity is of general relativity),
`relativistic-light-quanta` and `sm-hvp-dispersive-2020` (`superseded`). They too hold their own code now. Other
rows considered and not blessed: `newton` (superseded by general relativity), `quantum-mechanics` (non-relativistic,
superseded within this board's evals by the Standard Model's QED), `liquid-drop` (one of the models inside
`strong-phenomenology`'s mass formula).

## Evals no blessed row answers

The patchwork answered these by using two theories in one calculation. No blessed row's core covers them, so they
stand unanswered by the consensus: this is where a unified theory can earn a pass of its own.

- `cross/big-g-matter-wave`: the phase of a matter wave (quantum theory) in the field of a source mass (gravity).
  `general-relativity` has no matter waves; `quantum-theory` and `standard-model` have no gravity.

`cosmology/cmb-spectrum-firas` and `cross/primordial-helium` are answered by `lambda-cdm`: the hot big bang is the
core of that model, and the code (Planck's distribution carried by the expansion; the neutron-proton freeze-out and
the first fusions) is in its own modules.

Evals of a pack no blessed row claims: none; but within claimed packs some cells are declined by every blessed
row: `mechanics/cavendish-earth-density-1798` (G is an input), `particle/gauge-coupling-unification` (the Standard
Model predicts no relation among its couplings), and the cells the Standard Model's own modules decline (the tau,
top and Higgs masses, the fine-structure constant: inputs, not predictions).
