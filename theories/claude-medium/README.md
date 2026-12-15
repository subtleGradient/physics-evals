# One medium, three constitutive laws

A continuum-mechanics model written for this suite, by Claude. It was built the
way `docs/PROCESS.md` describes: start from the right shape, replace one thing at
a time, let a failed eval choose the next step. The variants are the versions.

## What this is and is not

- It is a **closed** model: one action, from which every equation follows.
- Its gravity sector is **not new physics**. Each variant, rewritten in covariant
  language, is a theory already in the literature (table below). What is new
  here is the continuum reading that orders them on one ladder, and the fact
  that it is scored next to the standard theories on the same tests.
- **What the code derives and what it quotes.** `medium.py` answers the static,
  homogeneous and weak-field questions from the laws stated there: the line
  element of a point mass (from which the harness computes orbits, light
  deflection, time delay, redshift, geodetic precession and the shadow), the
  expansion rate, the weak-field response and its effect on a planetary orbit.
  Answers about moving sources and radiation (frame dragging, post-Keplerian
  parameters, wave speed and polarisation, the post-Newtonian parameters of the
  elastic variant) are general relativity's results, quoted under the
  equivalence stated for each variant. Every quoted answer is marked with
  `ctx.assume` and listed in `results/DETAILS.md`.
- It says **nothing** about atoms, nuclei or particles. It makes no prediction
  there and earns nothing there.
- It does not derive any constant of nature.

## The medium

Space is filled by a medium. At each point it has

| field | continuum meaning |
|---|---|
| `v^i(x, t)` | flow velocity |
| `h_ij(x, t)` | material metric: the rest distances between neighbouring elements (the strain state) |
| `N(x, t)` | signal-speed factor: how fast excitations propagate, in units of c |

**Postulate 1 (one line element).** Every ruler, clock and light ray is an
excitation of the medium, and all of them measure

    ds² = −N² c² dt² + h_ij (dx^i − v^i dt)(dx^j − v^j dt).

Nothing couples to the medium in any other way. Consequences, not further
assumptions: bodies of different composition fall alike; a laboratory moving
through the medium cannot detect its motion locally, because the line element
is locally that of special relativity; light does not disperse, because the
medium has no grain.

**Postulate 2 (no reference configuration).** Relabelling the material points
costs no energy. The medium is not a solid with a preferred shape: only the
part of the strain that cannot be removed by moving material points, its
*incompatibility*, stores energy. In three dimensions the incompatibility of
h is its curvature R(h) (Kröner).

**Postulate 3 (an action, second order in time).** The kinetic energy is
quadratic in the rate at which the strain changes as seen by the flow,

    K_ij = (1/2N) (∂_t h_ij + D_i v_j + D_j v_i),

which vanishes when the strain is simply carried along.

## The ladder

### river (v1): only the flow is dynamical

N = 1, h flat. The medium is a pressureless potential flow falling in its own
Newtonian field: `∂_t v + (v·∇)v = −∇Φ`, `∇²Φ = 4πGρ − Λc²`.

- Around a mass the stationary inflow is `v² = 2GM/r`. Put into Postulate 1
  this is the Schwarzschild solution in Painlevé–Gullstrand form, exactly. So
  the river passes every test of the static field of one mass.
- The field equation is elliptic. **Nothing propagates**: no gravitational
  waves, no orbital decay. Potential flow has no vorticity: **no frame
  dragging**. These are the evals that retire it.
- Homogeneous flow `v = Hx` gives the Friedmann equation for matter and Λ.

### elastic (v2): flow and strain are dynamical, N = 1 is rigid

    L = (c⁴/16πG) √h [ (K_ij K^ij − K²)/c² + R(h) − 2Λ ] + L_matter

Kinetic energy in the strain rate seen by the flow; potential energy in the
incompatibility of the strain; Λ a uniform tension.

- These are Einstein's equations in unit-lapse form. Transverse-traceless
  ripples of the strain travel at c and carry the quadrupole radiation of
  binaries; a rotating mass drags the flow.
- Because N is not varied there is no Hamiltonian constraint. The quantity the
  constraint would have set to zero is instead conserved along the flow and
  gravitates as pressureless matter. **A cold, dark, non-particle component is
  a constant of integration of the medium.** Its amount is an initial
  condition; the model does not predict it.
- Cosmology is ΛCDM's expansion history with Ω_m = ordinary matter + that
  constant.

### capillary-simple (v3a) and capillary (v3b): N is dynamical too

N is varied (the Hamiltonian constraint returns, the integration constant
goes), and the medium stores energy in gradients of N. With N = 1 + Φ/c² and
g = |∇Φ|, the stored energy is (a₀²/8πG) F(g²/a₀²): quadratic for g ≫ a₀, which
is Newton and Einstein, and cubic for g ≪ a₀. Then `∇·(μ(g/a₀) ∇Φ) = 4πGρ`,
μ = F′: below a₀ the pull of a mass falls as 1/r and rotation curves are flat
with v⁴ = G M a₀.

- The crossover function is a constitutive choice. The simplest,
  μ(x) = x/(1+x), leaves a constant extra pull ≈ a₀ at high acceleration.
  **It fails the Mercury eval** (the perihelion regresses by about 1.3″ per
  century for a₀ = 10⁻¹⁰ m/s²). That is v3a.
- v3b uses a crossover whose correction to the field of an isolated Sun dies
  as exp(−√(g/a₀)). This is the empirical function that McGaugh, Lelli and
  Schombert (2016) fitted to the SPARC galaxies. **Passing the SPARC evals with
  it is therefore a fit, not a prediction**: on the galaxy evals this variant
  is the `mond@rar` baseline to twelve digits. Only the lensing evals are
  independent of that fit (it passes one and fails the one declared open).
- **The solar system is not settled for v3b.** The Sun is not isolated. For
  laws of this class the Galaxy's field (about 2 a₀ here) induces an anomalous
  quadrupole in the inner solar system that does not vanish for fast
  crossovers, and published analyses of Cassini ranging constrain it tightly
  (Milgrom 2009; Blanchet and Novak 2011; Hees et al. 2014, 2016; cited from
  memory, none of them is in the uploaded data, so no eval tests it). The
  code's perihelion answer neglects the external field and says so. Until that
  eval exists, assume v3b is in trouble there.
- There is no cold component. On cosmological scales the only thing that
  dilutes as volume is ordinary matter, so Ω_b is confined to the
  nucleosynthesis range. **This variant is expected to fail the supernova and
  BAO evals**, and that failure is the honest price of v3.

## What each variant is, in the literature

| variant | covariant statement | prior art |
|---|---|---|
| river | Schwarzschild in Painlevé–Gullstrand coordinates; Newtonian cosmology | Painlevé 1921; Gullstrand 1922; Hamilton & Lisle 2008 |
| elastic | general relativity with unit lapse: Einstein's equations plus irrotational dust | the canonical variables are those of Arnowitt, Deser & Misner 1962; dust as the integration constant of the missing constraint is Mukohyama 2009 (projectable Hořava gravity at λ = 1) and Chamseddine & Mukhanov 2013 (mimetic dark matter) |
| capillary | general relativity plus a function of the acceleration of a preferred foliation | Bekenstein & Milgrom 1984 (AQUAL); Blanchet & Marsat 2011 (khronon MOND) |
| Postulate 2 | curvature as incompatibility of strain | Kröner 1981; Kleinert 1989 |

## How the decisions differ from Binyamin's model

Described from the earlier audit of his sources at upstream commit 1e07bee
(its wording is used for the first row); see `theories/binyamin-at` for
permalinks.

| question | Asymmetric Metric-Tensor | this model |
|---|---|---|
| What defines the theory? | Tensor identities and three different divergence laws in different documents | One action; its Euler–Lagrange equations |
| Field variables | One asymmetric 4×4 tensor: symmetric part for gravity and stress, antisymmetric part for electromagnetism, a scalar α_s | Flow, strain and signal-speed factor of one medium; electromagnetism not included |
| Field of a point mass | Two inequivalent forms in the sources (isotropic in the Preprint and Lean; areal in the Cheat Sheet) | The inflow v² = 2GM/r; one form; equals his areal form |
| Gravitational waves | Longitudinal pressure waves | Transverse-traceless ripples of the strain, at c |
| Why no ether drift? | A contraction mechanism: rods shrink by α_s and interferometry inside the medium cannot see the drift (Preprint L2240) | Postulate 1 |
| Dark sector | a₀ = c²/(2π R_h0), argued from a yield condition, with no free number: a stronger commitment than a fitted a₀ | Either an integration constant (elastic) or a fitted a₀ (capillary). Not both, and neither derived |
| Constants, particle masses, nuclei | Claimed derivations | No prediction |
| Cosmology | A distance law not derived from its metric | The homogeneous solution of the same action |

## Open problems, in the order I would attack them

0. **The external-field quadrupole (capillary).** See above. It is the known
   solar-system test of this class of law, it is not in the suite, and the
   crossover used here may be one that published analyses disfavour (from
   memory, unverified here). The first job
   is the eval; the second is a crossover, or a law, that survives it.
1. **One variant with both.** Elastic has the cold component that cosmology
   needs and no account of galaxies without fitted halos. Capillary has the
   galaxy regularity and no cold component. A single constitutive law with
   both, in three parameters or fewer, would beat the standard stack on the
   leaderboard's cost columns. The known relativistic example is the
   Skordis–Złośnik theory (2021); its continuum reading is the obvious next
   variant.
2. **Halo of the integration constant (elastic).** The cold component is a
   single-stream, irrotational, pressureless fluid, which is not the same as
   collisionless particles. Its distribution around a galaxy has to be
   computed before the elastic variant can answer any galaxy eval.
3. **Caustics (elastic).** With N = 1 the flow from rest at infinity converges
   at the centre of any body that has no horizon. The unit-lapse literature
   knows this problem; the medium needs a small stiffness there (a
   higher-gradient term). Until that is written down, the elastic variant is
   general relativity wherever it has been tested and unfinished inside stars.
4. **Radiation of the N mode (capillary).** The code assumes binaries radiate
   only transverse-traceless waves at accelerations far above a₀. That is
   asserted in the literature for this class of theory and is not derived here.
   The double-pulsar eval is where it would show.
5. **a₀ from Λ.** Numerically a₀ agrees with c²√(Λ/3)/2π to about 30 %. The
   model treats a₀ as free. Deriving the relation, or showing that the medium
   cannot produce it, would each be progress.
6. **Recombination.** The model has no account of the early plasma, so it does
   not predict the BAO ruler or the acoustic scale of the CMB. That is also why
   the elastic variant is not exposed to the Hubble tension: it fits H₀ where
   the standard theory predicts it. For the capillary variant the CMB, the
   growth of structure and galaxy clusters are further tests it is expected to
   fail without a cold component.
7. **Initial conditions of the integration constant (elastic).** Its amount and
   its perturbations are free functions of the initial data. A theory of them
   is needed before "dark matter is a constant of integration" says more than
   "dark matter is whatever it needs to be".
8. **Matter.** Nothing here derives a particle. The suite's atomic, nuclear and
   particle evals are the scoreboard for any attempt.
