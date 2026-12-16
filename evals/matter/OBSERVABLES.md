# Observables of the matter pack

Same columns as [../OBSERVABLES.md](../OBSERVABLES.md). Field names carry their units (SI, per kilogram).

| observable | inputs (main) | outputs | evals |
|---|---|---|---|
| `phase.coexistence_slope` | `temperature_k`, `latent_heat_j_kg` (heat absorbed per kilogram going from the dense phase to the dilute one), `volume_change_m3_kg` (dilute minus dense) | `vapour_pressure_slope_pa_k` = dp/dT along the coexistence line | matter/water-clausius-clapeyron |
| `fluid.sound_speed` | `temperature_k`, `pressure_pa`, `density_kg_m3`, `cp_j_kg_k`, `cv_j_kg_k`, `thermal_expansion_per_k` = −(1/ρ)(∂ρ/∂T)_p | `sound_speed_m_s` (low frequency, small amplitude) | matter/water-sound-speed |
| `viscoelastic.shear_loss_peak` | `liquid` (label), `temperature_k` (array), `viscosity_over_shear_modulus_s` = η/G∞ at each temperature (array) | `shear_loss_peak_frequency_hz` (array): frequency, not angular frequency, of the maximum of G″ | matter/glass-maxwell-loss-peak |
| `superfluid.vortex_dipole` | `atom_mass_kg`, `radial_trap_frequency_hz`, `axial_trap_frequency_hz` (frequencies, not angular), `thomas_fermi_radius_m` (radius of the disk-shaped cloud) | `equilibrium_separation_over_radius` (distance between two opposite vortices at rest, over the cloud radius); `oscillation_over_precession_frequency` (their small oscillation about the rest points, over the precession frequency of one vortex near the centre) | matter/bec-vortex-dipole |
| `optics.index_from_absorption` | `material` (label), `wavelength_um` (array, vacuum wavelengths of the measured points, longest first), `extinction_coefficient` (array: k, the imaginary part of the complex refractive index, at each), `anchor_wavelength_um` and `anchor_refractive_index` (n measured at a few of those wavelengths), `target_wavelength_um` (array) | `refractive_index` (array): n, the real part, at each target wavelength | matter/kramers-kronig |
| `triboelectric.charge_density` | `material` (label), `counter_material` (label), `counter_work_function_ev`, `temperature_k`, `relative_humidity_percent`; where known `work_function_lo_ev`, `work_function_hi_ev` (literature range for the material), `relative_permittivity_lo`, `relative_permittivity_hi` | `charge_density_uc_m2`: charge per area on the material after contact with and separation from the counter material, µC/m², positive if it has lost electrons | matter/triboelectric-series, matter/triboelectric-polymers |
| `optics.metal_index_extrapolation` | `material` (chemical symbol of the metal, a label), `given_wavelength_um` (array: vacuum wavelengths of the given far-infrared points, longest first; all tabulated points from 20 micrometres outwards), `given_refractive_index` and `given_extinction_coefficient` (arrays: tabulated n and k at those wavelengths), `target_wavelength_um` (array, longest first) | `refractive_index` and `extinction_coefficient` (arrays): n and k, the real and imaginary parts of the complex refractive index, at each target wavelength | matter/drude-metals |

Conventions:

- Specific quantities are per kilogram; temperatures are thermodynamic temperatures in kelvin.
- The fluid questions name no substance; the glass question names the liquid as a label only. A theory is told the state and the measured response functions and
  asked for another measurable; it needs no model of water.
- The optical question gives complex refractive indices as (n, k) with the convention N = n + ik, k ≥ 0 for an absorbing medium, and vacuum wavelengths in micrometres.
- The triboelectric question gives work functions in electronvolts as literature ranges (lower and upper end); an input that is not known for a material is absent from the request, not zero.
