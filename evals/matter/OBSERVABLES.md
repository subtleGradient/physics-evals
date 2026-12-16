# Observables of the matter pack

Same columns as [../OBSERVABLES.md](../OBSERVABLES.md). Field names carry their units (SI, per kilogram).

| observable | inputs (main) | outputs | evals |
|---|---|---|---|
| `phase.coexistence_slope` | `temperature_k`, `latent_heat_j_kg` (heat absorbed per kilogram going from the dense phase to the dilute one), `volume_change_m3_kg` (dilute minus dense) | `vapour_pressure_slope_pa_k` = dp/dT along the coexistence line | matter/water-clausius-clapeyron |
| `fluid.sound_speed` | `temperature_k`, `pressure_pa`, `density_kg_m3`, `cp_j_kg_k`, `cv_j_kg_k`, `thermal_expansion_per_k` = −(1/ρ)(∂ρ/∂T)_p | `sound_speed_m_s` (low frequency, small amplitude) | matter/water-sound-speed |
| `viscoelastic.shear_loss_peak` | `liquid` (label), `temperature_k` (array), `viscosity_over_shear_modulus_s` = η/G∞ at each temperature (array) | `shear_loss_peak_frequency_hz` (array): frequency, not angular frequency, of the maximum of G″ | matter/glass-maxwell-loss-peak |
| `superfluid.vortex_dipole` | `atom_mass_kg`, `radial_trap_frequency_hz`, `axial_trap_frequency_hz` (frequencies, not angular), `thomas_fermi_radius_m` (radius of the disk-shaped cloud) | `equilibrium_separation_over_radius` (distance between two opposite vortices at rest, over the cloud radius); `oscillation_over_precession_frequency` (their small oscillation about the rest points, over the precession frequency of one vortex near the centre) | matter/bec-vortex-dipole |

Conventions:

- Specific quantities are per kilogram; temperatures are thermodynamic temperatures in kelvin.
- The fluid questions name no substance; the glass question names the liquid as a label only. A theory is told the state and the measured response functions and
  asked for another measurable; it needs no model of water.

Added in the third session:

| observable | inputs (main) | outputs | evals |
|---|---|---|---|
| `brownian.avogadro_times_charge` | `electrolysis_charge_per_equivalent_esu` (the charge that liberates one gram-equivalent in electrolysis) | `ne_brownian_esu`: N e as obtained from the Brownian movement and the drift in a field of a drop carrying counted elementary charges (Einstein relation; the drop's friction cancels), electrostatic units per gram-molecule | matter/brownian-ne-fletcher-1911 |

Optical constants (third session, from the refractiveindex.info database; wavelengths in micrometres, number densities per cubic metre):

| observable | inputs (main) | outputs | evals |
|---|---|---|---|
| `gas.refractivity` | `gas` (label), `nuclear_charge`, `electrons_per_atom`, `number_density_m3`, `wavelength_um` (array) | `refractivity` = n − 1 at each wavelength (array) | matter/helium-refractivity-1976 |
| `dielectric.liquid_index_from_gas` | `substance` (label), `gas_number_density_m3`, `gas_wavelength_um` and `gas_refractivity` (the gas table, arrays), and one entry per question of `liquid_temperature_k`, `liquid_number_density_m3`, `wavelength_um` (arrays) | `refractive_index` of the liquid for each question (array) | matter/noble-liquids-clausius-mossotti-1969 |
| `dielectric.condensed_dispersion_from_gas` | `substance`, `phase` (labels), the gas table as above, `reference_wavelength_um`, and one entry per question of `temperature_k`, `reference_index` (the condensed phase's index at the reference wavelength at that temperature), `wavelength_um` (arrays) | `refractive_index` of the condensed phase for each question (array) | matter/noble-condensed-dispersion-1969 |
| `gas.refractivity_extrapolation` | `gas` (label), `known_wavelength_um` and `known_refractivity` (a table at longer wavelengths, arrays), `wavelength_um` (shorter wavelengths asked, array) | `refractivity` = n − 1 at each wavelength asked (array) | matter/gas-dispersion-vacuum-uv-1976 |
