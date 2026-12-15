# asymmetric-tensor-areal

A variant of [asymmetric-tensor](../asymmetric-tensor/README.md) for the one place in the gravity pack
where the author's manuscripts (commit `1e07bee`) make two inequivalent statements of one thing: the
static metric around a body.

| | form | where |
|---|---|---|
| main theory | diag(−αs², 1/αs², 1/αs², 1/αs²), Cartesian, "a single scalar constant occupies all three spatial directions" | Preprint Sec. 3.1 and Eq. `unified_matrix`; Lean `U_isotropic_diag` |
| **this variant** | diag(−αs², αs⁻², r², r² sin²θ), spherical | Cheat Sheet "Rosetta Stone", [Eq. `rosetta_metric_matrix`](https://github.com/lilalittle/asymmetric-tensor/blob/1e07bee2e765b237301ef8e69491dc4f3957f010/Continuum%20Mechanics/Cheat%20Sheet%20-%20Condensed.tex#L761) and [its proof section](https://github.com/lilalittle/asymmetric-tensor/blob/1e07bee2e765b237301ef8e69491dc4f3957f010/Continuum%20Mechanics/Cheat%20Sheet%20-%20Condensed.tex#L4092-L4099); the lead's audit also finds it in the Cosmological Lensing preprint, Cavitation Mechanics and Nuclear Geometry |

with αs² = 1 − 2GM/(rc²) in both. They agree along a radial line and differ in the two transverse
directions. The areal form is the Schwarzschild solution, so on every eval of the gravity pack this
variant answers what general relativity answers for a non-rotating body, and the main theory does not:

| | main (isotropic) | this variant (areal) |
|---|---|---|
| Mercury's perihelion | 57.31″/century | 42.98″/century |
| shadow diameter | 16 GM/(c²D) | 2√27 GM/(c²D) |
| light deflection, Shapiro delay, redshift, geodetic precession (first order) | as Einstein | as Einstein |

Everything except the metric is borrowed from the main theory's module (`borrows: [asymmetric-tensor]`):
the scalar admittance, the statements about bodies, light and clocks, the assumption about gyroscopes,
and the abstention on frame dragging. Which metric the model means is its author's decision; this
directory exists so that the scoreboard shows what depends on it.
