# Observables of the galaxies pack

Same columns as [../OBSERVABLES.md](../OBSERVABLES.md). Field names carry their units.

| observable | inputs (main) | outputs | evals |
|---|---|---|---|
| `galaxy.rotation_curve` | `radius_kpc[]`, `v_gas_kms[]`, `v_disk_kms[]`, `v_bulge_kms[]` (Newtonian speeds of each component; disk and bulge for mass-to-light 1), `upsilon_disk`, `upsilon_bulge`, `helium_factor`, `sb_disk_lsun_pc2[]`, `sb_bulge_lsun_pc2[]`, `distance_mpc`, `inclination_deg`, `luminosity_1e9lsun`, `bulge_luminosity_1e9lsun`, `disk_scale_length_kpc`, `hi_mass_1e9msun`, `hubble_type`; optional calibration: the same names at other radii with targets `v_circ_kms[]` | `v_circ_kms[]` | galaxies/sparc-rotation-curves, galaxies/sparc-outer-from-inner |
| `cluster.lensing_peak_offset` | `gas_peak_offset_arcmin[2]` (X-ray gas peak from the brightest galaxy), `gas_mass_near_gas_peak_msun`, `gas_mass_near_galaxies_msun`, `stellar_mass_near_gas_peak_msun`, `stellar_mass_near_galaxies_msun`, `kpc_per_arcmin`, `redshift`, `relative_velocity_kms` | `lensing_peak_offset_arcmin[2]`: peak of the lensing mass map from the brightest galaxy | galaxies/bullet-cluster-2006 |
| `galaxy.radial_acceleration` | `g_bar_m_s2[]` (Newtonian acceleration of the visible matter) | `g_obs_m_s2[]` (measured centripetal acceleration) | galaxies/sparc-rar-binned, galaxies/lensing-rar-deprojected (there g_bar is a point mass and g_obs is G M(R)/R² deprojected from weak lensing) |
| `galaxy.tully_fisher` | `stellar_mass_msun`, `gas_mass_msun`, `disk_scale_length_kpc`, `radius_outer_kpc`, `v_baryon_outer_kms`, `redshift` | `v_flat_kms` | galaxies/sparc-btfr, galaxies/lensing-btfr, galaxies/lensing-circular-velocity (lens stacks: no `disk_scale_length_kpc`; `radius_outer_kpc` is the mean radius of the lensing average, `v_baryon_outer_kms` the point-mass speed there); galaxies/kmos3d-peak-speed (discs at z = 0.6 to 2.6: `radius_outer_kpc` is 2.2 scale lengths, where the survey's model curve peaks, `v_baryon_outer_kms` the Newtonian speed there of a thick exponential disc of the baryonic mass, and `v_flat_kms` is read as the maximum of the circular-speed curve, not a flat speed) |
| `lensing.galaxy_acceleration` | `g_bar_m_s2[]` (G M / R² of the lens's baryons taken as a point mass, at projected radius R), `baryonic_mass_msun[]` (mean baryonic mass of the lens sample each point belongs to), `stellar_mass_msun[]` (its stellar part), `redshift_lens` | `g_lens_m_s2[]` = 4 G ΔΣ(R), with ΔΣ the excess surface density that a general-relativistic thin lens needs to produce the measured tangential shear | galaxies/kids-lensing-rar |
| `lensing.mass_ratio` | `sigma_star_kms[]`, `redshift_lens[]` (means of bins of early-type lens galaxies) | `lensing_to_dynamical_mass_ratio[]` = (σ_SIE/σ*)²: mass of the isothermal lens that reproduces the Einstein radius with the general-relativistic deflection law, over the mass of the isothermal sphere that supports the stars; (1 + γ)/2 | galaxies/slacs-light-vs-matter |
| `binary.internal_acceleration_ratio` | `internal_newtonian_acceleration_m_s2[]` (G M_total/r² between the two stars), `external_field_m_s2` (acceleration of the pair as a whole toward the Galaxy) | `log10_acceleration_ratio[]` = log10 of the radial acceleration binding the pair, averaged over its orientation relative to the external field, over G M_total/r² (0 when a uniform external field does not change internal dynamics) | galaxies/wide-binaries-chae2023, galaxies/wide-binaries-banik2024 (both disputed, not counted) |

Conventions:

- A negative `v_gas_kms` means a net outward Newtonian pull (central gas depression);
  the visible matter's Newtonian V² is `v_gas|v_gas| + upsilon_disk v_disk|v_disk| + upsilon_bulge v_bulge|v_bulge|`.
- `lensing.galaxy_acceleration` is kept apart from `galaxy.radial_acceleration` so that a
  theory in which light and matter respond to different potentials can answer differently.
  For a singular isothermal sphere 4 G ΔΣ(R) equals the true acceleration at R; for a point
  mass it is 4/π times it. A theory must project its own lens.
