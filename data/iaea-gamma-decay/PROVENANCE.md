# IAEA LiveChart decay radiation (ENSDF)

| files | content | source |
|---|---|---|
| `decay_radiation_gamma/<nuclide>_gamma.csv` (32 nuclides) | one row per gamma transition in the decay of the parent: energy and uncertainty (keV), intensity per 100 decays, the energies of the levels it connects, multipolarity, parent and daughter | IAEA Nuclear Data Section, LiveChart of Nuclides data API (`fields=decay_rads&rad_types=g`), extraction date 2026-12-16 (column `Extraction_date`); the content is ENSDF, with the evaluators and literature cut-off date in the last columns of each file |
| `ground_states/<nuclide>_ground_state.csv` (32 nuclides) | ground-state properties of the parent: half-life, decay modes, Q values, atomic mass (AME) | the same API, `fields=ground_states` |

Supplied to this project by the repository owner on 2026-12-16 (Uploads/06_iaea-gamma-decay-data/);
byte-for-byte copies. The X-ray files of the same upload are not vendored.

Gamma energies in ENSDF are evaluated: weighted averages of published measurements chosen by the
evaluator, not calculations. Level energies in the same files are the evaluator's least-squares fit
to the gamma energies and are not independent of them. Rows with an empty uncertainty (the nominal
511 keV annihilation entries) are skipped by the evals.

sha256 of each file used by an eval is recorded in that eval's eval.yaml.
