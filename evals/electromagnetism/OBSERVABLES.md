# Observables of the electromagnetism pack

Same columns as [../OBSERVABLES.md](../OBSERVABLES.md). Field names carry their units.

| observable | inputs (main) | outputs | evals |
|---|---|---|---|
| `magnetism.rotation_field` | `material` (label), `rotation_rate_rps` (revolutions per second about the axis of the rod) | `intrinsic_field_gauss`: the field that would magnetize the body at rest as the rotation does; positive along the field of a positive current circulating in the sense of rotation | electromagnetism/gyromagnetic-barnett-1915 |
| `photoelectric.stopping_potential_difference` | `metal` (label), `reference_wavelength_angstrom`, `wavelength_angstrom` (air wavelengths of two spectral lines) | `stopping_potential_difference_v`: stopping potential with the second line minus that with the first | electromagnetism/photoelectric-millikan-1916 |
| `light.moving_medium_fringe_shift` | `medium` (label), `column_length_m` (array: moving medium traversed by each beam), `medium_speed_m_s` (array), `refractive_index`, `dispersion_dn_dlambda_per_um`, `wavelength_m` | `fringe_displacement_on_reversal` (array): shift of the fringes, in fringe widths, between flow one way and flow the other, one beam travelling with the medium and one against | electromagnetism/fizeau-drag-1886 |
| `scattering.scattered_wavelength` | `scatterer` (label), `primary_wavelength_angstrom`, `scattering_angle_deg` (array) | `scattered_wavelength_angstrom` (array): wavelength of the radiation scattered by nearly free electrons at each angle | electromagnetism/compton-shift-1923 |
| `cathode_rays.mass_to_charge` | `method`, `apparatus`, `cathode` (labels), `gas` (array of labels) | `mass_to_charge_g_per_emu` (array, one per gas): m/e of the carriers of the rays, grams per electromagnetic unit (1 g/emu = 10⁻⁴ kg/C) | electromagnetism/cathode-rays-thomson-1897 |
| `atomic_beam.magnetic_splitting` | `atom` (label); for the moment case also `undeflected_beam_distance_from_edge_mm` (array, tells exposures apart) | `beam_components`: number of separate beams in an inhomogeneous field, an undeflected one counting; `moment_along_field_bohr_magnetons` (array): moment along the field for the outermost beam | electromagnetism/stern-gerlach-1922 |
| `contact.charge_density` | `material` (label), `counter_material` (label), `temperature_c` | `charge_density_uc_m2`: saturated charge per area left on the material after contact and separation; negative if it gained electrons | electromagnetism/triboelectric-series-polymers |
| `contact.charge_sign` | `material`, `counter_material` (labels), `work_function_low_ev`, `work_function_high_ev` (literature range for the material), `counter_work_function_ev` | `charge_sign`: +1 if the material is left positive, −1 if negative; any number between is a statement of doubt | electromagnetism/triboelectric-sign-inorganic |
| `casimir.force_coefficient` | `geometry`, `material` (labels), `gap_min_m`, `gap_max_m`, `temperature_k` | `force_coefficient_n_m2`: K in P = K/d⁴ between neutral plates, positive for attraction | electromagnetism/casimir-parallel-plates-2002 |

Conventions:

- Wavelengths are as the source prints them (ångström in air for the spectral lines of 1916 and 1923; metres for 1886).
- A label names a substance and carries no number. Where the physics needs a property of the substance (a refractive
  index, a work function) it is an input of its own; where it is not supplied, a theory has to know the substance.

Observables of the two evals from the history-of-physics books:

| observable | inputs (main) | outputs | evals |
|---|---|---|---|
| `em.propagation_delay` | `medium` (label: air), `distance_m` (from an oscillating current, along the line of observation) | `arrival_delay_s`: time by which the electromagnetic action arrives later at that distance; zero for an action felt at once | electromagnetism/hertz-wave-speed-air |
| `blackbody.radiation` | case 1: `hot_temperature_k`, `cold_temperature_k`; case 2: `temperature_k` | case 1: `net_emitted_power_w_m2` (power per area emitted by a black surface at the hot temperature minus that at the cold one); case 2: `peak_wavelength_m` (wavelength of greatest emitted power per unit wavelength). A case asks for one of the two; see `ctx.outputs` | electromagnetism/blackbody-radiation-constants |
| `em.force_law_exponent` | `space_dimensions` (3; the handle of the null test) | `exponent_excess`: q, where the force between two point charges at rest varies as distance^-(2+q) at laboratory distances | electromagnetism/inverse-square-cavendish-1773, electromagnetism/inverse-square-maxwell-1879 |
| `em.light_speed_from_units_ratio` | `units_ratio_m_s` (array: determinations of the number of electrostatic units in one electromagnetic unit of electricity, a velocity) | `light_speed_m_s` (array): the speed of light implied by each | electromagnetism/units-ratio-light-speed |
| `light.annual_aberration` | `light_time_sun_to_earth_s`, `orbital_period_s` (circular orbit) | `aberration_arcsec`: greatest displacement of a star at right angles to the observer's motion from its mean place; zero if the theory has none | electromagnetism/stellar-aberration-1729 |
| `hall.plateau_resistance_difference` | for two devices a and b: `material` (label), `carrier_density_per_m2`, `magnetic_field_t`, `plateau_index` (the index of a is the handle of the null test) | `relative_resistance_difference`: [R_H(a) − R_H(b)] / R_H(b) | electromagnetism/quantum-hall-graphene-gaas-2011 |
