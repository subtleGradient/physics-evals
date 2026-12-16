# Observable registry — cosmology pack

Same columns as [../OBSERVABLES.md](../OBSERVABLES.md). A theory written in Python gets the first four from
`sdk/python/pe_cosmology.py` by stating its expansion history, `register(lambda ctx: Background(E, omega_k,
h0_km_s_mpc, c_km_s))`, and the two early-universe ones from the same object once its E(z) contains radiation
(`answer_cmb_acoustic_scale`, `answer_bao_absolute`).

| observable | inputs (main) | outputs | evals |
|---|---|---|---|
| `cosmo.distance_modulus` | `z_cmb[]` (cosmological redshift: CMB frame, peculiar-velocity corrected), `z_hel[]` (heliocentric, enters only the (1 + z) factor of the luminosity distance) | `mu_mag[]` = 5 log10(d_L) + any constant (every eval profiles one additive constant: no absolute magnitude, no H0) | cosmology/pantheonplus-nodes, cosmology/des-dovekie-nodes; not counted: cosmology/pantheonplus, cosmology/des-sn5yr, cosmology/des-sn5yr-nodes, cosmology/des-dovekie, cosmology/union3-nodes |
| `cosmo.distance_modulus_absolute` | `z_cmb[]`, `z_hel[]` | `mu_mag[]` = 5 log10(d_L / 10 pc), absolute (the theory's H0 is tested; a theory without one abstains) | cosmology/shoes-distance-ladder |
| `cosmo.bao` | `z_eff[]`, `quantity[]` (one string per element: `DM_over_rd` transverse comoving distance, `DH_over_rd` = c/H, `DV_over_rd` = (z D_M² D_H)^(1/3)) | `distance_over_rd[]`, in units of the ruler or any other (every eval profiles one common factor: no r_d, no H0) | cosmology/desi-dr2-bao; not counted: cosmology/desi-dr1-bao, cosmology/sdss-eboss-bao |
| `cosmo.bao_absolute` | `z_eff[]`, `quantity[]`, `z_drag`, `omega_b_h2` | `distance_over_rd[]` with r_d the theory's own sound horizon at `z_drag`; nothing profiled (a theory without a sound horizon abstains) | not counted: cosmology/desi-dr2-bao-absolute |
| `cosmo.hubble_rate` | `z[]` | `H_km_s_Mpc[]` = −(1 + z)⁻¹ dz/dt, absolute | cosmology/cosmic-chronometers |
| `cosmo.cmb_acoustic_scale` | `z_star`, `omega_b_h2` (harness constant `T_cmb`) | `theta_star_100` = 100 r_s(z_star)/D_M(z_star) | cosmology/planck2018-acoustic-scale |
| `cosmo.cmb_temperature` | `z[]` (harness constant `T_cmb` for today's value) | `T_K[]`, temperature of the microwave background at redshift z | cosmology/cmb-temperature |
| `cosmo.primordial_spectrum` | `pivot_k_per_mpc` | `n_s` (scalar spectral index) or `r` (tensor-to-scalar ratio), whichever the question asks | cosmology/planck2018-primordial |
| `cosmo.time_dilation` | `z[]` | one per case: `duration_ratio[]` = observed duration of an event at redshift z over its duration in the rest frame of the source, or `aging_rate[]` = its reciprocal, source time per observer time (a theory returns whichever name it finds in `ctx.outputs`) | cosmology/supernova-time-dilation |
| `cosmo.dark_energy_density` | `hubble_constant_km_s_mpc` | `dark_energy_density_kg_m3`: magnitude of the present energy density of empty space over c², for a theory that derives it from the expansion rate | cosmology/cosmological-constant-magnitude (preview, not counted) |
| `galaxy.surface_brightness_dimming` | `z_low[]`, `z_high[]` | `sb_dimming_exponent[]` = n in SB_bol(z_high)/SB_bol(z_low) = [(1 + z_high)/(1 + z_low)]^−n for identical objects | not counted: cosmology/tolman-surface-brightness |
