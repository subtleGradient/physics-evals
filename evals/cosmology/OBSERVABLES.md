# Observable registry — cosmology pack

Same columns as [../OBSERVABLES.md](../OBSERVABLES.md). A theory written in Python gets all three from
`sdk/python/pe_cosmology.py` by stating its expansion history: `register(lambda ctx: Background(E, omega_k))`.

| observable | inputs (main) | outputs | evals |
|---|---|---|---|
| `cosmo.distance_modulus` | `z_cmb[]` (cosmological redshift: CMB frame, peculiar-velocity corrected), `z_hel[]` (heliocentric, enters only the (1 + z) factor of the luminosity distance) | `mu_mag[]` = 5 log10(d_L) + any constant (every eval profiles one additive constant: no absolute magnitude, no H0) | cosmology/pantheonplus-nodes, cosmology/des-dovekie-nodes; not counted: cosmology/pantheonplus, cosmology/des-sn5yr, cosmology/des-sn5yr-nodes, cosmology/des-dovekie, cosmology/union3-nodes |
| `cosmo.bao` | `z_eff[]`, `quantity[]` (one string per element: `DM_over_rd` transverse comoving distance, `DH_over_rd` = c/H, `DV_over_rd` = (z D_M² D_H)^(1/3)) | `distance_over_rd[]`, in units of the ruler or any other (every eval profiles one common factor: no r_d, no H0) | cosmology/desi-dr2-bao; not counted: cosmology/desi-dr1-bao, cosmology/sdss-eboss-bao |
| `cosmo.hubble_rate` | `z[]` | `H_km_s_Mpc[]` = −(1 + z)⁻¹ dz/dt, absolute | cosmology/cosmic-chronometers |
| `cosmo.primordial_spectrum` | `pivot_k_per_mpc` | `n_s` (scalar spectral index) or `r` (tensor-to-scalar ratio), whichever the question asks | cosmology/planck2018-primordial |
