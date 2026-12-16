# Observables of the thermal pack

Same columns as [../OBSERVABLES.md](../OBSERVABLES.md). Field names carry their units (CGS where the sources are CGS). Add rows at the end.

| observable | inputs (main) | outputs | evals |
|---|---|---|---|
| `radiation.elementary_charge_from_constants` | `stefan_constant_erg_cm2_s_k4`, `wien_displacement_cm_k` (λ_max T), `gas_constant_erg_mol_k`, `faraday_constant_emu_mol` | `elementary_charge_esu`: the charge of one monovalent ion | thermal/radiation-constants-to-electron-charge |
| `phase.coexistence_slope` | see [../matter/OBSERVABLES.md](../matter/OBSERVABLES.md): `temperature_k`, `latent_heat_j_kg`, `volume_change_m3_kg` | `vapour_pressure_slope_pa_k` | thermal/hist-latent-heat-steam (and matter/water-clausius-clapeyron) |
| `phase.vapour_specific_heat` | `temperature_k`, `latent_heat_cal_g`, `latent_heat_slope_cal_g_k` (dL/dT along the boiling curve), `liquid_specific_heat_cal_g_k`, `vapour_volume_cm3_g`, `liquid_volume_cm3_g`, `vapour_expansion_cm3_g_k` and `liquid_expansion_cm3_g_k` (at constant pressure) | `vapour_specific_heat_cal_g_k`: specific heat of the saturated vapour at constant pressure | thermal/hist-steam-specific-heat |
| `heat.mechanical_equivalent_from_gas` | `specific_heat_constant_pressure_cal_g_k`, `molar_mass_g_mol`, `gas_constant_erg_mol_k`, `sound_speed_cm_s`, `temperature_k` | `erg_per_calorie`: the work equivalent to one calorie | thermal/hist-mechanical-equivalent |
| `brownian.charge_per_mol` | `electrolysis_charge_per_mol_esu`: the charge of a gram-equivalent in electrolysis | `brownian_charge_per_mol_esu`: the combination (4/π) R T (v₁+v₂)₀ τ / (F (mean \|Δx\|)²) measured on a drop in a gas | thermal/hist-brownian-charge-per-mol |
| `ions.drift_pressure_over_diffusion` | `electrolysis_charge_per_cm3_esu`: the electrolytic charge for as many hydrogen atoms as a cubic centimetre of gas has molecules | `ion_drift_pressure_over_diffusion_esu_cm3`: drift velocity per unit field × gas pressure / coefficient of diffusion, for gaseous ions | thermal/hist-ion-diffusion-charge |
