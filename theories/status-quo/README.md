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

The status quo is a patchwork. Its parts are rows of their own, generated from this directory:
`general-relativity`, `lambda-cdm`, `standard-model`, `strong-phenomenology`, `thermodynamics`,
`quantum-hydrodynamics`, `stellar-structure`. On evals that ask for a constant it consumes (the fine-structure constant,
the tau and top masses) it is out of scope: an input is not a prediction.
