# Observables of the Lorentz pack

Same columns as [../OBSERVABLES.md](../OBSERVABLES.md). Field names carry their units.

| observable | inputs (main) | outputs | evals |
|---|---|---|---|
| `lorentz.light_speed_anisotropy` | `frame` ("cmb", "sun", "earth"), `lab_speed_kms`, `cavity` ("vacuum", "sapphire"), `matter_to_light_speed_ratio` (null handle, 1) | one per case, named after the frame: `dc_over_c_cmb`, `dc_over_c_sun`, `dc_over_c_earth` = [c₂(⊥) − c₂(∥)]/c | lorentz/light-speed-isotropy |
| `lorentz.electron_kinetic_anisotropy` | `frame` ("cmb", "sun"), `lab_speed_kms`, `atom`, `matter_to_light_speed_ratio` (null handle, 1) | `kinetic_anisotropy_cmb`, `kinetic_anisotropy_sun` = [E_kin(p∥v) − E_kin(p⊥v)]/E_kin at fixed \|p\|, Coulomb force isotropic | lorentz/electron-isotropy |
| `lorentz.doppler_two_laser_resonance` | `rest_frequency_parallel_mhz`, `rest_frequency_antiparallel_mhz`, `parallel_laser_frequency_mhz` | `antiparallel_laser_frequency_mhz` | lorentz/time-dilation-ives-stilwell |
| `lorentz.photon_time_of_flight` | `redshift`, `kappa_1`, `kappa_2`, `hubble_constant_km_s_mpc` | `lag_linear_s_per_gev`, `lag_quadratic_s_per_gev2` | lorentz/vacuum-dispersion-grb, lorentz/vacuum-dispersion-lhaaso |
| `freefall.eotvos_parameter` | `z_a`, `n_a`, `mass_a_u`, `z_b`, `n_b`, `mass_b_u`, `source` ("earth", "milky way"), `binding_energy_weight_ratio` (null handle, 1) | `eotvos_parameter` = 2(a_A − a_B)/(a_A + a_B) | lorentz/free-fall-universality |
| `gw.polarization_content` | `source_class` | one-hot over the tensor-less classes: `no_tensor_scalar_only`, `no_tensor_vector_only`, `no_tensor_vector_and_scalar` (all 0: tensor modes present) | lorentz/gw-polarization |
| `constants.alpha_drift` | `redshift_min`, `redshift_max` (window of the earlier epoch; 0 for a laboratory comparison today), `hubble_constant_km_s_mpc` | `alpha_dot_over_alpha_per_yr` = (α_now − α_then)/(α_now × elapsed time), per Julian year; positive when α was smaller in the past | lorentz/fine-structure-drift |

Conventions shared by the two anisotropy observables:

- The laboratory moves at `lab_speed_kms` through the frame in which light is isotropic; β = v/c.
- `matter_to_light_speed_ratio` = r: limiting speed of matter (of the rod, of the electron) over the
  speed of light, in that frame. With q² = (1 − β²)/(1 − β²/r²): `dc_over_c` = q − q²,
  `kinetic_anisotropy` = 1/q² − 1. Relativity is r = 1; a rigid ether with Newtonian matter is r → ∞.
- A theory returns every output name it finds in the request (`ctx.outputs`) with the same value.
