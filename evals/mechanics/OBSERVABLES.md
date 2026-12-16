# Observables of the mechanics pack

Same columns as [../OBSERVABLES.md](../OBSERVABLES.md). Field names carry their units. Add rows at the end.

| observable | inputs (main) | outputs | evals |
|---|---|---|---|
| `gravity.constant_measured` | `mean_date_year`, `acquisition_span_days` (arrays, one entry per experiment), `method` (labels separated by semicolons) | `g_1e11_si` (array): the value of G each experiment reports, in 1e-11 m3 kg-1 s-2; a common constant is free | mechanics/newtonian-constant |
