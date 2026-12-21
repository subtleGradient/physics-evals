# Hyperslice: the evals, "ho hum, whatever" vs "WOAH, THAT DUDE IS A TOTAL BADASS" (2026-12-20 21:50)

Source: [[theories/aylott/aylott-project-plan|aylott-project-plan]]
Also: [[docs/BLESSED|BLESSED]] · [[scoreboard/FINDINGS|FINDINGS]] · [[log/2026/12/2026-12-20-2108-golf-asymmetric-tensor-vs-aylott/2026-12-20-2108-golf-asymmetric-tensor-vs-aylott|previous golf run]]

**Finding in one sentence.** You can't call an eval badass on its own. Badass describes a *set* of passes
that one cheap mechanism earns across sectors where the theory's class was expected to fail. For a unified
field built from an elastic medium (Aylott), that set has three parts: the Lorentz null tests that killed every
elastic ether, the cross-sector equivalence tests, and `cross/big-g-matter-wave`, which no theory on the board
answers.

## Provenance

- HEAD `405303ea` (branch `aylott-lean`, clean). I didn't run anything new. The counts come from the results on
  disk: `raw/pass_matrix.py` produces `raw/pass_matrix.txt`. They cover non-fixture rows, with engineering rows
  counted separately. Each count is the strict verdict from the last run of that row, so different rows may come
  from different dates.
- Hyperslice Junior with some adversarial testing. The slices are my judgment and nobody has validated them
  independently. Treat the tiers as hypotheses for the PM, not as a taxonomy.
- `evals/` is not moved or edited. The harness keys on pack paths, so this note organizes the evals without
  touching the directory.

## Phase 1 · The hyperblob

All 165 evals, plus every eval that isn't there (`evals/PLANNED.md`, 210 more). Target: the region where a
pass by one simple, unified implementation would make an expert say *woah*.

## Phase 2 · Slices

| # | razor | blob A (ho hum) | blob B (badass) | evidence |
|---|---|---|---|---|
| S1 | **Crowding**: how many rows already pass | ≥ 6 non-oracle passes | 0–1 passes | lorentz/vacuum-dispersion 13 P; SN Hubble diagrams 12 P; Bell 8–10 P; `cross/big-g-matter-wave` 0 P of 138 |
| S2 | **Knobs**: does the eval let you calibrate on it | fitted per eval (H0/M on SN, V and η on Bell, 7 numbers on Innsbruck) | zero inputs beyond the question | Aylott fits 12 apparatus numbers across 5 evals |
| S3 | **Sector count** in one calculation | one force or one sector | two or more forces have to agree | big-g (QM × gravity), free-fall (EM/strong binding × gravity), GW170817 (gravity × light), muonic Lamb (EM × nuclear radius), primordial He (weak × strong × expansion) |
| S4 | **Input vs output** | the constant is given | the constant is *asked* | α, m_p/m_e, ρ_Λ, Higgs/top masses, gauge unification: no blessed row passes any of them |
| S5 | **Consensus status** | the consensus passes | the consensus fails it (anomaly) or declines it (too hard) | SH0ES: no blessed pass; SPARC RAR: no blessed pass; nuclear pack: 0 passes by anyone |
| S6 | **Class prior** (the chirality slice) | your theory class passes it for free | your class has historically died on it | `ether-rigid` FAILs light-speed-isotropy, electron-isotropy and Ives–Stilwell; `ether-lattice` FAILs both vacuum-dispersion evals |
| S7 | **Reuse**: does the pass come from machinery already paid for | new module, new postulate | the same primitive is reused | plan §"What we are testing": 8/eval vs 18 + 1/eval |
| S8 | **Era of the answer** | pre-1930 tables (Principia, Cavendish, Hertz) | post-1975 precision | any theory with the right Newtonian/Maxwell limit passes the first group |

### The wall (unsliceable → orthogonal hallway)

I tried to put each *eval* in A or B and kept failing. `lorentz/light-speed-isotropy` is ho hum for general
relativity (S6-A) and fatal or heroic for an elastic medium (S6-B). `particle/tau-mass` is the loneliest kind of
cell (S1-B, S4-B), and its one passer is `koide`, which is numerology. **Badass is not a property of an eval.**
It belongs to the product (eval × theory class × bits spent). The orthogonal hallway is the description-length
axis the repo already has: a pass counts as badass only when its marginal cost in bits is roughly zero and
its machinery is shared (S2-B ∧ S7-B).

### Inversion tests

- **Flip S1:** is an empty column automatically good? No. Lonely cells attract numerology (`koide` on the tau
  mass; `multiple-point-principle` on the top mass). A lonely pass that needs a knob of its own goes to **ho hum,
  suspicious**.
- **Flip S8:** are old table-top evals boring? To pass, yes. To fail, never. They are the floor, and a unified
  theory that misses Cavendish or Principia is finished. So they become *table stakes*, not ho hum.
- **Flip S5:** is it badass to "fix" an anomaly? Only if you avoid breaking its mirror. MOND-family rows pass the
  RAR (`sparc-rar-binned`: aest, fluid4d, mond, …) and fail the Bullet Cluster. ΛCDM does the reverse. The badass
  cell is the **pair**.

### Punnett square (S1 crowding × S3 sectors), with S2/S7 as the gate

| | one sector | several sectors in one calculation |
|---|---|---|
| **crowded** | **T1 Table stakes** | **T3 Unification filters** |
| **lonely** | **T2 Heroic grind / anomalies** | **T4 WOAH** |

Gate: a cell in T3 or T4 that a dedicated knob or a dedicated postulate passes drops to T0.

## Phase 4 · Taxonomy

### T0 · Ho hum, whatever (crowded and knob-friendly, or not counted)

`cosmology/*-nodes`, `des-*`, `pantheonplus`, `union3-nodes`, `*-bao` (shape), `cosmic-chronometers`,
`cmb-temperature`, `supernova-*`, `galaxies/slacs-light-vs-matter`, `galaxies/kmos3d-peak-speed`,
`dynamics/solar-system-extra-acceleration`, `dynamics/g-dot`, `lorentz/vacuum-dispersion-*` *for Lorentz-invariant
classes*, and all of `quantum/bell-*` and `ghz-*` (8–10 passes, calibrated per run). Not counted:
`tolman-*`, `wide-binaries-*`, `radiation/compton-cross-section-xcom`.

Aylott's current four derived cells all sit here. That's honest: v0.2's README says its numbers *are* quantum
theory's. The mechanism is interesting, but the scoreboard can't tell it apart from quantum theory.

### T1 · Table stakes (ho hum to pass, game over to fail)

`mechanics/*`, `electromagnetism/inverse-square-*`, `units-ratio-light-speed`, `hertz-wave-speed-air`,
`stellar-aberration-1729`, `fizeau-drag-1886`, `gravity/*` (redshift, deflection, Shapiro, perihelion, gyroscopes,
shadows), `lorentz/light-speed-isotropy`, `electron-isotropy`, `time-dilation-ives-stilwell`.
**Chirality:** for an elastic-medium theory, the last three lorentz rows plus `vacuum-dispersion-*` and
`dynamics/preferred-frame-gravity` move to **T4**. Kelvin and MacCullagh's elastic aethers died on them, and the
repo's `ether-rigid` and `ether-lattice` rows still fail them.

### T2 · Heroic grind / anomalies (lonely, one sector; impressive but not unification)

- *Too hard for the consensus*: `atomic/helium-*`, `heliumlike-*`, `sodium-*`, `mercury-lande-g`,
  `valence-electron-ionization`, all of `nuclear/*` (0 passes by anyone), `matter/*-dispersion*`,
  `noble-liquids-*`, `helium-refractivity`, `particle/regge-trajectories`, `parton-sums`, `hadron-mass-relations`,
  `three-jet-energy-sharing`, `radiation/k-alpha-x-ray-lines`, `alpha-decay-half-lives`,
  `electromagnetism/triboelectric-*`.
- *Anomalies*: `cosmology/shoes-distance-ladder` (Hubble tension), `galaxies/sparc-*`, `lensing-*`,
  `kids-lensing-rar`, `galaxies/bullet-cluster-2006`. These get promoted to T4 when one rule passes the RAR and
  the Bullet Cluster together.

### T3 · Unification filters (crowded, but two sectors must agree; most alternatives die here)

`lorentz/free-fall-universality` (EM and strong binding energy fall alike), `dynamics/llr-nordtvedt` (gravitational
binding energy falls alike), `dynamics/gw170817-speed` and `gw170817-shapiro-delay` (gravity and light share
one cone), `lorentz/gw-polarization` (tensor only), `lorentz/fine-structure-drift`,
`electromagnetism/quantum-hall-graphene-gaas-2011` (h/e² is the same in two materials),
`particle/neutrality-of-matter-sf6` (q_p + q_e = 0), `particle/lepton-universality`, `atomic/muonic-*-lamb-shift`,
`cross/primordial-helium`, `electromagnetism/casimir-parallel-plates-2002`, `compton-shift-1923`,
`photoelectric-millikan-1916`, `stern-gerlach-1922`, `gyromagnetic-barnett-1915`, `dynamics/binary-pulsar-*`,
`dynamics/gw250114-ringdown`.

### T4 · WOAH (lonely × several sectors × zero knobs × shared machinery)

| eval | why | passes today |
|---|---|---|
| `cross/big-g-matter-wave` | a quantum phase in a gravitational field: one calculation, two blessed cores. BLESSED.md calls it "the plainest place for a unified theory to earn a pass of its own" | 0 rows |
| `particle/gauge-coupling-unification` | three forces meet in one coupling | 0 (2 FAIL, 1 TENSION) |
| `atomic/fine-structure-constant` | α as an output | 0 |
| `atomic/proton-electron-mass-ratio` | strong scale ÷ electroweak scale | 0 |
| `cosmology/dark-energy-density` | vacuum energy: the famous 10¹²⁰ embarrassment | 0 (4 FAIL) |
| `mechanics/cavendish-earth-density-1798` | G is not an input | 1 (`newton-earth-density-guess`) |
| `particle/higgs-mass`, `top-mass`, `w-mass` | masses without being told | MPP/spectral on top only |
| `particle/colour-factors` | C_A = 3, C_F = 4/3 as the *structure* of the medium, not an input | 1 (`standard-model`, from SU(3) assumed, not derived) |
| `cross/white-dwarf-mass-radius` | quantum degeneracy against gravity | slot, no data |
| pair `galaxies/sparc-rar-binned` + `bullet-cluster-2006` | both sides of the missing-mass chirality | no row passes both |
| *for an elastic medium*: `lorentz/*-isotropy`, `ives-stilwell`, `vacuum-dispersion-*`, `dynamics/preferred-frame-gravity`, `lorentz/gw-polarization` | the old killers of elastic aethers | aylott: not attempted |

## Phase 5 · Adversarial review of the tiers

- *Pass counts depend on which rows exist.* A pack full of cosmology alternatives looks crowded because people
  like writing them. S1 measures the board's demography as much as difficulty. **Mitigation:** S6 (class prior)
  is the more reproducible razor.
- *T4 constants are a magnet for numerology.* Without the S2/S7 gate, T4 rewards Koide-style fits. The gate is
  mandatory: a T4 pass must change no knob bits and must reuse a primitive charged by at least two other passes.
- *T3 vs T1 is the least reliable slice.* `gw170817-speed` is one sector (gravity) in GR's eyes and two (gravity
  vs light) in a medium's eyes. Two independent slicers would disagree here. Re-test in Pro mode before
  using it to allocate budget.

## The badass thing: a unified field, built the way the plan says

The ambition: one simple mechanism for EM, gravity, the weak force, the strong force and quantum correlations.
The plan's rule binds it: "promote a combination into Aylott only when one common set of assumptions explains
why its parts belong together", and a dispatcher keyed on eval ID is forbidden. So the unification has to be a
**single equation of motion for the medium**, with every pass charged against it.

### The hinge

README §4 says what's still open: *"The weight (projected displacement) is not derived from equations of
motion."* That gap is also the unification's entry point. If the **same** elastic wave equation that gives
Lambert weighting at a clamped end also carries transverse waves at one speed c for every excitation, then:

1. light is the medium's transverse wave (EM pack, T1),
2. one c for all modes and no rest frame in the low-energy limit is emergent Lorentz invariance (lorentz pack,
   which moves from T4-for-ethers to a pass), and
3. strain of that medium is an acoustic/effective metric (analog gravity), so gravity is the same object
   (gravity and dynamics packs, T1/T3).

Each step reuses the medium already paid for. That's the 18 + 1-per-application economics the plan describes.

### Rungs (each one a Round in the plan's format: frozen SHA, worktree per branch, 1 h / 20 scored proposals, a disconfirmation test)

| rung | branch suffix | assignment | disconfirmation (how it dies) | tier it buys |
|---|---|---|---|---|
| R1 | `eom` | Write one wave equation for the medium (Lean, `Aylott/Medium.lean`). Derive the Lambert ½cos weight at a clamp from it, so C4(ii) stops being a postulate | the weight comes out cos² or needs a new clause; then C4 stays postulated and R2+ build on sand | none on the board; −1 postulate |
| R1′ | `split`, `sorkin`, `context` | Finish the quantum pack's six `todo` cells with the *same* clamp primitive (plan's `split` branch). Sorkin needs I₂ ≠ 0 but I₃ = 0. A classical additive measure gives I₂ = 0, so the chain has to reproduce pairwise (Born) interference for many paths, not just binary signs | any of the six needs a new primitive, or the multipath chain gives I₂ = 0 | T0 → coverage, reuse evidence |
| R2 | `light` | Transverse waves of R1's equation: `hertz-wave-speed-air`, `units-ratio-light-speed`, `inverse-square-*`, `stellar-aberration`, `fizeau-drag` | Fizeau drag coefficient ≠ 1 − 1/n² without a fitted drag knob | T1 |
| R3 | `lorentz` | Show that all excitations, the clamps included, share one c, so a moving lab can't see the medium. Run the whole lorentz pack | any isotropy or Ives–Stilwell FAIL, or vacuum dispersion above LHAASO's bound: the `ether-rigid` / `ether-lattice` fate | T4-for-this-class |
| R4 | `strain` | Gravity as an effective metric of medium strain: redshift, deflection (needs the factor 2: scalar strain alone gives Nordström's 0), Shapiro, perihelion, then `gw170817-speed`, `gw-polarization` | an elastic solid carries a longitudinal (breathing) mode, and `gw-polarization` forbids it. This is the sharpest early kill test, so run it first in R4 | T1 + T3 |
| R5 | `matterwave` | `cross/big-g-matter-wave`: a matter wave (R1′'s medium end) in R4's strain. No other row on the board can answer it | the phase needs a new coupling constant beyond G | **T4, own pass** |
| R6 | `defects` | Charges as topological defects of the director field: quantization gives `neutrality-of-matter-sf6`, and a 3-fold internal symmetry gives `colour-factors` | charge comes out continuous, or the group isn't SU(3)'s Casimirs | T3/T4 |
| R7 | `challenge` | Independent of every author: try to break R3/R4 with the smallest counterexample, and price the bits each rung added | — | the plan's adversarial deliverable |

Each rung reruns the prior rungs' evals with the new shared piece disabled (plan §5 "Recombine"), and reports the
ThingBadness vector from the previous golf note: FAIL, neither, closeness, knob bits, description bits, fit-rank,
cannot-fail cells and postulate count.

**Honest odds.** Every elastic-aether unification since 1839 died at R3 or R4. The pilot counts as a success
either way, by the plan's own exit criterion: "a measured gain or a sharply bounded failure". If R4's breathing
mode can't be removed without a postulate, that's a clean, publishable *no*, and it costs one round, not a
career. The weak force and the masses (T4's `gauge-coupling-unification`, Higgs/W/top) are deliberately
not on the ladder. Nothing here buys them yet, and trying for them now would be numerology.

### First decision for Tom / the PM

Launch **R1 `eom`** and **R4's `gw-polarization` kill test** in parallel. R1 decides whether the medium has a
derivable dynamics at all. The R4 kill test decides cheaply whether an elastic medium can be gravity. If both
survive, R5 (`big-g-matter-wave`) is the first cell where Aylott could earn a pass no other theory has.
