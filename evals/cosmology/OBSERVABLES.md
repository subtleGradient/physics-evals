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
| `cosmo.dark_energy_density` | `hubble_constant_km_s_mpc` | `vacuum_density_planck_units` = mass density of the vacuum today over c^5/(hbar G^2); the fraction Omega_Lambda is not given | cosmology/dark-energy-density |
| `cosmo.relativistic_species` | `z_star` | `n_eff` = energy density at z_star of all radiation-like components other than photons, over (7/8)(4/11)^(4/3) of the photon density | not counted: cosmology/planck2018-radiation-density |
| `cosmo.time_dilation` | `z[]` (with a label `supernova`) for the aging rate; `z_min`, `z_max` for the exponent | one per eval: `aging_rate[]` = (time elapsed at the source)/(time elapsed at the observer) for signals from redshift z; `stretch_exponent` = b in observed duration = emitted duration × (1 + z)^b, the mean logarithmic slope over the range. A theory returns the outputs it finds in the request | cosmology/supernova-spectral-aging, cosmology/supernova-time-dilation |
| `cmb.monopole_spectrum` | `frequency_per_cm[]` (wavenumber, 1/cm), `temperature_K` (of the best-fitting Planck curve) | `brightness_kjy_sr[]`, specific intensity of the uniform sky background per unit frequency, kJy/sr (1 kJy = 1e-23 W m⁻² Hz⁻¹); scored with free temperature and free Galactic amplitude | cosmology/cmb-spectrum-firas |
| `cosmo.surface_brightness_dimming` | `bands` ("R,I"), `redshift_r[]`, `redshift_i[]`, `reference_distance_c_over_h0_r[]`, `reference_distance_c_over_h0_i[]` (angular-size distance of the published reduction, Mattig q0 = 1/2), `exponent_per_dex_of_radius`, `passive_evolution_exponent[]` (offered, not imposed) | `apparent_exponent[]` per band: n in 2.5 log10 (1 + z)^n as the published reduction would measure it = the theory's dimming exponent − the evolution it accepts + slope × log10(its angular-size distance / reference) | cosmology/tolman-surface-brightness (not counted) |
