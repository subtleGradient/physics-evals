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
