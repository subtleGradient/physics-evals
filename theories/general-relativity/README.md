# general-relativity

One component of the status quo, on its own: general relativity, with the sources that the
standard cosmology adds to it (a cosmological constant, cold dark matter, a dark halo per galaxy).

## What it covers

- **gravity** (the static field of one body: perihelion, light deflection, Shapiro delay,
  gravitational redshift, gyroscope precession, black-hole shadows),
- **dynamics** (gravitational waves, binary pulsars, the Nordtvedt effect, a constant G,
  no preferred frame, no anomalous solar-system acceleration),
- **cosmology** (flat Lambda-CDM: supernovae, BAO, the CMB acoustic scale, chronometers,
  the distance ladder, the CMB temperature; the primordial tilt is a fitted number, as in the
  status quo),
- **galaxies** (rotation curves, the Tully-Fisher relation and lensing with one NFW halo per
  galaxy; the radial acceleration relation is an abstention, as for the status quo),
- and, in the Lorentz pack, the two evals that are about gravity: the polarization content of
  gravitational waves and the universality of free fall.

## What it does not cover

Atoms, nuclei, particles, and the Lorentz-pack evals about light and electrons (isotropy of the
speed of light, of the electron's kinetic energy, time dilation, vacuum dispersion). Those are
the Standard Model's (`theories/standard-model`). On this theory's board they are **out of scope**,
which is not the same cell as an abstention: an abstention is an eval the theory claims and
cannot answer.

## How it is built

Every observable is the status quo's module, borrowed unchanged (`borrows: status-quo` on every
cell), so each of its cells is identical to the status quo's and is drawn as such. The manifest
fragments in `observables.d/` are copies of the status quo's for the packs above, written by
`derivations/borrow_status_quo.py`; the parameters they declare (the cosmological fit, the halo
relations) are the status quo's, copied verbatim and charged here as there. Nothing is new in
this directory: the point of it is the scope line in `theory.yaml`, and the coverage it gives
on the board. Read with `theories/standard-model`, it shows that the status quo is two theories
stitched together, each silent on the other's half.
