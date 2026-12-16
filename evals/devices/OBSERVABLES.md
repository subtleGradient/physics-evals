# Observables of the devices pack

Same columns as [../OBSERVABLES.md](../OBSERVABLES.md). Field names carry their units. Add rows at the end.

| observable | inputs (main) | outputs | evals |
|---|---|---|---|
| `circuit.discharge_wavelength` | `inductance_h` (array): inductances through which one condenser of unknown capacity is discharged | `wavelength_m` (array), a common factor free | devices/hist-condenser-discharge-wavelength |
| `circuit.coupled_wavelengths` | `primary_inductance_h`, `secondary_inductance_h`, `mutual_inductance_h`; `primary_wavelength_m`, `secondary_wavelength_m` of each circuit alone | `longer_wavelength_m`, `shorter_wavelength_m` of the coupled pair | devices/hist-coupled-circuit-wavelengths |
| `circuit.natural_frequency` | `inductance_h`, `capacitance_f` | `frequency_hz` of the oscillating discharge | devices/hist-tesla-oscillator-frequency |
| `cyclotron.resonant_wavelength` | `magnetic_field_gauss`, `charge_to_mass_esu_per_g` | `resonant_wavelength_m`: free-space wave length of the oscillator in step with the ions | devices/hist-cyclotron-resonance |
