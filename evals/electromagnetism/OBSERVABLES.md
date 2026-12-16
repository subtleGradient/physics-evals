# Observables of the electromagnetism pack

Same columns as [../OBSERVABLES.md](../OBSERVABLES.md). Field names carry their units. Add rows at the end.

| observable | inputs (main) | outputs | evals |
|---|---|---|---|
| `light.drag_coefficient` | `refractive_index_squared`, `medium_speed_m_s` (array), `wavelength_m` | `drag_coefficient` (array): x in u = c/n + x w for light along the flow | electromagnetism/fizeau-drag |
