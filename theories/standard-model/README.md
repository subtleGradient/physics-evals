# standard-model

One component of the status quo, on its own: the Standard Model of particle physics, with the
phenomenological nuclear models the consensus uses where QCD cannot yet be computed.

## What it covers

- **atomic** (bound-state QED for one electron, a variational calculation for two; the
  fine-structure constant and the proton-to-electron mass ratio are consumed, not predicted,
  exactly as in the status quo),
- **nuclear** (binding energies, radii, separation energies, shell gaps, mirror differences,
  excitation energies from the status quo's fitted mass formula and shell model; the
  neutron-proton cross section from its phase-shift model),
- **particle** (the running of the strong coupling, R, the total cross section, the W mass,
  the electron anomaly, leptonic decays, the Gell-Mann-Okubo relations),
- and, in the Lorentz pack, the four evals that are about light and electrons in flat spacetime:
  isotropy of the speed of light, isotropy of the electron's kinetic energy, time dilation
  (Ives-Stilwell), and the vacuum dispersion of gamma rays. Special relativity is the
  Standard Model's spacetime, so these are its cells.

## What it does not cover

Gravity, gravitational waves, binary pulsars, cosmology, galaxies, and the two Lorentz-pack evals
about gravity (the polarization of gravitational waves, the universality of free fall). Those are
general relativity's (`theories/general-relativity`). On this theory's board they are
**out of scope**, which is not the same cell as an abstention: an abstention is an eval the
theory claims and cannot answer (the Higgs mass, for instance, which the Standard Model does
not predict, stays an abstention).

## How it is built

Every observable is the status quo's module, borrowed unchanged (`borrows: status-quo` on every
cell), so each of its cells is identical to the status quo's and is drawn as such. The manifest
fragments in `observables.d/` are copies of the status quo's for the packs above, written by
`theories/general-relativity/derivations/borrow_status_quo.py`; the parameters they declare
(the nuclear mass formula's coefficients, alpha_s at the Z, the cross-section fit) are the status
quo's, copied verbatim and charged here as there. Nothing is new in this directory: the point of
it is the scope line in `theory.yaml`, and the coverage it gives on the board. Read with
`theories/general-relativity`, it shows that the status quo is two theories stitched together,
each silent on the other's half.
