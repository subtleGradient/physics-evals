# status-quo

The consensus as practised, one module per domain under `modules/`, each declared
in `observables.d/<domain>.yaml` with its constants and parameters.

Rules for this theory:

- Implement what a working physicist would compute, at the leading order that is
  practical here, and state the truncation error as `sigma` when it matters.
- Declare every number that was adjusted to data as a `fitted` parameter: halo
  parameters, Ωm, nuclear mass-formula coefficients, Λ_QCD. The point of the
  scoreboard is to count them for every theory alike.
- Where the consensus is a fit (total hadronic cross sections, halo profiles), say
  `status: fitted`.

## Added in the second session

Additive modules only; no existing file was changed.

- `modules/matter.py`: two thermodynamic identities and Maxwell's viscoelastic model, for the
  `matter` pack (a preview: none of its evals is counted).
- `modules/quantumfluids.py`: the point-vortex model of a trapped condensate with the interaction
  constant quoted from the data paper, for `matter/bec-vortex-dipole`.
- `modules/stars.py`: Chandrasekhar's zero-temperature white dwarf (degenerate electrons and
  hydrostatic equilibrium in one integration), for the slot `cross/white-dwarf-mass-radius`, which is
  skipped until measured masses and radii are supplied. Checked without data: the limiting mass and
  the low-mass scaling.
- `modules/neutrino.py`, `modules/neutron_skin.py`: no calculation. They decline with a stated
  reason (neutrino masses and mixings are inputs of the three-neutrino extension; the nuclear module
  has no neutron density), so that those cells read "out of scope" with the reason and not "not
  implemented".

## Every module, one line each

The owner's full account is the docstring at the head of each file. Session 1 unless marked (2) or (3).

Gravity, cosmology, relativity:

- `gravity.py`: general relativity outside one body (the Schwarzschild metric; exact geodesics by `sdk/python/pe_geodesics.py`).
- `dynamics.py`: general relativity where gravity moves: waves, radiating binaries, self-gravitating bodies, frames.
- `lorentz.py`: special and general relativity on the null tests of the lorentz pack.
- `cosmology.py`: the flat Lambda-CDM background: distances, expansion rate, sound horizon; Omega_m and H0 fitted.
- `galaxies.py`: Newtonian gravity of the visible matter plus a fitted cold-dark-matter halo.
- `classic_mechanics.py` (3): Newton's law with one constant G on the bench (the Cavendish family; G itself is an input).
- `eras_mechanics.py` (3): Kepler's third law and the Moon test as the weak-field limit.
- `eras2_mechanics.py` (3): the flattening of a rotating planet; the equation of state P = K rho^2 is postulated.
- `libs_mechanics.py` (3): conservation of momentum in a collision of two bodies.
- `libs_fluids.py` (3): steady viscous flow in a pipe, f = 64/Re; says where the laminar solution stops describing real pipes.
- `modified_gravity_tests.py` (3): four zeros or ones (no short-range departure from 1/r^2, no graviton mass, no boost in wide binaries, no external-field quadrupole).
- `outsider_tests.py` (3): time dilation 1 + z and Tolman's (1 + z)^-4 for any Robertson-Walker metric; no spontaneous radiation from matter.
- `unification_tests.py` (3): the proton does not decay in the Standard Model; declines to predict the density of dark energy (a fitted parameter).
- `stars.py` (2): Chandrasekhar's cold white dwarf, for the slot `cross/white-dwarf-mass-radius`.

Atoms, particles, nuclei:

- `atomic.py`, with `atomic_bethe.py` and `atomic_twoelectron.py`: one-electron atoms in bound-state QED with the Bethe logarithms computed here; two-electron atoms by a Hylleraas variational calculation.
- `atomic_xray.py` (3): K-alpha lines from Dirac orbitals in a Thomas-Fermi potential; the consensus Dirac-Fock calculation is not implemented.
- `particle.py`: the Standard Model at the leading practical order (running alpha_s from one fitted number, R ratio, boson and lepton relations, the electron's anomaly; total cross sections are a fitted Regge form). Its muon branch calls `leptons_g2.py`.
- `leptons.py` (3): muonic Lamb shifts (the Uehling term computed, the remaining QED and nuclear terms typed from the literature as postulated parameters), the muon lifetime from the boson masses, tau polarisation, lepton pairs above the Z, and the charge radius seen by electrons.
- `leptons_g2.py` (3): the muon's anomalous magnetic moment; plain functions. The Standard-Model value is carried piece by piece from the 2025 white paper (postulated parameters in `observables.d/leptons.yaml`), not computed here.
- `qcd.py`, with `qcd_tree.py` and `qcd_four_jet.py` (3): tree-level QCD for jets in e+e- annihilation, multiplied out from the Feynman rules; colour factors from the generators; glueballs and exotic hadrons are declined (lattice problems: row `lattice-qcd`).
- `radiation.py` (3): photons on free electrons (Compton kinematics, Klein-Nishina, pair creation and annihilation) as gamma spectroscopy sees them.
- `radiation_lines.py` (3): declines the gamma lines of nuclides (measured and tabulated, not computed).
- `nuclear.py`: a macroscopic-microscopic mass formula, every coefficient fitted and declared.
- `nuclear_nn.py`: low-energy neutron-proton scattering by the effective-range expansion (fitted).
- `neutrino.py`, `neutron_skin.py` (2): no calculation; stated reasons for declining.

Quantum theory and the laboratory:

- `quantum_foundations.py` (3): entangled two-level systems with the Born rule, for the Bell, GHZ, Leggett and delayed-choice evals; no constants.
- `quantum_lab.py` (3): the single-particle experiments (Compton shift, photoelectric effect, quantum Hall, Stern-Gerlach, two slits, molecule diffraction, Lande g, Franck-Hertz).
- `zenodo_quantum.py` (3): quantum optics of photon counting behind beam splitters (Glauber's coincidence rates).
- `eras2_quantum.py` (3): charge comes in whole numbers of e on any body that can be isolated (Millikan's ladder).

Electromagnetism, heat, matter, devices:

- `classic_em.py` (3): Maxwell-Lorentz electrodynamics with special relativity on the classic experiments (Fizeau, Kaufmann, Sagnac, Barnett, neutrality of matter; Faraday rotation declined).
- `eras_electromagnetism.py` (3): the speed of light from the ratio of units, and cathode rays in fields.
- `eras_devices.py` (3): condenser circuits as the quasi-static limit of Maxwell's equations, and the cyclotron.
- `eras_thermal.py` (3): black-body radiation as a photon gas; from the two radiation constants and the gas constant to the elementary charge. The one cell here that joins two sectors (radiation and the atomistic count), so no part carries it.
- `eras2_thermal.py` (3): the specific heat of saturated vapour, Mayer's mechanical equivalent, and the Einstein relation for Brownian drops and drifting ions.
- `matter.py` (2): two thermodynamic identities and Maxwell's viscoelastic model.
- `materials.py` (3): Kramers-Kronig from linear response and causality; declines or postulates where the status quo has no calculation (triboelectric charge, the Drude extrapolation for metals).
- `quantumfluids.py` (2): the point-vortex model of a trapped condensate.

## The parts

The status quo is a patchwork. Its parts are rows of their own, each the status quo restricted to one
published theory, with every answer borrowed from this directory unchanged:

- generated by `derivations/sync_from_status_quo.py` in the part's directory (one CUT table says which
  modules and observables each takes, and each part's README says what it took in the third session and
  what it left): `general-relativity`, `lambda-cdm`, `standard-model`, `strong-phenomenology`, `thermodynamics`;
- written by hand, one borrow line per module: `classical-electrodynamics` (classic_em, eras_electromagnetism
  and the special-relativistic cells of lorentz), `quantum-theory` (quantum_foundations, zenodo_quantum),
  `quantum-hydrodynamics` (quantumfluids), `stellar-structure` (stars), `linear-response-causality`
  (the Kramers-Kronig cell of materials);
- `lattice-qcd`: the part nobody here can recompute. It carries published lattice results, typed with their
  pages and flagged as a lookup, for questions the status quo itself declines (at present the glueball masses);
- `sm-muon-hvp-dispersive`: the other answer to "what does the Standard Model predict for the muon anomaly",
  with the hadronic vacuum polarization from e+e- data (the 2020 white paper) in place of the lattice value.

Modules that no part carries, and why: `eras_thermal.py` (two sectors in one calculation), `eras_devices.py`
(circuit theory belongs to classical-electrodynamics, which is cut by hand and has not borrowed it yet),
`eras2_mechanics.py` (the flattening of Jupiter needs gravity and an equation of state together), `neutrino.py` (declines),
the Barnett cell of `classic_em.py`, the matter-wave and quantum-Hall cells of `quantum_lab.py`, the
spontaneous-radiation cell of `outsider_tests.py`, the Brownian and ion cells of `eras2_thermal.py`, and the
two cells of `materials.py` that are postulates or refusals.

On evals that ask for a constant it consumes (the fine-structure constant, the tau and top masses) the status
quo is out of scope: an input is not a prediction.
