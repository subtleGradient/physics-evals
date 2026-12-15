# The formal track

`docs/INTEGRITY.md` admits one hole in the harness: a theory can type "γ = 1",
and no code metric can tell whether it was derived. This directory is the first
version of the remedy. A theory states its definitions in Lean 4, proves what
its implementation claims, and three tools tie the pieces together:

    theory text            theorem                    number                  implementation          data
    Theories/T/Defs.lean → Theories/T/Challenge.lean → claims.json          ↔ theories/T/*.py, *.js ↔ evals/
                           proved in Solution.lean     printed by Lean         asked through the
                           judged by comparator        from the registry       harness by crosscheck.py

- **comparator** (Lean FRO) checks that `Solution.lean` proves exactly the
  statements of `Challenge.lean`, with no axioms beyond Lean's three standard
  ones, and that the Lean kernel accepts the proofs. A human reviews the
  statements. Nobody has to review the proofs, which may be written by anyone
  or anything.
- **`EmitClaims.lean`** prints `claims.json` from the same Lean constants the
  theorems are about: the claimed γ and β, the observable factors, and the line
  element sampled at five radii, as exact rationals.
- **`crosscheck.py`** asks each implementation, through the harness, the
  questions the evals ask, and compares the answers with `claims.json`.

## Running it

    formal/run.sh            # everything; about 10 minutes, 7 GB of memory at peak
    formal/run.sh --quick    # build, axiom audit, claims, cross-check; about 1 minute
    python3 formal/crosscheck.py     # the cross-check alone; needs no Lean

The last verified output (2026-12-15, this machine) is at the end of this file.
`run.sh` exits 1 if any line is not PASS.

### Setting up

`formal/setup.sh` (called by `run.sh`) provisions two git-ignored directories and
changes no tracked file.

| needs | where it looks | override |
|---|---|---|
| Lean 4.35.0 (`lean`, `lake`) | `PATH`, else `~/lean-env.sh` | `PE_LEAN_ENV` |
| Mathlib at the revision in `lake-manifest.json`, already built | `~/Uploads/02_asymmetric-tensor-repo/lake/packages`, symlinked as `.lake/packages` and only read | `PE_LAKE_PACKAGES`; online, `lake exe cache get` instead |
| comparator sources (leanprover/comparator 865edc1, with lean4export) | `~/Uploads/23_lean-comparator-sources`, copied to `.tools/` and built (20 s) | `PE_COMPARATOR_SRC` |
| landrun | `tools/bin/landrun` | `PE_LANDRUN` |

Lean 4.35 also ships `lake comparator`, which sandboxes with bubblewrap. It
resolves dependencies inside its sandbox and stops at the symlinked
`.lake/packages`; with a real packages directory it should accept the same
`comparator.json` files. That path is not tested here.

## Layout

| path | what | does a reviewer have to read it? |
|---|---|---|
| `PhysicsEvals/StaticMetric.lean` | eval-owned: line element, γ, β, observable factors, and the theorems that justify the definitions | the definitions, yes; the proofs are checked by Lean |
| `PhysicsEvals/WeakField.lean` | eval-owned: response function ν, Newtonian and deep limits | yes |
| `PhysicsEvals/Calculus.lean` | helper lemmas for proofs; no statement depends on them | no (kernel-checked) |
| `Theories/<T>/Defs.lean` | what the theory states, with pointers to its sources | yes |
| `Theories/<T>/Challenge.lean` | what it must prove; every proof is `sorry` | yes |
| `Theories/<T>/Solution.lean` | the proofs | **no** |
| `Theories/<T>/comparator.json` | theorem names and permitted axioms | yes |
| `Theories/Registry/` | which harness label each claim is about; its own challenge | yes |
| `Controls/` | three cheating solutions the judge must reject | |
| `EmitClaims.lean`, `claims.json` | the registry as JSON; `run.sh` fails if the two differ | |
| `Audit.lean` | axioms of every theorem in the libraries | |
| `crosscheck.py` | Lean's numbers against the implementations' | yes |

Everything here was written by an AI helper on 2026-12-15. No human has read
the "yes" files yet; until one has, the track shows that the pieces fit
together, not that the statements say what the theories' authors mean.

## What is defined

A static, spherically symmetric line element is three functions of
`w = μ/(r c²)` in the theory's own radial coordinate,
`−A(w) c² dt² + B(w) dr² + C(w) r² dΩ²`, as in the capability
`gravity.static_metric`. For a Newtonian-normalised one (`A′(0) = −2`):

    gamma = B′(0)/2            beta = (A″(0)/2 + B′(0) − C′(0))/2

Observable factors, relative to general relativity: perihelion
`(2 + 2γ − β)/3`, light deflection and Shapiro delay `(1 + γ)/2`, geodetic
precession `(1 + 2γ)/3`; Nordtvedt `η = 4β − γ − 3`.

## What is proved

Eval-owned (`PhysicsEvals/`):

| theorem | statement |
|---|---|
| `gamma_reparam`, `beta_reparam` | γ and β are unchanged by every regular change of radial coordinate `r = ρ f(μ/(ρc²))`, `f(0) = 1` |
| `toIsotropic` | the shift `r = ρ + σμ/c²`, `σ = (B′(0) − C′(0))/2`, brings any regular normalised line element to the isotropic post-Newtonian form `A = 1 − 2U + 2βU² + o(U²)`, `B = C = 1 + 2γU + o(U)`, with exactly these γ and β |
| `IsIsotropicPPN.gamma_eq`, `.beta_eq` | on a line element already in that form the definitions return the γ, β written in it |
| `hasDerivAt_radius` | `d/dρ [ρ f(ℓ/ρ)] = f − U f′`, the Jacobian used in the change of coordinate |
| `adapterGamma_eq`, `adapterBeta_eq` | the formulas in `pe/adapters/solar.py` (`_expansion`) reduce to these definitions when `A′(0) = −2` |
| `SatisfiesPPN.perihelionFactor_eq` and four more | the factors printed in `claims.json` (computed in ℚ) are the factors of the line element |
| `observedAcceleration_div_sqrt` | `g_obs/√(g_bar a₀) = ν(y)√y`: the deep limit as stated for ν is the statement about accelerations |

So the definitions of γ and β are not "justified on paper": they are the
parameters of the isotropic post-Newtonian form, and they do not depend on the
coordinate.

Per theory (each line is a theorem in `Challenge.lean`, proved in `Solution.lean`):

| theory | line element stated | proved |
|---|---|---|
| standard | Schwarzschild in isotropic coordinates (what `cap_solar.py` returns) | `ppn`: γ = β = 1; `perihelion` = 1; `deflection` = 1; `areal_ppn`, `harmonic_ppn`: the same in the areal and harmonic radius; `isotropic_is_reparam_of_areal` |
| binyamin-at@isotropic | `A = 1 − 2w`, `B = C = 1/(1 − 2w)` | `isotropic_ppn`: γ = 1, **β = 0**; `isotropic_perihelion` = 4/3; `isotropic_deflection` = 1 |
| binyamin-at@areal | `A = 1 − 2w`, `B = 1/(1 − 2w)`, `C = 1` | `areal_ppn`: γ = β = 1; `areal_perihelion` = 1; `areal_eq_schwarzschild`; `variants_inequivalent`: no change of radial coordinate turns one variant into the other |
| nordstrom | `A = B = C = (1 − w)²` | `ppn`: γ = −1, β = 1/2; `perihelion` = −1/6; `deflection` = 0 |
| claude-medium | river form `−c²dt² + (dr + v dt)²`, `v² = 2μ/r`; two response functions | `river_diagonal`, `river_metric`: with `dT = dt − v dr/(c² − v²)` the river form is the diagonal one, `A = 1 − 2w`, `B = 1/(1 − 2w)`; `ppn`: γ = β = 1; `simple_solves`: the closed form solves `μ(g/a₀) g = g_bar`; `simple_response`, `screened_response`: both limits; `simple_excess`: `g − g_bar → a₀`; `screened_excess_eq`, `screened_excess`: `g − g_bar = g_bar e/(1 − e) → 0` |
| registry | | `registry_sound`: entry by entry, the printed rational functions compute the named line element and it has the printed γ, β |

Every theory also proves `computed`: the rational functions sampled into
`claims.json` are its line element at every rational `w`.

## What is not proved

- **The observable factors.** That geodesics of the isotropic post-Newtonian
  metric give a perihelion advance of `(2 + 2γ − β)/3` times Einstein's, and so
  on, is the textbook result the harness adapter also uses (it cites Will 2014).
  Here the factors are definitions.
- **That `Defs.lean` is the theory.** It is a transcription of the theory's
  sources by a person. The cross-check shows the implementation computes the
  same functions at five radii to 3 × 10⁻¹⁶; the step from the manuscript to
  either is reading.
- **The field equations.** Nothing here derives a line element from an action.
  `river_diagonal` is an identity between quadratic forms, not a solution of
  anything.
- **The response formulas in `crosscheck.py`** are typed a second time in
  Python (`simple_g`, `screened_g`); Lean's real-valued functions cannot be
  executed. The rational line elements are not retyped: they are evaluated by
  Lean.
- **α₁, α₂, α₃, ξ.** A static one-body line element does not contain them.

## What is trusted, and the limits of the judge

Comparator guarantees, for the theorems named in each `comparator.json`: same
statement as the challenge (including every definition the statement uses), no
axiom outside `propext`, `Quot.sound`, `Classical.choice`, accepted by the
kernel. It builds and exports inside a landrun sandbox that can write only
`formal/.lake/`.

`Controls/` holds three solutions that Lean itself compiles without complaint: one
assumes the result as an axiom, one proves a different statement under the
requested name, one quietly redefines the claim. `run.sh` fails unless
comparator rejects each for the expected reason.

Limits of this set-up, stated plainly:

- By default `run.sh` compiles the solutions before judging, and all theories
  share one build directory. That is enough against wrong, overclaimed or
  unfinished proofs. It is not enough against a solution that attacks the build
  directory while it is being compiled. For submissions from an untrusted
  author, judge one pair in a fresh clone: `formal/run.sh --clean --only <T>`.
- The comparator README recommends an additional `systemd-run` wrapper against
  a known landrun weakness with UNIX sockets; it is not used here.
- The kernel's Landlock level (ABI v7) leaves two of landrun's newer
  restrictions unenforced; landrun prints this on every run.

## Adding obligations for a theory

1. `Theories/<T>/Defs.lean`: state the line element as a `StaticMetric`, the
   same three functions on rationals as a `RatMetric`, and the `PPNClaim` the
   implementation returns. Point to the source lines.
2. `Theories/<T>/Challenge.lean`: `computed : metric.ComputedBy metricQ`,
   `ppn : metric.SatisfiesPPN claim`, and anything else the theory's text
   asserts that can be stated; each `:= sorry`. This file and `Defs.lean` are
   what a reviewer reads.
3. `Theories/<T>/Solution.lean`: the same statements with proofs.
   `StaticMetric.satisfiesPPN_of_hasDerivAt` reduces `ppn` to four derivatives.
4. `Theories/<T>/comparator.json`: the theorem names.
5. `Theories/Registry/Defs.lean`: add an entry with the harness labels, and the
   line element to `lineElements`; extend the proof in `Registry/Solution.lean`;
   import the solution in `Theories.lean`.
6. `formal/run.sh --update-claims`, read the diff of `claims.json`, commit.

A theory whose implementation changes its line element, or types a γ its line
element does not have, turns the cross-check red.

## What the first run found

- `theories/standard` returns Schwarzschild in isotropic coordinates, not
  areal as this track was first told. With the areal form in `Defs.lean` all
  fifteen sample comparisons fail (checked). The file states what the code
  computes; the areal and harmonic forms are proved to have the same γ and β.
- `theories/claude-medium/medium.py` (docstring of `static_line_element`) gives
  the static time as `T = t + ∫ v dr/(c² − v²)`. For the form `(dr + v dt)²` the
  sign is minus (`river_diagonal`). The diagonal coefficients, and everything
  computed from them, are unaffected.

## Next obligations

In rough order of value per effort:

1. **Geodesics.** Derive the perihelion factor from the line element: the orbit
   equation for `u = 1/r` of a timelike geodesic, to first order in `μ/(c² a)`.
   That turns `perihelionFactor` from a definition into a theorem and removes
   the first item of "What is not proved". Light deflection and the Shapiro
   delay are the same exercise for null geodesics.
2. **The Friedmann first integral.** For the homogeneous medium of
   claude-medium: `2a″/a + H² = Λc²` implies `H² = Λc²/3 + C/a³`, which is what
   `cosmology.expansion_rate` returns. One ODE lemma; the cross-check then
   covers cosmology.
3. **Wave speed from a quadratic Lagrangian.** For a theory that states a
   Lagrangian for small perturbations, the speed of its plane waves; ties to
   `gw.propagation.lag`.
4. **Dimensional consistency.** A small dimension algebra (ℤ⁵ exponents) so that
   each stated formula is checked to have the dimensions the capability
   declares: the formal twin of the harness's units probe.
5. **Uniqueness of the claim.** Two regular line elements that agree at all
   rational `w` have the same γ and β (density), so a `RatMetric` determines its
   claim.
6. **Response functions over `ℚ`-computable bounds**, so that the second Python
   transcription can go: interval bounds on `exp` and `sqrt` evaluated by Lean.

Material that can be ported with attribution: `empirical/gravity/GravityStress.lean`
in the asymmetric-tensor audit (β for three candidate load laws, the
determinant of the areal form).

## Last verified output

`formal/run.sh`, 2026-12-15, 4 cores, 16 GB, offline; wall time 8 min 4 s; exit status 0.

```
setup: ok (lean 4.35.0, comparator, landrun)
build       PhysicsEvals Theories        PASS
audit       axioms                       PASS (174 theorems, none beyond propext, Quot.sound, Classical.choice)
comparator  BinyaminAT                   PASS (9 theorem(s), axioms: propext, Quot.sound, Classical.choice)
comparator  ClaudeMedium                 PASS (13 theorem(s), axioms: propext, Quot.sound, Classical.choice)
comparator  Nordstrom                    PASS (4 theorem(s), axioms: propext, Quot.sound, Classical.choice)
comparator  Registry                     PASS (1 theorem(s), axioms: propext, Quot.sound, Classical.choice)
comparator  Standard                     PASS (7 theorem(s), axioms: propext, Quot.sound, Classical.choice)
control     AxiomCheat                   PASS (rejected: the proof rests on an axiom that is not on the permitted list)
control     DefinitionSwap               PASS (rejected: a definition the statement depends on differs between challenge and solution)
control     StatementSwap                PASS (rejected: the solution's theorem is not the challenge's statement)
claims      claims.json                  PASS (identical to what Lean prints from Theories.registry)
Static line element: proved in Lean (exact) against returned by the implementation

implementation                  gamma Lean  ppn  metric  beta Lean  ppn  metric          metric max dev  perihelion Lean  harness       deflection Lean  harness
------------------------------  ----------  ---  ------  ---------  ---  --------------  --------------  ---------------  ------------  ---------------  -------  --
standard                        1           1    1       1          1    1               2.2e-16         1                1             1                1        ok
binyamin-at@isotropic           1           -    1       0          -    -2.3436808e-13  2.2e-16         4/3              1.33333333    1                1        ok
binyamin-at@areal               1           -    1       1          -    1               2.2e-16         1                1             1                1        ok
nordstrom                       -1          -1   -1      1/2        0.5  0.5             2.6e-16         -1/6             -0.166666667  0                0        ok
claude-medium@river             1           -    1       1          -    1               2.2e-16         1                1             1                1        ok
claude-medium@elastic           1           1    1       1          1    1               2.2e-16         1                1             1                1        ok
claude-medium@capillary-simple  1           -    1       1          -    1               2.2e-16         1                0.944183299*  1                1        ok
claude-medium@capillary         1           -    1       1          -    1               2.2e-16         1                1*            1                1        ok

'ppn': gravity.ppn answered by the theory ('-' = not answered).  'metric': read by the harness off
gravity.static_metric.  'metric max dev': largest relative difference between the implementation's
dA, dB, dC and Lean's rational line element over the sampled radii.  '*': this variant adds a
non-metric pull to orbits; the orbital factor is shown, not compared (see the response table).

Mercury's perihelion, arcsec per century: Lean factor times the Einstein value, what the harness
scores, and the measurement (evals/solar/mercury-perihelion)

implementation                   Lean        harness     measured   sigma   eval verdict
-------------------------------  ----------  ----------  ---------  ------  ------------
standard                         42.9811     42.9811     42.982289  0.0013  pass
binyamin-at@isotropic            57.308133   57.308133   42.982289  0.0013  fail
binyamin-at@areal                42.9811     42.9811     42.982289  0.0013  pass
nordstrom                        -7.1635167  -7.1635167  42.982289  0.0013  fail
claude-medium@river              42.9811     42.9811     42.982289  0.0013  pass
claude-medium@elastic            42.9811     42.9811     42.982289  0.0013  pass
claude-medium@capillary-simple*  42.9811     41.65045    42.982289  0.0013  fail
claude-medium@capillary*         42.9811     42.9811     42.982289  0.0013  pass

Weak-field response: the numbers returned for gravity.weak_field.acceleration_relation against
the statements proved in Theories/ClaudeMedium (65 values of g_bar/a0 from 1e-8 to 1e8)

implementation                  theorem                        quantity                                         value     bound
------------------------------  -----------------------------  -----------------------------------------------  --------  ------  --
claude-medium@capillary-simple  simple_eq_response             max |g_impl / simpleG - 1|                       0         1e-12   ok
claude-medium@capillary-simple  simple_solves                  max |mu(g/a0) g / g_bar - 1|                     4.44e-16  1e-12   ok
claude-medium@capillary-simple  simple_response (Newtonian)    |g/g_bar - 1| at g_bar = 1e8 a0                  1e-08     2e-08   ok
claude-medium@capillary-simple  simple_response (deep)         |g/sqrt(g_bar a0) - 1| at g_bar = 1e-8 a0        5e-05     0.0001  ok
claude-medium@capillary-simple  simple_excess                  |(g - g_bar)/a0 - 1| at g_bar = 1e8 a0           4e-09     1e-06   ok
claude-medium@capillary         screened_eq_response           max |g_impl / screenedG - 1|                     0         1e-12   ok
claude-medium@capillary         screened_excess_eq             max |excess - closed form| / g_bar, g_bar >= a0  1.45e-16  1e-14   ok
claude-medium@capillary         screened_response (Newtonian)  |g/g_bar - 1| at g_bar = 1e8 a0                  0         1e-15   ok
claude-medium@capillary         screened_response (deep)       |g/sqrt(g_bar a0) - 1| at g_bar = 1e-8 a0        5e-05     0.0001  ok
claude-medium@capillary         screened_excess                (g - g_bar)/a0 at g_bar = 1e8 a0                 0         1e-15   ok

all 8 implementations agree with the Lean claims; 10 response checks hold
crosscheck  implementations              PASS
control     crosscheck                   PASS (tampered claims are caught)
```
