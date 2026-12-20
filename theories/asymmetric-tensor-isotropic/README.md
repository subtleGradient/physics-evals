# asymmetric-tensor-isotropic

**Superseded (2026-12-16).** The author has since chosen the areal line element as the canonical metric of a
central field, with Levi-Civita geodesics and γ = β = 1, and scoped the isotropic matrix of Preprint §3.1 to
"homogeneous / locally uniform bulk strain" ([#127](https://github.com/lilalittle/asymmetric-tensor/issues/127#issuecomment-7762833305);
ledger [`../asymmetric-tensor/upstream/tom-fixes.tex`](../asymmetric-tensor/upstream/tom-fixes.tex) L125-L130, L253).
This row keeps the reading of the text pinned at `1e07bee` for the record; it is not his theory any more. It is a
variant (`extends: asymmetric-tensor`), not a hybrid.

A variant of [asymmetric-tensor](../asymmetric-tensor/README.md) for the one place in the gravity pack
where the author's manuscripts (commit `1e07bee`) make two inequivalent statements of one thing: the
static metric around a body.

| | form | where |
|---|---|---|
| main theory | the line element ds² = −αs² c² dt² + αs⁻² dr² + r² dΩ² | Cheat Sheet "Rosetta Stone" ([Eq. `rosetta_metric_matrix`](https://github.com/lilalittle/asymmetric-tensor/blob/1e07bee2e765b237301ef8e69491dc4f3957f010/Continuum%20Mechanics/Cheat%20Sheet%20-%20Condensed.tex#L761), [proof section](https://github.com/lilalittle/asymmetric-tensor/blob/1e07bee2e765b237301ef8e69491dc4f3957f010/Continuum%20Mechanics/Cheat%20Sheet%20-%20Condensed.tex#L4092-L4100)); [Cavitation Mechanics](https://github.com/lilalittle/asymmetric-tensor/blob/1e07bee2e765b237301ef8e69491dc4f3957f010/Cavitation%20Mechanics/Cavitation%20Mechanics.tex#L1165); [Nuclear Geometry](https://github.com/lilalittle/asymmetric-tensor/blob/1e07bee2e765b237301ef8e69491dc4f3957f010/Nuclear%20Geometry/Nuclear%20Geometry.tex#L1047-L1049), which calls it "intrinsically anisotropic between radial … and tangential motion"; [CLE Preprint](https://github.com/lilalittle/asymmetric-tensor/blob/1e07bee2e765b237301ef8e69491dc4f3957f010/Cosmological%20Lensing%20Effect/CLE%20Preprint.tex#L652) |
| **this variant** | the Cartesian matrix diag(−αs², 1/αs², 1/αs², 1/αs²), "a single scalar constant occupies all three spatial directions" | [Preprint Sec. 3.1](https://github.com/lilalittle/asymmetric-tensor/blob/1e07bee2e765b237301ef8e69491dc4f3957f010/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L181-L186) and [Eq. `unified_matrix`](https://github.com/lilalittle/asymmetric-tensor/blob/1e07bee2e765b237301ef8e69491dc4f3957f010/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L199-L204); Lean `U_isotropic_diag` |

with αs² = 1 − 2GM/(rc²) in both. They agree along a radial line and differ in the two transverse
directions. The line element is the Schwarzschild solution; the matrix, read with r = |x|, is not.

**Neither number below was printed by the author.** The manuscripts state the metric (twice, differently)
and geodesic motion; they draw no perihelion advance, no shadow size and no gyroscope precession from
either form. What the two theories answer on those questions are the exact geodesics of the printed
metrics, worked out in this repository, and their cells on the scoreboard carry the flag `implied`
(manifest: `stated: false`).

| | main (line element) | this variant (matrix) |
|---|---|---|
| Mercury's perihelion | 42.98″/century | 57.31″/century |
| shadow diameter | 2√27 GM/(c²D) | 16 GM/(c²D) |
| light deflection, Shapiro delay, redshift, geodetic precession (first order) | as Einstein | as Einstein |

Everything except the metric is borrowed from the main theory's module (`borrows: [asymmetric-tensor]`):
the scalar admittance, the statements about bodies, light and clocks, the assumption about gyroscopes,
and the abstention on frame dragging. Which metric the model means is its author's decision; this
directory exists so that the scoreboard shows what depends on it.
