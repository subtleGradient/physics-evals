# Observables of the matter pack

Same columns as [../OBSERVABLES.md](../OBSERVABLES.md). Field names carry their units (SI, per kilogram).

| observable | inputs (main) | outputs | evals |
|---|---|---|---|
| `phase.coexistence_slope` | `temperature_k`, `latent_heat_j_kg` (heat absorbed per kilogram going from the dense phase to the dilute one), `volume_change_m3_kg` (dilute minus dense) | `vapour_pressure_slope_pa_k` = dp/dT along the coexistence line | matter/water-clausius-clapeyron |
| `fluid.sound_speed` | `temperature_k`, `pressure_pa`, `density_kg_m3`, `cp_j_kg_k`, `cv_j_kg_k`, `thermal_expansion_per_k` = −(1/ρ)(∂ρ/∂T)_p | `sound_speed_m_s` (low frequency, small amplitude) | matter/water-sound-speed |
| `viscoelastic.shear_loss_peak` | `liquid` (label), `temperature_k` (array), `viscosity_over_shear_modulus_s` = η/G∞ at each temperature (array) | `shear_loss_peak_frequency_hz` (array): frequency, not angular frequency, of the maximum of G″ | matter/glass-maxwell-loss-peak |

Conventions:

- Specific quantities are per kilogram; temperatures are thermodynamic temperatures in kelvin.
- The fluid questions name no substance; the glass question names the liquid as a label only. A theory is told the state and the measured response functions and
  asked for another measurable; it needs no model of water.
