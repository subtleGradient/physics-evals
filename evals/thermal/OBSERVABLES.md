# Observables of the thermal pack

Same columns as [../OBSERVABLES.md](../OBSERVABLES.md). Field names carry their units (CGS where the sources are CGS). Add rows at the end.

| observable | inputs (main) | outputs | evals |
|---|---|---|---|
| `radiation.elementary_charge_from_constants` | `stefan_constant_erg_cm2_s_k4`, `wien_displacement_cm_k` (λ_max T), `gas_constant_erg_mol_k`, `faraday_constant_emu_mol` | `elementary_charge_esu`: the charge of one monovalent ion | thermal/radiation-constants-to-electron-charge |
