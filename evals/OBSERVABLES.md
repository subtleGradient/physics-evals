# Observable registry

One row per observable kind. An eval binds an observable to a dataset; a theory
implements an observable once and is then tested by every eval that uses it.
Add a row in the same commit as the first eval that uses a new observable.
Field names carry their units.

| observable | inputs (main) | outputs | evals |
|---|---|---|---|
| `galaxy.rotation_curve` | `radius_kpc[]`, `v_gas_kms[]`, `v_disk_kms[]`, `v_bulge_kms[]`, `upsilon_disk`, `upsilon_bulge`, surface brightnesses, distance, inclination, luminosity, scale length, HI mass | `v_circ_kms[]` | galaxies/sparc-rotation-curves, galaxies/sparc-outer-from-inner |
