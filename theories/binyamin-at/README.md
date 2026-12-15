# Asymmetric Metric-Tensor (Binyamin): minimal extraction

This directory turns formulas that Binyamin's manuscripts and Lean library
**state** into answers to the suite's capability questions. Nothing is repaired,
completed or improved. Every formula carries a permalink to the line that
states it, at upstream commit
[1e07bee](https://github.com/lilalittle/asymmetric-tensor/tree/1e07bee2e765b237301ef8e69491dc4f3957f010).

Rules the extraction followed:

1. **Only what is written.** If the sources give no formula for an observable,
   the theory makes no prediction there. The leaderboard shows that as "no
   prediction", which is different from failing.
2. **Two statements, two variants.** Where the sources state two inequivalent
   things about the same object, each is a variant and the leaderboard prices
   both. Today that is the static metric: `isotropic` (Preprint Sec. 3.1 and
   the Lean library) and `areal` (Cheat Sheet, "Rosetta" section).
3. **His numbers are his.** Where he quotes a value for a quantity of his own
   model (R_h0 ≈ 4200 Mpc), it is a fixed input, visible in `parameters.d/`.
   Where he fits a quantity to data (the CLE scale K), it is a free parameter
   and the harness fits it.
4. **Judgement calls are written down** in the docstring of each
   `cap_<domain>.py`, next to the permalinks.

## What was extracted

| domain | file | what the sources state | what they do not state (no prediction) |
|---|---|---|---|
| solar system | `cap_solar.py` | the static metric of a point mass in two forms; Lorentz-factor time dilation; a null Michelson–Morley result; composition-independent free fall | frame dragging, the Nordtvedt effect, photon dispersion, preferred-frame parameters |
| strong field | `cap_strong.py` | gravitational radiation is the longitudinal wave of the symmetric sector and travels at c | any two-body or radiation-reaction formula |
| cosmology | `cap_cosmology.py` | the CLE distance law d_L = (1+z) K [z/2 + ln(2z+1)/4]; BAO distances; H = H₀(1+z) | an expansion history from the metric; the sound horizon; the CMB |
| galaxies | `cap_galaxies.py` | a₀(z) = c²/(2π R_h0 (1+z)); Newtonian above a₀, flat with v⁴ = a₀ G M below | a lensing law (only "proportional to" an integral) |
| atoms | `cap_atomic.py` | E_n = Z² α² mₑc²/2n² with the electron mass; a closure for two-electron ground states | fine structure, Lamb shift, excited two-electron levels, many-electron atoms |
| particles | `cap_particle.py` | α_s(E) = mₑc²/E; m_π = 2mₑ/α; the electroweak scale chain giving m_H = v/2 | the R ratio, hadronic cross-sections |
| nuclei | `../binyamin-at-tabulated` | 25 printed per-nuclide energies and radii (the model has no formula in Z and N; each nucleus is built by hand in a script) | every other nuclide |
| laboratory | none | a Maxwell relaxation time is asserted for the vacuum; it is not held to the spectra of supercooled liquids | everything |

## Known second readings that are not variants (yet)

- A second clock law (frequency ∝ α_s², Cheat Sheet L2153–L2155) that would
  double the gravitational redshift.
- A second ground-state formula for one-electron ions (Cheat Sheet L4031),
  available through the option `hydrogenic_ground_state: compliance`.
- One length K for both cosmology and galaxies, instead of the quoted R_h0.

Each would add rows to the leaderboard. They are listed so that the author can
say which readings are his.

## For the author

The fastest way to improve this theory's standing is not to argue with a
verdict but to change one of three things and re-run:

- `python3 -m pe explain binyamin-at@isotropic mercury-perihelion` shows the
  number, the route and the pull. Choosing the areal metric turns that cell
  green and costs 54 declarations in the Lean library (see the earlier audit).
- Every "no prediction" is an invitation: state a formula, add it to the
  matching `cap_<domain>.py` with its source, and the eval will score it.
- Every free parameter and fixed input is counted. A derivation that removes
  one is visible on the leaderboard the same day.
