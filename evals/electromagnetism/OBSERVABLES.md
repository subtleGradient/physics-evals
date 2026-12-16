# Observables of the electromagnetism pack

Same columns as [../OBSERVABLES.md](../OBSERVABLES.md). Field names carry their units. Add rows at the end.

| observable | inputs (main) | outputs | evals |
|---|---|---|---|
| `light.drag_coefficient` | `refractive_index_squared`, `medium_speed_m_s` (array), `wavelength_m` | `drag_coefficient` (array): x in u = c/n + x w for light along the flow | electromagnetism/fizeau-drag |
| `light.speed_from_unit_ratio` | `units_ratio_m_s` (array): the number of electrostatic units of charge in one electromagnetic unit, a velocity measured on the bench | `light_speed_m_s` (array): the speed of light in air that goes with each | electromagnetism/hist-light-speed-from-units |
| `magnet.gyromagnetic_g_factor` | `material`, `state` (labels), `magnetic_element_atomic_number` | `gyromagnetic_g_factor`: g′ in moment/angular momentum = g′ e/(2mₑ); the Barnett field is 2mₑΩ/(g′e) | electromagnetism/barnett |
| `electron.speed_from_magnetic_rigidity` | `magnetic_rigidity_t_m` (array): Bρ = momentum per unit charge | `speed_over_c` (array): the speed the electric deflection gives | electromagnetism/kaufmann-1906 |
| `cathode_rays.magnetic_rigidity` | `energy_per_charge_erg_per_emu` (array): heat delivered over charge delivered by the rays; `gas` (labels separated by '; ') | `log10_magnetic_rigidity_gauss_cm` (array): log10 of H ρ | electromagnetism/hist-cathode-ray-rigidity |
| `cathode_rays.equal_deflexion_angle` | `electric_intensity_emu`, `magnetic_force_gauss` (arrays): the fields that deflect the rays equally; `plate_length_cm`; `gas` | `log10_deflexion_rad` (array): log10 of the common deflexion angle | electromagnetism/hist-cathode-ray-crossed-fields |
| `light.sagnac_beat_frequency` | `ring_scale_factor_hz_per_rad_s` = 4A/(Lλ), `latitude_rad`, `earth_rotation_rate_rad_s` | `beat_frequency_hz` of the two counter-propagating beams of a horizontal ring fixed to the ground | electromagnetism/sagnac-earth-rotation |
| `charge.net_charge_of_matter` | `protons`, `neutrons`, `electrons` (numbers in the molecule) | `net_charge_over_e`: total charge over the magnitude of the electron's | electromagnetism/charge-neutrality |
| `magnetooptic.verdet_constant` | `material` (label), `wavelength_m` (array), `sellmeier_strengths`, `sellmeier_resonance_wavelengths_m` (the glass's measured dispersion formula) | `verdet_rad_per_t_m` (array): rotation of the plane of polarization per tesla and metre | electromagnetism/faraday-rotation |
