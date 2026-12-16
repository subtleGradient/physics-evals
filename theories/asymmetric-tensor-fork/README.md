# asymmetric-tensor-fork

**This is Claude's fork of Binyamin's Asymmetric Metric-Tensor model. It is not the author's model and
is not endorsed by him.** The author's own statements, implemented as written and without repair, are in
[`../asymmetric-tensor/`](../asymmetric-tensor/) (frozen), with permalinks to his manuscripts at commit
[`1e07bee`](https://github.com/lilalittle/asymmetric-tensor/tree/1e07bee2e765b237301ef8e69491dc4f3957f010).
The fork asks one question: how far does the model get on this repository's evals if its failing
formulas are repaired with the smallest changes that leave it recognisably the same theory?

**Since version 0.2 this row carries the model's own answers only, pass or fail**: what follows from the author's
statements and from the fork's declared departures (F1, F3, F4, F6 and, since 15 December, F7, below). Nothing is
borrowed from another theory's code, and Einstein's equations are not adopted. F1 is a function taken from the
MOND literature, and F7, its completion for a system inside a galaxy's field, is the field equation of
quasi-linear MOND; both are imports, declared and charged, and the cells they fill are drawn as MOND's. What general relativity would add if it were stapled in is a separate row,
[`asymmetric-tensor-fork-plus-gr`](../asymmetric-tensor-fork-plus-gr/), kept for comparison.
[docs/GAPS.md](docs/GAPS.md) lists every eval on the board with what it would take to pass it;
[docs/QUESTIONS_FOR_THE_AUTHOR.md](docs/QUESTIONS_FOR_THE_AUTHOR.md) lists the eighteen places where the manuscripts
contradict themselves or are silent;
[derivations/FIELD_EQUATION.md](derivations/FIELD_EQUATION.md) is what the author's own field equation says
about his own tensor; the changelog is at the end of this file.

**Where the row stands** (the final full run with probes, 22:10 PST on 15 December 2026: 159 evals, 105 counted;
the run-time files were frozen at commit 580f771):

- 33 firm passes. None is a pass that the status quo lacks. Thirty-two give Newton's, Maxwell's, Lorentz's,
  Bohr's or Einstein's answer (or every expanding model's) from a statement the manuscripts keep, assert or
  imply; the thirty-third is the distance ladder the author fitted his one number to.
- 13 FAILs where the model answers for itself: the expansion law (BAO, supernova nodes), the atom beyond Bohr
  (hydrogen levels, helium, the electron anomaly), gravity that moves (two orbital-decay evals, the polarization
  of gravitational waves), locality (three Bell tests, GHZ), and the solar system in the Galaxy's field (the
  fork's own repair F1, where the author's printed law would pass).
- 2 marginal passes that are MOND's function with an acceleration scale computed from the Hubble radius; 2 in
  tension; 2 partial; 53 out of scope, each declined in words.
- What it would take to do better, eval by eval: [docs/GAPS.md](docs/GAPS.md). In short, about half of the board
  cannot be reached without importing another theory whole, and the questions whose answers would move the most
  cells are the author's to answer ([docs/QUESTIONS_FOR_THE_AUTHOR.md](docs/QUESTIONS_FOR_THE_AUTHOR.md)).

Departures from the manuscripts, in one list (details and costs in the table below):

- **F1** A smooth yield law in galaxies replaces the abrupt switch from Newtonian to flat. Same a0, same two limits.
  **F1 is the import in this row.** The fork's passes on SPARC are McGaugh, Lelli and Schombert's function with a
  computed a0. With the printed law in its place the rotation curves are in TENSION and the binned relation
  FAILS at 10.2σ (table under "What fails").
  **F1 also costs a counted FAIL in the solar system** (0.2, 15 December): for a bound system inside the Galaxy's
  field F1 is completed to the field equation of quasi-linear MOND, a declared import, and Cassini's bound on the
  quadrupole it induces excludes it at 8.4σ. The author's printed law passes there.
- **F2, withdrawn from this row in 0.2.** Version 0.1 postulated Einstein's equations for the symmetric part and borrowed
  general relativity's answers for everything that moves. That is an import, and it is now the row
  `asymmetric-tensor-fork-plus-gr`. This row answers with the manuscripts' own dynamics: the near zone from the author's
  eq. 29, radiation as his scalar ("longitudinal") wave. The binary pulsar and the polarization test then FAIL.
- **F3** Light is refracted by the one scalar admittance only. The second, "cylindrical" index around galaxies is dropped.
- **F4** The reduced-mass factor that the author applies to helium is applied to every atom. Nothing else in the atom is changed.
- **F5** The electron anomaly α/2π is kept and given an uncertainty of the size of the next order. It still fails.
- **F6** For BAO the transverse distance is r_true, the one the manuscript's own D_V implies, not the listed r_opt.
  After this change the three BAO distances are the same functions as those of `rh-ct` and `tired-light`, and the
  fork's BAO cells equal theirs.
- **F7** (15 December) For a bound system inside a galaxy's field, F1 is completed to the field equation of
  quasi-linear MOND. An import, made on the reviewer's ruling because F1 read body by body is not a law for such
  a system. It fills one counted cell, which FAILS (Cassini), and two uncounted ones.
- **An inference withdrawn in 0.2**: version 0.1 answered T(z) = T0 "because the medium is static" and failed at 53σ.
  The premise was the fork's and the manuscripts contradict it (their background expands linearly). The manuscripts
  do not state T(z); the cell is out of scope, which scores zero.
- **Kept, and failing off the board**: a0(z) = a0/(1+z). The registered test PR-002 (KMOS3D Tully–Fisher evolution,
  registered by the lead, not by the author) fails for the original and the fork inherits it. In 0.2 the factor stays,
  on the reviewer's ruling; the manuscripts print a second form with the opposite sign, which is recorded below as a
  finding for the author.
- **Dropped**: α_s = m_e c²/E as the strong coupling; the scalar mass v/2 drawn from λ_EW = 1/8.
- **Withdrawn after the independent review** (in the history, not in the code): a level formula with Dirac's
  assignment k = j + ½ (those answers were `dirac`'s, not the fork's); a postulate that gave T(z) = T0(1 + z) from
  Tolman's relation (it needs a potential centred on us alone); a borrowed lensing routine (rewritten here).

## The baby and the bathwater

What I judge to be the core of the model, which the fork keeps (permalink bases: P = [Preprint](https://github.com/lilalittle/asymmetric-tensor/blob/1e07bee2e765b237301ef8e69491dc4f3957f010/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex),
C = [Cheat Sheet](https://github.com/lilalittle/asymmetric-tensor/blob/1e07bee2e765b237301ef8e69491dc4f3957f010/Continuum%20Mechanics/Cheat%20Sheet%20-%20Condensed.tex), CLE = [CLE Preprint](https://github.com/lilalittle/asymmetric-tensor/blob/1e07bee2e765b237301ef8e69491dc4f3957f010/Cosmological%20Lensing%20Effect/CLE%20Preprint.tex)):

| | kept postulate | where the author states it |
|---|---|---|
| K1 | Space is a continuum whose state is one non-symmetric tensor: the symmetric part is gravity, the antisymmetric part electromagnetism, and both obey one wave operator with one speed c. | [P#L839-L844](https://github.com/lilalittle/asymmetric-tensor/blob/1e07bee2e765b237301ef8e69491dc4f3957f010/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L839-L844) |
| K2 | Around a body the medium has a scalar admittance α_s² = 1 − 2GM/(rc²). Clocks run at dτ = α_s dt, the line element is ds² = −α_s²c²dt² + dr²/α_s² + r²dΩ², bodies follow its geodesics and light is refracted by it (index 1/α_s²). | [P#L750-L754](https://github.com/lilalittle/asymmetric-tensor/blob/1e07bee2e765b237301ef8e69491dc4f3957f010/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L750-L754), [C#L761](https://github.com/lilalittle/asymmetric-tensor/blob/1e07bee2e765b237301ef8e69491dc4f3957f010/Continuum%20Mechanics/Cheat%20Sheet%20-%20Condensed.tex#L761), [C#L4092-L4100](https://github.com/lilalittle/asymmetric-tensor/blob/1e07bee2e765b237301ef8e69491dc4f3957f010/Continuum%20Mechanics/Cheat%20Sheet%20-%20Condensed.tex#L4092-L4100), [P#L584](https://github.com/lilalittle/asymmetric-tensor/blob/1e07bee2e765b237301ef8e69491dc4f3957f010/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L584), [P#L978](https://github.com/lilalittle/asymmetric-tensor/blob/1e07bee2e765b237301ef8e69491dc4f3957f010/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L978) |
| K3 | Motion through the medium multiplies clock rates by α_s = √(1 − v²/c²) and is not detectable by interferometry; bodies of every composition fall alike. | [P#L1429-L1438](https://github.com/lilalittle/asymmetric-tensor/blob/1e07bee2e765b237301ef8e69491dc4f3957f010/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L1429-L1438), [P#L2240](https://github.com/lilalittle/asymmetric-tensor/blob/1e07bee2e765b237301ef8e69491dc4f3957f010/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L2240), [C#L2662](https://github.com/lilalittle/asymmetric-tensor/blob/1e07bee2e765b237301ef8e69491dc4f3957f010/Continuum%20Mechanics/Cheat%20Sheet%20-%20Condensed.tex#L2662) |
| K4 | There is one acceleration scale, tied to the Hubble radius: a0 = c²/(2π R_h0). Far above it motion is Newtonian, far below it v⁴ = a0 G M. Nothing is fitted per galaxy and there is no dark matter. | [P#L1670-L1716](https://github.com/lilalittle/asymmetric-tensor/blob/1e07bee2e765b237301ef8e69491dc4f3957f010/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L1670-L1716) |
| K5 | The background expands linearly, R_h = ct ([C#L864](https://github.com/lilalittle/asymmetric-tensor/blob/1e07bee2e765b237301ef8e69491dc4f3957f010/Continuum%20Mechanics/Cheat%20Sheet%20-%20Condensed.tex#L864), [CLE#L117-L135](https://github.com/lilalittle/asymmetric-tensor/blob/1e07bee2e765b237301ef8e69491dc4f3957f010/Cosmological%20Lensing%20Effect/CLE%20Preprint.tex#L117-L135)), and is mapped onto an effective static refractive metric for light. The cosmological redshift comes from the exponential potential v0(r) = c(1 − e^(−r/K)) with K = R_h0, and distances from the optical path in the index it produces. One fitted number, K. | [CLE#L242-L272](https://github.com/lilalittle/asymmetric-tensor/blob/1e07bee2e765b237301ef8e69491dc4f3957f010/Cosmological%20Lensing%20Effect/CLE%20Preprint.tex#L242-L272), [CLE#L377](https://github.com/lilalittle/asymmetric-tensor/blob/1e07bee2e765b237301ef8e69491dc4f3957f010/Cosmological%20Lensing%20Effect/CLE%20Preprint.tex#L377), [CLE#L474](https://github.com/lilalittle/asymmetric-tensor/blob/1e07bee2e765b237301ef8e69491dc4f3957f010/Cosmological%20Lensing%20Effect/CLE%20Preprint.tex#L474) |
| K6 | The atom: circulation m v r = nħ in the force α ħ c/r², with the relativistic binding energy m_e c²(1 − √(1 − (Zα)²)) of the ground level; α and m_e are inputs. | [C#L4026-L4031](https://github.com/lilalittle/asymmetric-tensor/blob/1e07bee2e765b237301ef8e69491dc4f3957f010/Continuum%20Mechanics/Cheat%20Sheet%20-%20Condensed.tex#L4026-L4031) |

What I judge to be detachable, because each is a single formula or a single sentence that the rest of the
model does not lean on: the abrupt matching at r_t (the author himself calls it a constitutive model whose
derivation is open, [P#L1717](https://github.com/lilalittle/asymmetric-tensor/blob/1e07bee2e765b237301ef8e69491dc4f3957f010/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L1717)); the cylindrical index and its terminal ring
([P#L1736-L1755](https://github.com/lilalittle/asymmetric-tensor/blob/1e07bee2e765b237301ef8e69491dc4f3957f010/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L1736-L1755)); the one-electron formulas without reduced mass; the listed D_M = r_opt; α_s = m_e c²/E
([C#L1863-L1867](https://github.com/lilalittle/asymmetric-tensor/blob/1e07bee2e765b237301ef8e69491dc4f3957f010/Continuum%20Mechanics/Cheat%20Sheet%20-%20Condensed.tex#L1863-L1867)); λ_EW = 1/8 ([C#L3817-L3821](https://github.com/lilalittle/asymmetric-tensor/blob/1e07bee2e765b237301ef8e69491dc4f3957f010/Continuum%20Mechanics/Cheat%20Sheet%20-%20Condensed.tex#L3817-L3821)).

What the fork does **not** do: it adds no fitted number (the only fitted number is still the author's K = R_h0;
the form of F1 is declared as a fitted choice made by its authors on SPARC, and charged), it
does not touch the nuclear sector (out of scope, as in the extraction), it does not derive F1 from
a Lagrangian of the medium, and since 0.2 it runs no other theory's code. (It does carry two imports from the
MOND literature, F1 and F7, written out in its own modules, declared and charged.)

## What the manuscripts give as dynamics

Version 0.1 said that the manuscripts give the field of one static body and no equation for a field that changes.
That was wrong. They give three, which do not agree
([derivations/FIELD_EQUATION.md](derivations/FIELD_EQUATION.md), every step checked by
[a script](derivations/linearised_field_equation.py) and independently by the reviewer,
[review/fork_eq29_check.py](../../review/fork_eq29_check.py)):

1. **Hooke's law**, T = P_c(U − η) ([P#L233](https://github.com/lilalittle/asymmetric-tensor/blob/1e07bee2e765b237301ef8e69491dc4f3957f010/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L233)): algebraic.
2. **The author's eq. 29 with eq. 32** ([P#L377](https://github.com/lilalittle/asymmetric-tensor/blob/1e07bee2e765b237301ef8e69491dc4f3957f010/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L377), [P#L411](https://github.com/lilalittle/asymmetric-tensor/blob/1e07bee2e765b237301ef8e69491dc4f3957f010/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L411)): G_lin = Inc(U − η) = (8πG/c⁴)T, where Inc is the
   double-dual second-derivative operator. On the symmetric part it is −½ of the linearised Einstein tensor.
   - On the **antisymmetric part** it is −¼ ∂_γ(dA)^{γμν}, which **vanishes identically for every A with dA = 0**,
     the condition the author himself imposes on A ([P#L1860](https://github.com/lilalittle/asymmetric-tensor/blob/1e07bee2e765b237301ef8e69491dc4f3957f010/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L1860)). So the field equation contains no
     electromagnetism: Maxwell's vacuum equations ([P#L1855-L1863](https://github.com/lilalittle/asymmetric-tensor/blob/1e07bee2e765b237301ef8e69491dc4f3957f010/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L1855-L1863)) and the Lorentz force
     ([P#L2291](https://github.com/lilalittle/asymmetric-tensor/blob/1e07bee2e765b237301ef8e69491dc4f3957f010/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L2291)) are separate assertions, not consequences. This is the known fate of the
     non-symmetric unified field theories (Einstein and Schrödinger; Moffat), obtained here directly for the
     collaborator's equation. What eq. 29 does propagate in the antisymmetric sector is a Kalb–Ramond mode of
     helicity zero, which is not light.
   - On the **symmetric part as printed** (one scalar α_s and the velocity u) it has **no wave solution**: the
     compression is a constraint (Poisson), and the printed tensor has no transverse-traceless components.
   - On a **general ten-component symmetric strain** it is linearised general relativity: two transverse modes,
     speed c, Einstein's quadrupole formula. That is an import and is the plus-gr row.
3. **The scalar wave** of [P#L773-L830](https://github.com/lilalittle/asymmetric-tensor/blob/1e07bee2e765b237301ef8e69491dc4f3957f010/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L773-L830): □Φ = 4πGρ far above the core radius, which the author calls the
   longitudinal gravitational wave. Its quadrupole power is (G/60c⁵)⟨2 I⃛_ij I⃛_ij + (tr I⃛)²⟩: **one sixth of
   Einstein's** for a circular orbit, 0.167 to 0.169 of it for eccentricities up to 0.7. One polarisation, no tensor part.

One more result of the same note bears on the static sector (K2). The manuscripts print two one-body forms, the
static matrix and the areal line element, and do not say which solves the field equation. Put to the full
equation (eq. 32 outside a body: the Ricci tensor of the symmetric part vanishes), the printed covariant tensor
with the medium **flowing radially** has exactly one static solution that is at rest at infinity:
α_s = (1 + GM/(rc²))⁻¹ with v² ≈ GM/(4r), and it is Schwarzschild's geometry, the geometry of the areal line
element (Result 7; re-derived independently by the reviewer, [review/fork_result7_check.py](../../review/fork_result7_check.py)).
The static matrix is not a solution beyond first order. So the six one-body cells rest on what the author's
equation gives for the author's tensor, not on a choice between two printed forms. What this is and is not:

- The solution is Schwarzschild's, as Birkhoff's theorem requires. The content of Result 7 is only that the
  author's restricted form of tensor can represent it, at the price of a flowing medium. The six cells remain
  twins of general relativity's and add nothing to it.
- Result 7 takes eq. 32 as the full non-linear Einstein equation with S as the metric, which is the author's
  statement ([P#L375](https://github.com/lilalittle/asymmetric-tensor/blob/1e07bee2e765b237301ef8e69491dc4f3957f010/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L375), [P#L411-L414](https://github.com/lilalittle/asymmetric-tensor/blob/1e07bee2e765b237301ef8e69491dc4f3957f010/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L411-L414)). It is the same equation that, applied to moving sources, is the
  import of the plus-gr row. The one-body use is the model's because the four printed functions can satisfy the
  equation for one static body (Result 7); the other is not, because they cannot satisfy it for moving sources
  and cannot radiate (Result 2).
- The flow it needs, v² ≈ GM/(4r), is an eighth of the |dh|² = 2GM/r that the manuscripts attach to a body, and
  its α_s² = 1 − 2m/r + 3m²/r² − … agrees with the printed scalar law to first order only. Both are questions
  for the author (items 9 and 14 of [docs/QUESTIONS_FOR_THE_AUTHOR.md](docs/QUESTIONS_FOR_THE_AUTHOR.md)).
- **It does not survive a second body** (Result 8, 15 December; [derivations/two_bodies_post_newtonian.py](derivations/two_bodies_post_newtonian.py)).
  To first order in the tidal field of a distant mass the printed tensor cannot satisfy the spatial equations at
  order 1/c⁴: two conditions on one function, which contradict each other, for every one-body flow. With all six
  spatial components free the same configuration has a solution, so the obstruction is the tensor's. The
  equations it can satisfy are those of first post-Newtonian order, and there they give Einstein's potentials
  (the second-order potential is −2U² whatever the flow). Read as "the equation wherever the four functions can
  meet it", the motion of bodies at that order would be Einstein's; that is a reading of an equation which as a
  whole has no solution here, and **no cell is changed on it**: the Nordtvedt effect and the periastron advance
  of a binary stay out of scope (the reviewer ruled the same).
- **Result 8 also limits what Result 7 can carry.** The one-body cells (perihelion, deflection, Shapiro delay,
  gyroscope, shadow) stand for one isolated body and test particles around it. The perihelion of Mercury is such
  a case: the planet is a test particle in the Sun's field, which Result 7 covers. Two bodies of comparable mass
  are not covered by anything in the model.

Which one the cells carry, and why. Readings 2 and 3 agree in the near zone (Newton's potential, and in reading 2 a
gravitomagnetic potential from the 0i component) and disagree about radiation: none under 2 with the printed tensor,
a scalar wave under 3. The manuscripts state explicitly that gravitational radiation is the longitudinal wave, so
the radiation cells carry reading 3. **Both readings fail** the binary pulsar (no decay, or a sixth of it) and the
polarization test (no wave, or the wrong one); the choice moves the closeness, not the verdict, and is charged one
bit because it was made knowing the data. Two things in the scalar-wave answer are not fixed by the manuscripts and
are declared: the source is taken to be the rest-mass density (with the kinetic energy in the source the power
changes by the stated uncertainty, 0.6% for the double pulsar and zero for a circular orbit), and the action is
normalised by the Newtonian limit.

## The repairs, one by one

Before is [`asymmetric-tensor`](../asymmetric-tensor/) on the final board of the second session; after is this fork at
version 0.1 on the same board, except where a row names 0.2 (runs of this row alone, without probes, 2026-12-15; the
eval-by-eval table is below). Closeness is the share of the measured digits
reproduced; the word is the strict verdict; "m" marks a marginal verdict, and a marginal PASS is not counted as
a pass.

| | what | kept / changed / dropped | why | what it costs | before → after |
|---|---|---|---|---|---|
| F1 | galactic law | **changed**: g = g_N/(1 − e^(−√(g_N/a0))) at every point, in place of "Newtonian inside r_t = √(GM/a0), flat outside". a0 = c²/(2π R_h0) and both limits **kept**. | The abrupt switch fails on SPARC in every reading that keeps it (median galaxy χ²/n 7.5 as implemented). The author calls the matching a constitutive model whose derivation is open ([P#L1717](https://github.com/lilalittle/asymmetric-tensor/blob/1e07bee2e765b237301ef8e69491dc4f3957f010/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L1717)). | No new number, but the form is not mine and not derived: it is the function McGaugh, Lelli & Schombert (2016) fitted to SPARC. It is declared as a fitted choice, so the three SPARC cells are **in-sample**, and charged 10 bits; the asserted 1/(2π) is charged 3 bits. On the dev split three smooth candidates agree to 0.02 in the median ([derivations/compare_yield_laws.out](derivations/compare_yield_laws.out)). **After F1 the galaxy cells are `mond`'s**, with a0 = 1.1036 × 10⁻¹⁰ m/s² computed from K in place of mond's fitted 1.1 × 10⁻¹⁰ (pooled χ² on the rotation curves 11977.5 against mond's 11977.2); the board draws them "= mond". The model's own content in galaxies is the relation a0 = cH0/2π. | rotation curves FAIL 86% → PASS 94% (marginal, in-sample); RAR FAIL 84% → PASS 100% (in-sample); outer-from-inner FAIL 66% → TENSION 75% |
| F2 | field equations and waves | **0.1: changed** (Einstein's equations postulated for the symmetric part; the manuscripts' longitudinal radiation dropped). **0.2: withdrawn from this row**; the manuscripts' own dynamics is **kept** (section above). | The lead's ruling for 0.2: this row carries the model's own answers; an import is shown in a row of its own. | Eight cells that were borrowed general relativity are now the model's own: two FAIL, two are answered in part, four pass on the author's assertions. The import lives on in `asymmetric-tensor-fork-plus-gr`. | 0.1 → 0.2: GW polarization PASS 100% (= status quo) → FAIL 37% (9.0σ); binary-pulsar decay PASS 99% (borrowed) → FAIL 7% (1.3 × 10⁴σ; the double pulsar only); double-pulsar timing PASS 100% (borrowed) → PARTIAL 70% (Einstein delay and Shapiro range own, χ²/dof 0.24; periastron advance unanswered); preferred frame PASS (borrowed) → PARTIAL 12% (α₁ only) |
| F3 | light near galaxies | **changed**: one index, 1/α_s², for the mass that F1 says attracts. The second, cylindrical index and its terminal ring at R_max = v_rot/H0 are **dropped**. | With two indices light and bodies see different fields, and the stacked weak-lensing relation comes out in tension. One admittance for clocks, bodies and light is postulate K2. That light follows the same potential as bodies is also what MOND's relativistic extensions assume. | Nothing new; it inherits F1's charge. | lensing RAR TENSION 79% m → PASS 90% |
| F4 | atom | **changed**: the author's reduced-mass factor (printed for helium) multiplies every binding energy. Both printed one-electron formulas are **kept**; the helium closure is **kept** and also evaluated at other Z. | The printed one-electron numbers are infinite-nuclear-mass values. | Nothing. Every atomic cell still FAILS the strict verdict: these are Bohr's levels. | hydrogen levels FAIL 31% → FAIL 47%; one-electron ions FAIL 41% → FAIL 50%; two-electron ions no answer → FAIL 48% |
| F5 | electron anomaly | **kept**, α/2π (Schwinger's first-order term, asserted in the manuscripts), now with a stated uncertainty (α/π)². | It is a first-order statement; saying so is more honest than silence about the other digits. | None. It is **not a pass**: the strict verdict is FAIL at 2.6 × 10⁶ σ, and the stated uncertainty covers the miss only by declining to predict 72% of the measured bits. | FAIL 33% → FAIL 33% |
| F6 | BAO distances | **changed**: D_M = r_true, the transverse distance that the manuscript's own D_V implies, in place of the listed D_M = r_opt. d_L = (1+z) r_opt, D_H = K/(1+z), H = (c/K)(1+z) and the fitted K are **kept**. | The listed D_M, D_H and D_V are not mutually consistent; rays are radial and straight in an index centred on the observer. | 2 bits charged: the BAO distances are now the same functions as `rh-ct`'s and `tired-light`'s, the cells equal theirs, and I knew their score. The same argument applied to supernovae would give d_L = (1+z) K ln(1+z), which fits worse; I did not apply it, so BAO and supernovae are still not one geometry. | DESI DR2 FAIL 65% (25σ) → FAIL 91% (11.5σ); SDSS FAIL 79% → TENSION 91% |
| F7 | a bound system inside a galaxy's field | **added** (15 December): ∇·g = ∇·[ν(\|g_N\|/a0) g_N], the field equation of quasi-linear MOND (Milgrom 2010), of which F1 is the spherical limit. The manuscripts print no law for this case and defer it ([P#L1759-L1762](https://github.com/lilalittle/asymmetric-tensor/blob/1e07bee2e765b237301ef8e69491dc4f3957f010/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L1759-L1762)); read as printed, the author's zones make the solar system Newtonian. | F1 read body by body gives the planets a uniform acceleration relative to the Sun of about 7 × 10⁻¹¹ m/s², so it is not a law for a bound system; a row that answers rotation curves with ν cannot decline the Sun in the Galaxy's field (reviewer's ruling). | An import, not the author's and not derived. Charged 1 bit (the choice between the two known completions, made after the numbers). The cells are marked `same_physics_as: mond`. | saturn-external-field-quadrupole: **FAIL** 8.4σ (the printed zones would pass); wide binaries (not counted): TENSION 3.4σ, FAIL 13.8σ |
| — | epoch dependence of a0 | **kept**: a0(z) = a0/(1+z) ([P#L1670-L1677](https://github.com/lilalittle/asymmetric-tensor/blob/1e07bee2e765b237301ef8e69491dc4f3957f010/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L1670-L1677)), used for the Tully–Fisher relation and for lensing at the lens redshift. | It is the author's printed formula (three places in Sec. 11.6) and it is the fork's only distinctive prediction: with a constant a0 the galaxy sector is MOND's with a computed a0 and nothing else. I did not know of the record in [evals/galaxies/prereg](../../evals/galaxies/prereg/README.md) when I made the fork, and the final run was committed with the factor in. | **The fork inherits a decisive failure.** PR-002 in that record: the Tully–Fisher zero point at fixed speed should rise by +0.28 dex at z = 0.9 and +0.52 dex at z = 2.3; KMOS3D (Übler et al. 2017) measures −0.44 and −0.27, the opposite sign, 0.6 to 0.8 dex away, four times the registered tolerance. The prediction was extracted and registered by the lead (Claude, auditing for the repository owner), not by the model's author, who has not confirmed it. The same factor costs 4.5% in speed at the lenses' redshift of 0.2. 0.2 keeps it (reviewer's ruling: the printed form is derived by the author, any replacement would be chosen after seeing the data it is scored on, and none passes). See "a0(z): two printed forms" below. | not an eval on the board; FAIL as registered, for the original and for the fork alike |
| — | background temperature | **0.1: an inference of the fork** (static homogeneous medium, T(z) = T0). **0.2: withdrawn**; out of scope. | The premise is contradicted by the manuscripts: the background is a linear expansion of which the static metric is an "effective static mapping" ([CLE#L117-L135](https://github.com/lilalittle/asymmetric-tensor/blob/1e07bee2e765b237301ef8e69491dc4f3957f010/Cosmological%20Lensing%20Effect/CLE%20Preprint.tex#L117-L135), [C#L864](https://github.com/lilalittle/asymmetric-tensor/blob/1e07bee2e765b237301ef8e69491dc4f3957f010/Continuum%20Mechanics/Cheat%20Sheet%20-%20Condensed.tex#L864)). They use the microwave background as a backlight at z ≈ 1100 ([CLE#L277](https://github.com/lilalittle/asymmetric-tensor/blob/1e07bee2e765b237301ef8e69491dc4f3957f010/Cosmological%20Lensing%20Effect/CLE%20Preprint.tex#L277)) and do not state T(z); the author's repository lists it as under-specified (`empirical/cosmology/REPORT.md` L264). | T0(1+z) is **not** claimed: it follows from photons conserved along the null rays of one metric, and that premise also gives distance duality, which the fork's own F6 breaks (r_opt/r_true = 1.12 at z = 1). The reviewer ruled out of scope; it scores zero, below the failed answer's closeness. | FAIL 46% (53σ) → no answer |
| — | strong coupling | **dropped**: α_s = m_e c²/E ([C#L1863-L1867](https://github.com/lilalittle/asymmetric-tensor/blob/1e07bee2e765b237301ef8e69491dc4f3957f010/Continuum%20Mechanics/Cheat%20Sheet%20-%20Condensed.tex#L1863-L1867)). | Falls as 1/E where the data fall as 1/ln E; closeness −21%. The model has no colour charge and no scale near 0.2 GeV to repair it with. | The cell goes out of scope. | FAIL −21% → no answer |
| — | Higgs mass | **dropped**: v/2 from the asserted λ_EW = 1/8 ([C#L3817-L3821](https://github.com/lilalittle/asymmetric-tensor/blob/1e07bee2e765b237301ef8e69491dc4f3957f010/Continuum%20Mechanics/Cheat%20Sheet%20-%20Condensed.tex#L3817-L3821)). | 1.7% low, 18σ; the value 1/8 is asserted and nothing in the fork would correct it. | The cell goes out of scope (the original had 61% closeness there; the fork gives that up). | FAIL 61% → no answer |

Every claim of the manuscripts that the fork drops (gravitational radiation as the longitudinal wave was dropped in
0.1 and is kept again since 0.2): the abrupt transition radius r_t; the cylindrical refractive index and the terminal shear ring at R_max; the
one-electron energies without reduced mass; D_M = r_opt for BAO; α_s = m_e c²/E as the strong coupling;
λ_EW = 1/8 and the scalar mass it implies. The nuclear tables of the author's numerical runs are not used, as
in the extraction (they are [`asymmetric-tensor-tables`](../asymmetric-tensor-tables/)).

## Eval by eval

| eval | original | fork | how | flags on the fork's cell | note |
|---|---|---|---|---|---|
| atomic/fine-structure-constant | — | — | out of scope |  | α is an input of the model |
| atomic/helium-ionization | FAIL 42% (2e5σ) | FAIL 42% (2e5σ) | kept |  | printed closure, Z = 2 |
| atomic/heliumlike-ionization (not counted) | — | FAIL 48% (3e4σ) | extended |  | the printed closure at the Z it is written with |
| atomic/heliumlike-term-values | — | — | out of scope |  | no statement on excited two-electron levels |
| atomic/hydrogen-fine-structure (not counted) | — | — | out of scope |  | no statement on intervals within a shell (a Dirac-by-assignment answer was withdrawn after review) |
| atomic/hydrogen-lamb-shift (not counted) | — | — | out of scope |  | no statement on intervals within a shell |
| atomic/hydrogen-levels | FAIL 31% (4e10σ) | FAIL 47% (8e8σ) | changed F4 |  | printed shell formula × the author's reduced-mass factor |
| atomic/hydrogenlike-ionization (not counted) | FAIL 41% (6e8σ) | FAIL 50% (3e6σ) | changed F4 |  | printed ground-level formula × the reduced-mass factor |
| atomic/proton-electron-mass-ratio | — | — | out of scope |  | no statement |
| cosmology/cmb-temperature | — | — (0.1: FAIL 46%, 53.4σ) | withdrawn in 0.2: out of scope |  | the manuscripts do not state T(z); the 0.1 premise (static medium) was the fork's and is contradicted by the text |
| cosmology/cosmic-chronometers | PASS 86% | PASS 86% | kept |  | H = (c/K)(1+z) |
| cosmology/des-dovekie (not counted) | PASS 97% m | PASS 97% m | kept |  | d_L = (1+z) r_opt |
| cosmology/des-dovekie-nodes | TENSION 95% m (3.4σ) | TENSION 95% m (3.4σ) | kept |  | d_L = (1+z) r_opt |
| cosmology/des-sn5yr (not counted) | PASS 97% m | PASS 97% m | kept |  | d_L = (1+z) r_opt |
| cosmology/des-sn5yr-nodes (not counted) | TENSION 95% (3.8σ) | TENSION 95% (3.8σ) | kept |  | d_L = (1+z) r_opt |
| cosmology/desi-dr1-bao (not counted) | FAIL 72% (14.2σ) | FAIL 90% (6.9σ) | changed F6 |  | D_M = r_true; now the same functions as rh-ct and tired-light |
| cosmology/desi-dr2-bao | FAIL 65% (25.4σ) | FAIL 91% (11.5σ) | changed F6 |  | D_M = r_true; now the same functions as rh-ct and tired-light |
| cosmology/desi-dr2-bao-absolute (not counted) | — | — | out of scope |  | the law has no sound horizon |
| cosmology/pantheonplus (not counted) | PASS 97% m | PASS 97% m | kept | in-sample | d_L = (1+z) r_opt; in-sample |
| cosmology/pantheonplus-nodes | FAIL 92% m (5.3σ) | FAIL 92% m (5.3σ) | kept | in-sample | d_L = (1+z) r_opt; in-sample |
| cosmology/planck2018-acoustic-scale | — | — | out of scope |  | the law has no sound horizon |
| cosmology/planck2018-primordial | — | — | out of scope |  | no statement |
| cosmology/sdss-eboss-bao (not counted) | FAIL 79% (10.6σ) | TENSION 91% m (3.5σ) | changed F6 |  | D_M = r_true; now the same functions as rh-ct and tired-light |
| cosmology/shoes-distance-ladder | PASS 96% | PASS 96% | kept | in-sample | K fitted by the author to these data; in-sample |
| cosmology/union3-nodes (not counted) | TENSION 97% m (3.5σ) | TENSION 97% m (3.5σ) | kept |  | d_L = (1+z) r_opt |
| dynamics/binary-pulsar-orbital-decay | — | FAIL 7% (1.3e4σ) (0.1: PASS 99%, borrowed) | own, 0.2 | implied | the scalar wave radiates a sixth of Einstein's power. One of the two pulsars is answered (the double pulsar); B1913+16 needs the two-body periastron advance |
| dynamics/double-pulsar-post-keplerian | — | PARTIAL 70% (0.1: PASS 100%, borrowed) | own, 0.2 | implied | Einstein delay and Shapiro range from the one-body clock rate and index on a Newtonian orbit (χ²/dof 0.24); periastron advance unanswered |
| dynamics/g-dot | — | PASS 100% | own, 0.2: the author's assertion |  | c⁴/G "an invariant geometric constant" (P#L294); the same answer as the status quo. The original abstains only because its extraction did not use that line |
| dynamics/gw170817-shapiro-delay (not counted) | — | — (0.1: PASS 99%, borrowed) | out of scope, 0.2 |  | two sentences of the manuscripts point in opposite directions (P#L424, P#L820); the original abstains too |
| dynamics/gw170817-speed | PASS 100% | PASS 100% | kept |  | one wave operator, speed c |
| dynamics/llr-nordtvedt | — | — (0.1: PASS 100%, borrowed) | out of scope, 0.2 |  | the weak equivalence principle is asserted for defects; nothing is said about gravitational self-energy; the original abstains too |
| dynamics/preferred-frame-gravity | — | PARTIAL 12% (0.1: PASS 100%, borrowed) | own, 0.2 | implied | α₁ = 0 in a weak field from the 0i component of eq. 29 (Einstein's linear equation: same physics as the status quo); α₂, ξ and neutron stars unanswered |
| dynamics/solar-system-extra-acceleration | PASS 100% | PASS 100% | changed F1 |  | exponentially small excess instead of an abrupt zero |
| galaxies/kids-lensing-rar | TENSION 79% m (3.4σ) | PASS 90% m | changed F1, F3 |  | own projection of the apparent mass |
| galaxies/kmos3d-peak-speed (new, counted; the fork is under selected_for) | FAIL (8.75) | TENSION 84% m (χ²/dof 2.38) | changed F1 | selected | the speed at 2.2 scale lengths by F1 with a0/(1+z); mond (constant a0) 1.69; Newton 4.32; see "The speed at a named radius" |
| dynamics/saturn-external-field-quadrupole (new, counted) | would be PASS (the printed zones make the solar system Newtonian; the frozen row does not answer) | **FAIL 16% (8.4σ)** | **worse**, changed F1 (+ the field equation, an import) | implied | Q2 = 2.83 × 10⁻²⁶ s⁻² against Cassini's (3 ± 3) × 10⁻²⁷; mond's cell; see "A bound system in the Galaxy's field" |
| galaxies/wide-binaries-chae2023 (new, not counted, disputed) | — | TENSION 64% (3.4σ) | changed F1 (+ the field equation) | implied | mond's flux integral with the computed a0 |
| galaxies/wide-binaries-banik2024 (new, not counted, disputed) | — | FAIL 15% (13.8σ) | changed F1 (+ the field equation) | implied | the same; the author's zones as printed would pass |
| gravity/short-range-inverse-square (new, counted) | — | PASS 100% | kept |  | the printed fourth-order equation has one Yukawa term, strength −1, range r_c = 2GM/c² (1.5 × 10⁻²⁷ m for a kilogram): zero at any laboratory range; Newton's answer in the tested window |
| cross/big-g-matter-wave (new, counted) | — | out of scope |  |  | gravity is stated, a wave equation for the atom is not |
| galaxies/lensing-btfr (not counted) | FAIL 78% (4.0σ) | TENSION 83% m (χ²/dof 3.34) | changed F1 |  | F1 at the named radius, a0/(1+z) at the lens redshift 0.2; until 20:15 on 15 December the far plateau, FAIL 4.41, the original's answer; mond 1.75 |
| galaxies/lensing-circular-velocity (not counted) | FAIL 78% (4.4σ) | FAIL 81% m (χ²/dof 4.31) | changed F1 |  | the same; until then the far plateau, FAIL 4.97; mond 2.40 TENSION |
| galaxies/lensing-rar-deprojected (not counted) | (new eval) | PASS 100% | changed F1 |  | shape of the law out to 1 Mpc with a profiled common mode: χ²/dof 0.57 (mond 0.57) |
| galaxies/slacs-light-vs-matter | PASS 100% | PASS 100% | kept |  | isotropic index |
| galaxies/sparc-btfr (not counted) | PASS 90% m | PASS 94% | changed F1 | in-sample | F1 at the last measured radius: McGaugh's function on McGaugh's galaxies (mond 1.126, the fork 1.128), so this is not a pass of the model's; until then the far plateau, PASS marginal (237.3 on 123) |
| galaxies/sparc-outer-from-inner (not counted) | FAIL 66% (2e2σ) | TENSION 75% (97.4σ) | changed F1 | in-sample | nothing fitted per galaxy; in-sample for the form of the law |
| galaxies/sparc-rar-binned (not counted) | FAIL 84% (10.2σ) | PASS 100% | changed F1 | in-sample | in-sample: the form of the law was fitted to this relation by its authors |
| galaxies/sparc-rotation-curves | FAIL 86% (2e2σ) | PASS 94% m | changed F1 | in-sample | in-sample for the form of the law |
| gravity/black-hole-shadows | PASS 100% | PASS 100% | kept | implied | areal line element with a horizon; the manuscripts' fourth-order equation gives no horizon and no shadow edge (Result 6 of the derivation note), and on it this cell would fail |
| gravity/cassini-shapiro-delay | PASS 100% | PASS 100% | kept | implied | areal line element |
| gravity/gravitational-redshift | PASS 100% | PASS 100% | kept |  | dτ = α_s dt |
| gravity/gyroscope-precession | PARTIAL 85% | PASS 100% | kept + own, 0.2 | implied | geodetic own; frame dragging from the 0i component of the author's eq. 29 on his printed S_0i, which is Lense and Thirring's rate (same physics as the status quo; 0.1 borrowed it) |
| gravity/mercury-perihelion | PASS 100% | PASS 100% | kept | implied | areal line element |
| gravity/solar-light-deflection | PASS 100% | PASS 100% | kept |  | refraction in 1/α_s² |
| lorentz/electron-isotropy | — | PASS 100% | own, 0.2: an inference from the author's sentence | implied, asserted null | no finite force takes a defect past c (P#L573); the original abstains on the same sentence; the eval's handle is not used (0.1 borrowed the status quo's calculation) |
| lorentz/free-fall-universality | PASS 100% | PASS 100% | kept | asserted-null |  |
| lorentz/gw-polarization | FAIL 37% (9.0σ) | FAIL 37% (9.0σ) (0.1: PASS 100% by F2) | kept, 0.2 |  | the manuscripts' own longitudinal wave: scalar only |
| lorentz/light-speed-isotropy | PASS 100% | PASS 100% | kept | asserted-null |  |
| lorentz/time-dilation-ives-stilwell | PASS 100% | PASS 100% | kept |  |  |
| lorentz/vacuum-dispersion-grb | PASS 100% | PASS 100% | kept |  |  |
| matter/glass-maxwell-loss-peak (not counted) | (new eval) | — | out of scope |  |  |
| matter/water-clausius-clapeyron (not counted) | (new eval) | — | out of scope |  |  |
| matter/water-sound-speed (not counted) | (new eval) | — | out of scope |  |  |
| nuclear/ame2020-binding-energies | — | — | out of scope |  | no formula in Z and N |
| nuclear/charge-radii | — | — | out of scope |  |  |
| nuclear/excitation-energies | — | — | out of scope |  |  |
| nuclear/light-nuclei-binding | — | — | out of scope |  |  |
| nuclear/mirror-energy-differences (not counted) | — | — | out of scope |  |  |
| nuclear/np-total-cross-section | — | — | out of scope |  |  |
| nuclear/separation-energies (not counted) | — | — | out of scope |  |  |
| nuclear/shell-gaps (not counted) | — | — | out of scope |  |  |
| particle/alpha-s-running | FAIL -21% (1e3σ) | — | DROPPED |  | α_s = m_e c²/E |
| particle/electron-anomaly | FAIL 33% (3e6σ) | FAIL 33% (3e6σ) | kept, F5 |  | α/2π ± (α/π)²; strict FAIL |
| particle/hadron-mass-relations | — | — | out of scope |  |  |
| particle/higgs-mass | FAIL 61% (18.3σ) | — | DROPPED |  | v/2 from λ_EW = 1/8 |
| particle/leptonic-decay-rates | — | — | out of scope |  |  |
| particle/r-ratio-continuum | — | — | out of scope |  |  |
| particle/total-cross-section-pp | — | — | out of scope |  |  |
| particle/w-mass | — | — | out of scope |  |  |

## What is the fork's own (no other theory's code is run since 0.2; F1 and F7 are imports from the MOND literature)

- **Kept from the author, unchanged**: the six static-gravity tests (geodetic part of the gyroscope included), the
  four null tests, the speed of gravitational waves, the scalar polarization of gravitational waves (FAILS),
  supernovae, chronometers and the distance ladder (K was fitted by the author to the same supernovae: those
  cells are in-sample), the strong-lensing ratio, the Tully–Fisher relation, helium.
- **The author's assertions, answered as assertions** (0.2): the constancy of G (a positive statement, P#L294)
  and the one limiting speed of matter and light (an inference from P#L573, flagged implied). Each is a sentence
  of the manuscripts, not a calculation; each equals the status quo's answer and adds nothing to it. The
  author's own row abstains on both, and a reader comparing the two rows should not count these as physics the
  fork has and the original lacks.
- **Worked out here from the author's equations** (0.2; [derivations/FIELD_EQUATION.md](derivations/FIELD_EQUATION.md)):
  the orbital decay from his scalar wave (FAILS, a sixth of the observed rate); the Einstein delay and the Shapiro
  range of the double pulsar from his one-body clock rate and index; frame dragging and α₁ = 0 from the 0i
  component of his eq. 29. The last two are Einstein's linear equation under the author's name and are marked
  `same_physics_as: status-quo`.
- **The fork's departures**: the galaxies pack (F1, F3; the form of F1 is McGaugh, Lelli and Schombert's and the
  SPARC cells are in-sample for it), the solar-system excess (F1), Saturn's quadrupole and the wide binaries
  (F7, Milgrom's field equation; the counted cell FAILS), hydrogen and the one- and two-electron ions
  (F4), BAO (F6; equal to `rh-ct` and `tired-light`), the surface-brightness exponent (a consequence of F6).
- **Answered from printed statements on 15 December** (twins of the status quo, nothing added): the stretch of
  supernova light curves (the printed decomposition of the redshift), the absence of dispersion of light and of
  gravitational waves (the printed wave operator), the inverse-square law at short range (the printed
  fourth-order equation, whose correction has a range of 10⁻²⁷ m for a kilogram), the neutrality of matter (the
  printed \|Q_p + Q_e\| = 0), and the Hall resistance (the printed R_K = Z₀/2α; read off the formula, flagged).
- **Not answered because the manuscripts give no equation for it**: the periastron advance of two comparable
  masses and the masses of PSR B1913+16 that depend on it, the preferred-frame coefficients α₂ and ξ, the
  temperature of the background radiation at redshift z, the fall of gravitational self-energy (Nordtvedt), and
  the delay of a gravitational wave in a potential. On the last two a first draft of 0.2 answered "as the status
  quo" from sentences that do not say so; the reviewer pointed out that the author's own row abstains on the
  same text, and they are out of scope here too.

## What a unified model buys here

One number fitted to supernovae by the author, K = R_h0 = 4200.4 Mpc, fixes a0 = c²/(2πK) = 1.10 × 10⁻¹⁰ m/s².
With F1 that number, and nothing fitted to any galaxy, gives the SPARC rotation curves, the radial acceleration
relation and the Tully–Fisher relation at the level at which `mond` gives them with an a0 fitted to the
galaxies (1.1 × 10⁻¹⁰). On weak lensing, where the lenses are at redshift 0.2 and the model's a0 is lower by
1/(1+z), the shape holds and the zero point is worse than `mond`'s in every reduction (see below). That link between the cosmological and the galactic scale is
the model's strongest card; it holds at redshift zero only, since the printed epoch dependence fails where it is tested (section "a0(z): two printed forms"). Two caveats, both declared: the factor 1/(2π) is
asserted, and the coincidence a0 ≈ cH0/2π has been known since Milgrom (1983), so it is a postulate informed
by data (3 bits); and the shape of the law between the two limits was fitted to these galaxies by others (10
bits, in-sample). With F1 the fork's galaxy cells are `mond`'s cells and are drawn so. What the fork adds over
`mond` on the board is therefore one thing: a0 is not a free number. What it adds besides, the fall of a0
with redshift, fails off the board (PR-002, below) and makes the one cell that tests it on the board worse
(KMOS3D speeds: χ²/dof 2.38 with the factor, 1.68 without). And the smooth law has MOND's price as well as its
passes: completed to a field equation it fails Cassini's bound in the solar system at 8.4σ, where the author's
abrupt law, which fails the galaxies, would pass.

## What fails, and what is not resolved

- **The expansion law** is the part that does not survive. DESI BAO FAIL (11.5σ on DR2); Pantheon+ nodes FAIL
  at 5.3σ (marginal, in-sample); the other supernova node evals are in TENSION; the temperature of the background
  radiation is not stated (0.1 answered T0 on a premise of its own and failed at 53σ). The law has no matter term and no sound horizon, so the acoustic scale and the absolute BAO evals are
  out of scope. I found no change inside the model that fixes this without a fitted matter density, which
  would make the expansion law ΛCDM in all but name. BAO and supernovae use different distances (r_true, r_opt),
  which breaks distance duality by r_opt/r_true (1.12 at z = 1); the author's own D_M = r_opt keeps duality and
  fails BAO at 25σ.
- **Gravity that moves** (0.2). The model's own radiation is a scalar wave: the orbit of the double pulsar
  decays six times faster than it predicts (FAIL at 1.3 × 10⁴σ), so do the orbits of three pulsars with
  white-dwarf companions (FAIL at 7.5σ, an eval of 15 December), and the null-stream test excludes a scalar wave
  at 9σ. Under the other printed dynamics there is no wave at all. Passing either needs two transverse-traceless
  modes, which the printed tensor does not have; with them, the author's eq. 29 is general relativity.
- **The unification itself.** The field equation contains no electromagnetism (it vanishes identically on any
  field strength that obeys the author's own Bianchi identity). Gravity, electromagnetism and cosmology are held
  side by side, not unified.
- **The expansion law needs an unseen source.** Put into the author's own eq. 32, the printed cosmological
  metric requires the full critical density around the observer with radial pressure equal to minus the energy
  density at every radius (de Sitter with Λ = 3/K² at the origin, thinning outward: 0.41 of the critical
  density at z = 1), and visible matter does not enter it at all
  ([derivations/FIELD_EQUATION.md](derivations/FIELD_EQUATION.md), Result 5). The manuscripts print a vacuum
  term, Λ = 2/R_h², which is two thirds of that. So "no dark energy" in this model means "no acceleration", not
  "no unseen ingredient"; the manifest's claims block lists the vacuum term with the author's own share, 0.67.
- **Two printed descriptions of a collapsed body.** The line element with α_s² = 1 − 2GM/(rc²), run down to a
  horizon, gives Schwarzschild's shadow and passes `gravity/black-hole-shadows`. The manuscripts' own
  fourth-order equation, applied by the author at r → r_c with r_c = 2GM/c², has the point solution
  Φ = −(GM/r)(1 − e^(−r/r_c)): no horizon at r_c, no circular light orbit, no shadow edge
  ([derivations/FIELD_EQUATION.md](derivations/FIELD_EQUATION.md), Result 6). The cell carries the first, which
  is printed in four documents and is what the author's own row answers with; on the second, which carries a
  weak-field equation into the strong field, there would be no shadow at all and the cell would fail. The two
  printed statements cannot both hold near r_c (reviewer's ruling: the cell stays, with this note).
- **The printed tensor is too small for the printed equation.** Eq. 29 is ten equations; the symmetric part has
  four functions. The 00 and 0i components can be satisfied; the rest cannot for moving sources.
- **The epoch dependence a0(z) = a0/(1+z) fails where it has been tested.** The fork keeps the factor, so it
  inherits the outcome of PR-002 in [evals/galaxies/prereg](../../evals/galaxies/prereg/README.md): against the published KMOS3D
  Tully–Fisher evolution the predicted shift has the wrong sign and is off by 0.6 to 0.8 dex (FAIL as
  registered; registered by the lead, not by the model's author). Since 15 December there is also a scored cell,
  `galaxies/kmos3d-peak-speed`: TENSION at χ²/dof 2.38 with the factor, 1.68 without it. The factor stays in 0.2
  (section "a0(z): two printed forms").
- **F1 is algebraic.** It is a law for g given g_N, like MOND's; the fork gives no field equation from which
  it follows.
- **With F1 the solar system fails** (counted): `dynamics/saturn-external-field-quadrupole`, FAIL at 8.4σ. The
  author's law as printed passes it; the fork's repair does not. Details in "A bound system in the Galaxy's field".
- **Without F1 the SPARC passes are gone.** The fork's passes on SPARC are McGaugh's function with a computed
  a0. With the printed plateau law in its place the rotation curves are in TENSION (median χ²/n 2.28), the
  binned relation FAILS at 10.2σ and outer-from-inner FAILS. The table is in the next subsection.
- **Weak lensing out of sample** (three reductions of the KiDS-1000 lenses by Mistele et al., none counted: the
  counted `galaxies/kids-lensing-rar` is Brouwer et al.'s reduction of the same lenses, a marginal PASS). The
  shape of the law holds to 1 Mpc; the zero point is low by 15% in speed (`mond`: 9–10%), which is 2.8 to 2.9
  times the stellar-mass systematic the authors quote. It reads PASS on the reduction with a profiled common
  mode (`galaxies/lensing-rar-deprojected`: χ²/dof 0.57, `mond` 0.57), and TENSION and FAIL on the two Tully–Fisher evals as
  scored, with the systematic per stack (`lensing-btfr` 3.34, `mond` 1.75; `lensing-circular-velocity` 4.31,
  `mond` 2.40). Those two numbers are for F1 at the named radius; with the far plateau, which the row answered
  until 20:15 on 15 December, they were 4.41 and 4.97 (section "The speed at a named radius"). For the plateau
  answer the reviewer's script gives PASS and TENSION if the systematic is treated as one common offset (1.98 and
  2.34; `mond` 1.06 and 1.60; [review/lensing_btfr_common_mode.py](../../review/lensing_btfr_common_mode.py)); it has not been rerun for the new answer. The tie of a0 to the
  Hubble radius, with the 1/(1+z) at the lenses' redshift, makes the zero point worse than `mond`'s fitted a0 in
  every reduction. Nothing was retuned.
- **Rotation curves** pass only marginally and in-sample: median galaxy χ²/n 1.87 with a bootstrap interval
  [1.69, 2.17] that straddles the edge of 2, and TENSION on the holdout. Outer-from-inner is in TENSION.
- **The atom** is Bohr's with reduced mass: every atomic cell FAILS the strict verdict; fine structure and the
  Lamb shift are out of scope; the 9/160 term in the helium closure is asserted.
- **The electron anomaly** FAILS.
- **Asserted nulls.** The isotropy of light, the universality of free fall, the isotropy of the electron's inertia
  and the constancy of G are the author's assertions. None is derived from the medium; docs/GAPS.md states, for each, the equation that a derivation would
  have to produce.
- **Out of scope**: nuclei, hadrons, cross sections, decay rates, the W mass, α and m_p/m_e, the CMB acoustic
  scale and primordial spectrum, condensed matter, intervals within a shell, excited two-electron levels; and
  now also α_s and the Higgs mass.

### The printed plateau law in place of F1 (a table; the scored row is not changed)

The author prints three zones and no function between them
([P#L1679-L1717](https://github.com/lilalittle/asymmetric-tensor/blob/1e07bee2e765b237301ef8e69491dc4f3957f010/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L1679)):
Newtonian inside r_t = √(G M_bar/a0), with M_bar the whole baryonic mass; a plateau v⁴ = a0 G M_bar from r_t to
R_max = v/H0; decoupling outside. The law is global. On 15 December I put ν(y) = max(1, 1/√y), y = g_N/a0, in
place of F1's smooth function in a scratch copy of the harness and ran every galaxy eval
([derivations/yield_law_readings.py](derivations/yield_law_readings.py), output in
[yield_law_readings.out](derivations/yield_law_readings.out)). What that substitution is depends on the eval:

- For a point-mass lens beyond r_t it **is** the printed plateau, g = √(a0 G M)/r. All 29 points of the stacked
  KiDS relation lie beyond r_t, so that line is the author's printed plateau with the fork's single index (F3).
- On SPARC it is the two regimes applied at every radius with the enclosed mass. That is **not printed
  anywhere**; it is a reading made that evening, after the data were seen. Read globally as printed, the law is
  the frozen row's.

| eval | the fork as scored (F1) | the printed plateau law (with F3) | frozen original (three zones as printed, two indices) | mond (F1's function, a0 fitted) |
|---|---|---|---|---|
| galaxies/sparc-rotation-curves | PASS marginal, median χ²/n 1.87 (χ² 11977.5 on 2700) | point by point with the enclosed mass (not printed): TENSION marginal, 2.28 (21638.8) | FAIL, 7.52 (50425.9) | PASS marginal, 1.87 (11977.2) |
| galaxies/sparc-rar-binned (not counted) | PASS, χ² 9.60 on 14 | FAIL 10.2σ, 146.86 on 14 | FAIL 10.2σ, 146.86 on 14 | PASS, 9.72 on 14 |
| galaxies/sparc-outer-from-inner (not counted) | TENSION, median 2.85 | point by point (not printed): FAIL, 6.36 | FAIL, 5.34 | TENSION marginal, 2.13 |
| galaxies/sparc-btfr (not counted) | PASS, χ² 138.7 on 123 (F1 at the last radius) | at the last radius, with the enclosed mass (not printed): PASS, 174.4 on 123 | the plateau: PASS marginal, 237.3 on 123 | PASS, 138.5 on 123 |
| galaxies/kids-lensing-rar | PASS marginal, χ² 44.93 on 29, p = 0.030 | the printed plateau: PASS, 38.36 on 29, p = 0.114 | TENSION marginal, 59.98 on 29 | PASS, 42.69 on 29, p = 0.049 |
| galaxies/lensing-rar-deprojected (not counted) | PASS, χ² 8.53 on 15 | PASS, 7.84 on 15 | PASS, 7.84 on 15 | PASS, 8.54 on 15 |
| galaxies/lensing-btfr (not counted) | TENSION marginal, χ² 23.36 on 7 | the printed plateau: FAIL marginal, 30.86 on 7 | the same: 30.86 on 7 | PASS marginal, 12.27 on 7 |
| galaxies/lensing-circular-velocity (not counted) | FAIL marginal, χ² 30.19 on 7 | the printed plateau: FAIL, 34.79 on 7 | the same: 34.79 on 7 | TENSION marginal, 16.79 on 7 |
| galaxies/kmos3d-peak-speed (counted; selected) | TENSION marginal, χ² 276.0 on 116 | Newtonian where g_N > a0(z), as the author says (P L1702), the plateau term elsewhere: TENSION marginal, 426.6 on 116 | the plateau at every radius: FAIL, 1015.0 on 116 | PASS marginal, 195.7 on 116 |
| galaxies/slacs-light-vs-matter | PASS, χ² 2.00 on 5 (every row gives this) | the same | the same | the same |
| dynamics/solar-system-extra-acceleration | PASS (excess exponentially small) | PASS (excess exactly zero above a0) | PASS | abstains |

The status quo: rotation curves TENSION marginal (median 2.11), KiDS FAIL (χ² 132.5 on 29), outer-from-inner PASS
marginal (1.93), KMOS3D PASS (166.3 on 116). Newton with the visible matter only: KMOS3D FAIL marginal (501.0 on
116). With a constant a0 in place of a0/(1+z) the plateau column changes on the evals at a redshift only:
KiDS 36.64 on 29, lensing-btfr TENSION marginal (16.79 on 7), lensing-circular-velocity TENSION (19.53 on 7),
KMOS3D TENSION (366.2 on 116). The table was first made at 20:05 on 15 December; the rows for sparc-btfr, the two
lensing Tully–Fisher evals and KMOS3D are from the rerun at 20:14, after the change described in the next
subsection.

One more printed form, in the same script. At step 5 of the same section (P L1658-L1661) the acceleration in the
annulus is printed as a **sum**, a = G M_bar/r² + c²k/(2αP_c r), and the matching at r_t makes the second term
√(a0 G M_bar)/r; step 6 then equates the second term alone to v²/r, which is the plateau. Read as the sum, the
acceleration jumps from a0 to 2a0 at r_t and ν(y) = 1 + 1/√y below a0. Point by point, with F3, that gives:
rotation curves TENSION (median 2.52, χ² 68561 on 2700), binned relation FAIL (150.3 on 14), outer-from-inner FAIL
marginal (4.43), KiDS PASS marginal (51.72 on 29), lensing-rar-deprojected PASS (9.73 on 15). It is worse than the
plateau alone on every galaxy eval that distinguishes them.

What the table says, and what it does not:

1. **The author's plateau fits the stacked weak lensing better than McGaugh's function does with the same a0,
   once the second index is dropped** (38.4 against 44.9 on 29 points; the frozen row's 60.0 comes from the
   second, cylindrical index and its terminal ring at R_max, which the frozen row implements as printed, P L1736-L1755, not from a different law). That is a statement about one reduction of one data set,
   read after the fact. It is not a pass of the fork: the fork's scored cell there is F1's, marginal.
2. **The three-zone law does not fit rotation curves in either reading.** Read globally as printed it FAILS
   (median 7.52). Read point by point it is in TENSION on the curves and is excluded at 10.2σ by the binned
   relation of the same galaxies in the same range of accelerations. So the fork's SPARC passes are F1's, which
   is to say McGaugh's function, and nothing of the model's except a0.
3. **Why the scored row keeps F1** (the reviewer's ruling of 15 December, which the lead adopted after first
   ruling the other way on my proposal). The row was defined (at 19:56 on 15 December) as the author's statements plus four declared
   repairs before this table existed. Any change of the galaxy law made now is made knowing its outcome on all
   of these evals; flagging the cell would hide it from one counter and would not make the choice blind. The
   switch would also have shown a firm pass on KiDS for a law that the binned SPARC relation excludes at ten
   sigma, and that relation is uncounted only because it shares galaxies with the rotation curves. I proposed
   the switch; the proposal was wrong for these reasons and is recorded here with its numbers.
4. The question this leaves for the author is item 15 of
   [docs/QUESTIONS_FOR_THE_AUTHOR.md](docs/QUESTIONS_FOR_THE_AUTHOR.md). If he answers it, the row follows his
   answer, whatever it does to the cells.

### The speed at a named radius (galaxy.tully_fisher; a change of 15 December, with its history)

Until 20:15 PST on 15 December the observable `galaxy.tully_fisher` answered the far plateau, v⁴ = a0(z) G M_bar,
whatever the case asked. A new eval, `galaxies/kmos3d-peak-speed`, asks for the largest circular speed of discs at
redshift 0.6 to 2.6 and names the radius (2.2 scale lengths) and the Newtonian speed of the baryons there. At that
radius and with a0/(1+z) the far plateau lies below the Newtonian speed, which is nobody's claim: the author
himself says high-redshift discs rotate as Newton says
([P#L1702](https://github.com/lilalittle/asymmetric-tensor/blob/1e07bee2e765b237301ef8e69491dc4f3957f010/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L1702)).
So when a case names a radius and the Newtonian speed there, the fork now answers with its galaxy law at that
point, v² = ν(g_N/a0(z)) V_bar², the law its rotation curves use; without those inputs it answers the plateau as
before. `mond`'s row already answers this way.

History, because the order of events matters. I told the eval's author what the fork would answer before his eval
was in the tree, and wrote the branch then (20:10). Two faults of mine followed. First, I ran `galaxies/*` to check
that nothing else had moved; the new eval had landed in the meantime, so I saw its number before the commit.
Nothing was changed after seeing it. Second, I had not checked that three older evals carry the same two inputs;
they moved. For those three the change was made after the data and knowing `mond`'s numbers. I put the choice to
the reviewer (keep one rule; key the rule to the new eval; or revert to the plateau everywhere), and he ruled for
one rule, with the conditions this subsection meets.

KMOS3D, χ² on 116 degrees of freedom (PASS up to 2 per degree, TENSION up to 4):

| | χ² | per degree | verdict |
|---|---|---|---|
| **F1 at the radius with a0/(1+z): the scored cell** (the fork is under selected_for in this eval) | 276.0 | 2.38 | TENSION marginal |
| the author's printed law at that radius: Newtonian where g_N > a0(z), the plateau term elsewhere | 426.6 | 3.68 | TENSION marginal |
| Newton with the visible matter only (row `newton`) | 501.0 | 4.32 | FAIL marginal |
| F1 with a constant a0 (`mond`'s cell; the fork's reading C gives 1.68) | 195.7 | 1.69 | PASS marginal |
| the far plateau at every radius (the frozen original) | 1015.0 | 8.75 | FAIL |
| the status quo | 166.3 | 1.43 | PASS |

What this says: the author's own law at that radius is close to Newton's and does worse than the fork's cell; the
smooth function (F1, an import) is what lifts the fork to 2.38; and the printed fall of a0 with redshift makes
the cell worse than a constant a0 would (2.38 against 1.69). It is the same situation as in the SPARC table above.

The three older cells, none counted, before and after:

| eval | far plateau (until 20:15) | F1 at the named radius (now) | mond | why it moves |
|---|---|---|---|---|
| galaxies/sparc-btfr | PASS marginal, χ² 237.3 on 123 | PASS, 138.7 on 123 (1.128 per degree) | 138.5 (1.126) | at the last measured radius F1 has not reached its far limit, and the baryons inside it are not a point mass. After the change this is McGaugh's function on the galaxies it was fitted to; the cell is now declared in-sample for the form of F1, and a firm PASS here is not the model's |
| galaxies/lensing-btfr | FAIL marginal, 30.86 on 7 (4.41) | TENSION marginal, 23.36 on 7 (3.34) | 12.27 (1.75) | at 300 kpc F1 lies above its far limit: ν ≈ 1/√y + ½, so v² exceeds the plateau's by half the Newtonian v² |
| galaxies/lensing-circular-velocity | FAIL, 34.79 on 7 (4.97) | FAIL marginal, 30.19 on 7 (4.31) | 16.79 (2.40) | the same, at 1 Mpc, where the Newtonian part is smaller |

### A bound system in the Galaxy's field: Saturn's orbit (counted, FAIL) and wide binaries (not counted)

Three evals that landed on 15 December ask what a galaxy law does to a small system that falls in the Galaxy's
field, which at the Sun is about twice a0: `dynamics/saturn-external-field-quadrupole` (Cassini ranging; counted)
and the two analyses of Gaia wide binaries, `galaxies/wide-binaries-chae2023` and `-banik2024`, which contradict
each other and are not counted.

- **The author's law as printed passes Cassini's bound.** His zones make the solar neighbourhood Newtonian (the
  Galaxy's field there exceeds a0), and the one paragraph on systems inside a host defers "the full orbital
  calculus of this multi-body entrainment"
  ([P#L1759-L1762](https://github.com/lilalittle/asymmetric-tensor/blob/1e07bee2e765b237301ef8e69491dc4f3957f010/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L1759-L1762)).
- **The fork's repair F1, which is what buys the SPARC cells, costs a counted FAIL here.** F1 is a law for an
  isolated, symmetric system. Completed to a field equation it is quasi-linear MOND, and for this ν that equation
  puts a quadrupole of 2.83 × 10⁻²⁶ s⁻² into the Sun's field, 8.4σ from Cassini's (3 ± 3) × 10⁻²⁷. On this eval
  the frozen original is better than the fork.
- **The literal reading of F1 would pass the quadrupole and is excluded by a dipole.** Applied body by body
  (each body accelerated by ν(|g_N|/a0) g_N with g_N the Newtonian field of everything else), F1 has no
  quadrupole near the planets, because there the Sun's field is far above a0. But the same reading makes the Sun
  fall in the Galaxy with ν_e g_Ne and a planet with g_Ne: a uniform acceleration of every planet relative to
  the Sun of (ν_e − 1) g_Ne = g_e − g_Ne, which is 6.6 × 10⁻¹¹ m/s² for the Galactic field of the Cassini eval
  (1.9 × 10⁻¹⁰) and 6.8 × 10⁻¹¹ for that of the wide-binary evals, away from the Galactic centre. No eval asks for
  it; it would displace the centre of each orbit by that acceleration over the square of the orbital angular
  frequency, which is far outside what ranging allows. So the literal law is not a law for a bound system, and a
  PASS obtained from it would not have been earned.

**The import, declared** (the reviewer's ruling of 15 December, on my report of the dipole): for a system inside a
field the fork takes the field equation of Milgrom's quasi-linear MOND, ∇·g = ∇·[ν(|g_N|/a0) g_N], which reduces to
F1 in spherical symmetry. It is not the author's and not derived from the medium; it is what the row `mond`
postulates for the same purpose; it is charged 1 bit (the choice between the two known completions, made after the
numbers were known); the three cells are marked `same_physics_as: mond` and `stated: false`. The quadrupole
integral is written out in [modules/galaxies.py](modules/galaxies.py) and agrees with the reviewer's independent
evaluation ([review/q2_external_field_check.py](../../review/q2_external_field_check.py): 2.828 × 10⁻²⁶ s⁻²).
With this import the price of F1 is MOND's price in every system.

The wide binaries, four readings (none counted; the two analyses disagree by more than ten standard errors):

| reading | Chae 2023, bins at g_N = 10⁻⁸·⁹¹ and 10⁻¹⁰·¹⁵ m/s² (measured +0.048 ± 0.010 and +0.154 ± 0.018 dex) | Banik et al. 2024, g_N a hundredth of the Galaxy's field (measured −0.004 ± 0.009 dex) |
|---|---|---|
| **scored**: the field equation's flux integral (= `mond`'s, with the computed a0) | +0.016, +0.117: TENSION, 3.4σ (χ² 14.96 on 2) | +0.125: FAIL, 13.8σ |
| a reading, not scored: F1 star by star, equal masses | +0.042, +0.117: would read PASS (χ² 4.45 on 2) | +0.125: FAIL, 13.8σ |
| a reading, not scored: F1 with the pair's own field only | +0.016, +0.259 | +0.886 |
| the author's zones as printed: Newtonian at the Sun, ratio 1 | 0, 0: the status quo's answer, FAIL 9.4σ | 0: the status quo's answer, PASS |

The star-by-star reading depends on the mass ratio, which the eval does not give (two equal stars each feel half
of G M/r² from the other, so the boost in the upper bin is 0.042 dex; with a light companion it is the flux
integral's 0.016). I first scored that reading with equal masses, saw that its pass on Chae's analysis hung on
the assumption, found the dipole when the Saturn eval arrived, and reported both; it was never committed as the
row's answer. If Banik et al. are right, F1 in the Galaxy's field is excluded at the Sun with no free number, as
MOND is, and the author's printed zones pass; if Chae is right, the printed zones fail at 9.4σ. This is item 16
of the questions for the author.

Would a sharper law repair it? No. [derivations/sharper_yield_laws.py](derivations/sharper_yield_laws.py) walks the
family ν_d(y) = [1 − exp(−y^(d/2))]^(−1/d) from F1 (d = 1) to the abrupt law (d → ∞) in a scratch copy: the binned
SPARC relation needs d below about 1.2 and Cassini needs d above about 3, so no member passes both. For d = 3 or 4
the counted cells alone would all read PASS, because the median over whole rotation curves barely notices the
shape of the transition, while the uncounted binned relation of the same galaxies rejects those members at χ² of
92 to 110 on 14. The table and that warning are in [docs/GAPS.md](docs/GAPS.md), "What it would take". No member
is adopted.

## The vacuum term (cosmology/dark-energy-density, not counted)

This cell is a place to check a printed claim. It is **not** a cross-sector success of the model, and the eval
names the row under `selected_for`, because the author prints both the formula and its comparison with Planck,
and the reviewer computed the outcome before the row was run.

The author spreads "the total tension of the spacetime manifold", c⁴/G, over the area of the causal horizon and
gets a vacuum pressure P_macro = c⁴/(4πG R_h²), which he writes as Λ = 2/R_h² and compares with Planck's Λ
"to within 4%" ([P#L294-L317](https://github.com/lilalittle/asymmetric-tensor/blob/1e07bee2e765b237301ef8e69491dc4f3957f010/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L294-L317)). As a density in Planck units that is l_p²/(4πR_h²). The fork answers with it
(lead's ruling, made before the cell was written) and with the row's **one** horizon, K = 4200.4 Mpc, the same
number that fixes a0 and the chronometer rate. Result: **TENSION, 3.3σ** (9.3% high; run without probes).

Three facts belong next to that number.

1. With the R_h the author quotes beside the formula, 1.37 × 10²⁶ m, which is the expansion rate of the CMB fit
   and not his own K, the answer would be 2.6% low and would pass. The row does not take one horizon for this
   cell and another for the rest.
2. The eval's number is the constant density that a ΛCDM fit infers from an accelerating expansion. This model
   has no accelerated expansion; its Λ falls as 1/t² and does nothing in its own distance laws (the supernova
   dimming is attributed to refraction). The eval's first caveat says that a theory in which the acceleration
   has another cause has no such density. So what is compared is a vacuum pressure of the model against a
   quantity the model says is not there.
3. Put into the author's own field equation, his cosmological metric needs the full critical density with
   pressure −ρc², not two thirds of it ([derivations/FIELD_EQUATION.md](derivations/FIELD_EQUATION.md), Result 5).
   Three numbers for the same vacuum: 2/3 as printed, 0.73 with the row's K against the eval's expansion rate,
   1 by his equation.

## a0(z): two printed forms (a finding for the author)

The manuscripts print the epoch dependence of the acceleration scale twice, and the two forms contradict each
other.

- The z-form, **a0(z) = a0/(1+z)**: [P#L1677](https://github.com/lilalittle/asymmetric-tensor/blob/1e07bee2e765b237301ef8e69491dc4f3957f010/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L1677), [P#L1698](https://github.com/lilalittle/asymmetric-tensor/blob/1e07bee2e765b237301ef8e69491dc4f3957f010/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L1698), [C#L1250-L1255](https://github.com/lilalittle/asymmetric-tensor/blob/1e07bee2e765b237301ef8e69491dc4f3957f010/Continuum%20Mechanics/Cheat%20Sheet%20-%20Condensed.tex#L1250-L1255). It is derived from an
  "apparent Hubble parameter" H0(z) = c/(R_h0(1+z)), the slope dv0/dr of the velocity profile along our own line
  of sight ([C#L1044-L1046](https://github.com/lilalittle/asymmetric-tensor/blob/1e07bee2e765b237301ef8e69491dc4f3957f010/Continuum%20Mechanics/Cheat%20Sheet%20-%20Condensed.tex#L1044-L1046)), and the author draws a conclusion from it: early galaxies never reach the yield
  limit and rotate as Newton says ([P#L1698-L1702](https://github.com/lilalittle/asymmetric-tensor/blob/1e07bee2e765b237301ef8e69491dc4f3957f010/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L1698-L1702)).
- The t-form, **ā_h(t) = c/(2πt)**, printed in the same box next to the z-form ([C#L187](https://github.com/lilalittle/asymmetric-tensor/blob/1e07bee2e765b237301ef8e69491dc4f3957f010/Continuum%20Mechanics/Cheat%20Sheet%20-%20Condensed.tex#L187)). With the author's own
  t(z) = τ0/(1+z) ([C#L889](https://github.com/lilalittle/asymmetric-tensor/blob/1e07bee2e765b237301ef8e69491dc4f3957f010/Continuum%20Mechanics/Cheat%20Sheet%20-%20Condensed.tex#L889)) and "local scale radius at the epoch of emission" R_h(z) = R_h0/(1+z)
  ([C#L897](https://github.com/lilalittle/asymmetric-tensor/blob/1e07bee2e765b237301ef8e69491dc4f3957f010/Continuum%20Mechanics/Cheat%20Sheet%20-%20Condensed.tex#L897)) it is **a0·(1+z)**: the opposite sign.

The fork is inconsistent here too, and 0.2 does not hide it: its chronometer answer uses the expansion rate
(c/K)(1+z) of the galaxy's own epoch, while its a0 uses the author's apparent rate c/(K(1+z)).

What each reading does (nothing was retuned; [derivations/a0_epoch_readings.py](derivations/a0_epoch_readings.py) runs the
three in a scratch copy and leaves the row untouched; [output](derivations/a0_epoch_readings.out)):

| reading | KMOS3D Tully–Fisher shift of the far plateau at z = 0.9, 2.3 (measured −0.44, −0.27 dex; tolerance 0.15, 0.20) | kmos3d-peak-speed (speed at 2.2 scale lengths) | kids-lensing-rar | lensing-btfr | lensing-circular-velocity | lensing-rar-deprojected |
|---|---|---|---|---|---|---|
| **K**: a0/(1+z), printed; **the row carries this** | +0.28, +0.52: misses by 0.72, 0.79. FAIL | TENSION 2.38 | PASS marginal, χ²/dof 1.55 (90%) | TENSION 3.34 | FAIL 4.31 | PASS 0.57 |
| C: a0 constant | 0, 0: misses by 0.44, 0.27. FAIL | PASS 1.68 | PASS 1.47 (94%) | PASS 1.73 | TENSION 2.37 | PASS 0.57 |
| R: a0·(1+z), the t-form | −0.28, −0.52: misses by 0.16, 0.25. FAIL | PASS 1.37 | PASS 1.41 (96%) | PASS 0.74 | PASS 1.12 | PASS 0.57 |

(Rerun at 20:16 on 15 December after the change of `galaxy.tully_fisher` described under "The speed at a named
radius"; with the far plateau the two lensing Tully–Fisher columns read K 4.41 and 4.97, C 2.40 and 2.79, R 1.07
and 1.34.)

All three fail the registered test, which was about the far plateau. R would turn the lensing cells and the KMOS3D
cell into passes, and that is the reason it is not adopted: the row keeps K on the reviewer's ruling. K is the form the author derived and argued from; C and
R would be chosen after seeing KMOS3D and the lensing zero point, would move only cells whose data I have seen,
and would still fail PR-002. Under C the fork's answer on `kids-lensing-rar` is `mond`'s
to 7 parts in 10⁴ (the two a0 differ by 0.3%), so a better cell there would be MOND's, not the model's. Which
form the author means is a question for him.

## The Bell tests (0.2)

The manuscripts say that Bell's theorem is "a geometric category error": an entangled pair is "a continuous
loop", changing one detector "redefines the integration limits" of the whole, and the correlation is a
sesquilinear product of eigenvectors ([P#L2267](https://github.com/lilalittle/asymmetric-tensor/blob/1e07bee2e765b237301ef8e69491dc4f3957f010/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L2267)). The entry stands in the section the author labels a roadmap
([P#L2215](https://github.com/lilalittle/asymmetric-tensor/blob/1e07bee2e765b237301ef8e69491dc4f3957f010/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L2215)) and prints no formula that yields a number. The fork therefore answers with what the model's
stated structure gives ([modules/quantum.py](modules/quantum.py)):

- a measurement ends with the defect along or against the analyser axis, deterministically
  ([P#L1893-L1926](https://github.com/lilalittle/asymmetric-tensor/blob/1e07bee2e765b237301ef8e69491dc4f3957f010/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L1893-L1926));
- a pair shares one orientation;
- nothing in the medium travels faster than c ([P#L839-L844](https://github.com/lilalittle/asymmetric-tensor/blob/1e07bee2e765b237301ef8e69491dc4f3957f010/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L839-L844)), and in these experiments each setting is chosen
  too late for anything at c to reach the other side. So the result on one side cannot depend on the other
  side's setting, whatever the "loop" is.

Together these are a local model, and for a singlet they give E = −(1 − 2|θ|/π): Bell's own 1964 example, which
reaches S = 2 and no more. The fork's numbers on the atom experiment therefore equal those of the row
`local-hidden-variables`.

| eval | the fork's own answer | verdict (run without probes, 2026-12-15) |
|---|---|---|
| quantum/bell-atoms-munich-2016 | linear correlation, contrast and axis offset from the calibration sample | FAIL, 5.7σ (χ²/dof 6.6); identical to `local-hidden-variables` |
| quantum/bell-photons-innsbruck-1998 | the linear correlation against the bias voltage, five numbers from the calibration rows | FAIL, 63σ (χ²/dof 53) |
| quantum/bell-photons-nist-2015 | pairs both horizontal or both vertical, each photon passed or blocked by its polarizer: R ≈ 0.6 | FAIL, 36σ (any local model has R ≤ 1; measured 1.109 ± 0.020) |

Two readings in this are mine and are marked so in the manifest: that a defect arriving within a quarter turn of
the analyser axis ends along it (the manuscripts give the two end states, not the rule), and that a
non-maximally entangled state is a mixture of orientations (a model of orientations has no amplitudes for
pairs). Neither can rescue the cells: the verdict is fixed by locality, and the deterministic reading is the
more favourable one (the alternative, a click with probability cos², gives S = √2). The manuscripts' claim that
the model reproduces the quantum correlations is declared as `entanglement: denied` in the manifest's claims,
because what it denies is that the correlations need anything beyond a classical field. To pass these evals the
model would need either an influence faster than light, which it forbids, or settings that are not free.

## The packs added in the third session

Runs without probes, 2026-12-15. "Twin" means the answer is Newton's, Maxwell's, Lorentz's or Einstein's, reached
from a statement the manuscripts make; it is declared `same_physics_as` and adds nothing. What each out-of-scope
row would take is in [docs/GAPS.md](docs/GAPS.md).

| eval | the fork | how |
|---|---|---|
| quantum/bell-atoms-munich-2016 | FAIL 72% (5.7σ) | own: local model (section above) |
| quantum/bell-photons-innsbruck-1998 | FAIL 53% (63σ) | own: local model |
| quantum/bell-photons-nist-2015 | FAIL 21% (36σ) | own: local model |
| quantum/ghz-four-photons-2003 | FAIL (100σ) | own: a local model's fourth correlation; identical to `local-hidden-variables` |
| quantum/delayed-choice-single-photon-2006 | — | out of scope: the manuscripts do not say whether light is absorbed in indivisible portions |
| electromagnetism/hertz-wave-speed-air (not counted) | PASS 100% | twin: delay = distance/c |
| electromagnetism/inverse-square-cavendish-1773, inverse-square-maxwell-1879 | PASS 100% | twin: q = D − 3 (the printed inverse square; the response to the number of dimensions is Gauss's law redone here) |
| electromagnetism/units-ratio-light-speed | PASS 94% | twin, implied: Coulomb's law with the Lorentz transformation |
| electromagnetism/stellar-aberration-1729 | PASS 99% | twin, implied: the medium is not carried along |
| electromagnetism/fizeau-drag-1886 | PASS 100% | twin, implied: matter obeys the Lorentz transformation of light |
| atomic/rydberg-from-e-m-h-1924 | PASS 100% | implied twin of `bohr`: the printed transition energy over h; written knowing that it passes (the eval names bohr under selected_for) |
| atomic/franck-hertz-1914 | PASS 100% | implied twin of the status quo: hc/(eλ) of the resonance line |
| cosmology/supernova-time-dilation | PASS 100% | implied twin of every expanding model: the printed redshift is a product of clock-rate and Doppler factors (C L940-L966), each of which holds for any train of signals, so durations stretch by exactly (1+z) |
| cosmology/supernova-spectral-aging | PASS 94% | the same |
| atomic/sodium-doublets (not counted), atomic/valence-electron-ionization | out of scope | no statement on atoms with more than two electrons; no spin-orbit coupling |
| lorentz/vacuum-dispersion-lhaaso | PASS 100% | twin: the printed wave equation of light has no dispersive term |
| gravity/short-range-inverse-square | PASS 100% | from the printed fourth-order equation: one Yukawa term of strength −1 and range 2GM/c², zero at laboratory ranges; Newton's answer in the tested window |
| dynamics/saturn-external-field-quadrupole | **FAIL (8.4σ)** | F1 completed to the quasi-linear field equation (declared import, mond's cell); the author's printed zones would pass |
| galaxies/wide-binaries-chae2023, -banik2024 (not counted) | TENSION 3.4σ, FAIL 13.8σ | the same field equation's flux integral |
| galaxies/kmos3d-peak-speed | TENSION (χ²/dof 2.38) | F1 at the named radius with a0/(1+z); selected |
| dynamics/pulsar-white-dwarf-orbital-decay | **FAIL (7.5σ)** | the scalar wave: a sixth of Einstein's rate; no dipole assumed |
| cosmology/tolman-surface-brightness (not counted) | PASS (2.5σ) | the fork's F6 consequence: (1+z)⁴ (r_opt/r_true)², exponent about 4.3; not excluded, and not distinguished from 4 by these data |
| dynamics/gw-graviton-mass, electromagnetism/quantum-hall-graphene-gaas-2011, particle/neutrality-of-matter-sf6 | PASS | twins by kept or printed statements: waves at c whatever the frequency; R_K = Z₀/(2α); \|Q_p + Q_e\| = 0 |
| lorentz/fine-structure-drift, quantum/collapse-radiation-gran-sasso | out of scope | needs the author: whether α stays fixed while the medium changes with epoch, and whether matter at rest radiates, are not stated (first answered from silence; withdrawn) |
| cosmology/tolman-uv-surface-brightness (not counted) | out of scope | needs the size evolution of disc galaxies |
| quantum/bell-spins-delft-2015 (not counted) | PASS (1.3σ) | the same local linear correlation that fails the three counted Bell tests; this experiment's 245 trials do not exclude it by much. Not a success of the model |
| cross/big-g-matter-wave, cosmology/cmb-spectrum-firas, cross/primordial-helium, particle/proton-decay-superkamiokande | out of scope | no wave equation for the atom; no thermal history; no rule or rate for reconnections that would change the number of baryons |
| electromagnetism/photoelectric-millikan-1916, compton-shift-1923 | — | out of scope: nothing is printed about photoemission from a metal or scattering by a free electron (needs the author) |
| electromagnetism/gyromagnetic-barnett-1915, stern-gerlach-1922, cathode-rays-thomson-1897 | — | out of scope: the electron's moment is asserted, its angular momentum and the atom's shells are not; m_e and e are inputs |
| electromagnetism/blackbody-radiation-constants, triboelectric-series-polymers, triboelectric-sign-inorganic | — | out of scope |
| mechanics/principia-third-law | PASS 99% | twin of Newton, from the printed Newtonian limit |
| mechanics/moon-test | PASS 100% | twin of Newton |
| mechanics/cavendish-earth-density-1798, sound-speed-air | — | out of scope: G is an input; no thermodynamics of a gas |
| radiation/pair-escape-peaks-hpge | PASS 100% | twin: the annihilation line is stated (two waves carrying 2mc²); the escape peaks are implied |
| radiation/compton-edge-hpge, compton-cross-section-xcom, k-alpha-x-ray-lines | — | out of scope |
| particle/* added tonight (jets, colour factors, Michel parameters, lepton universality, the muon anomaly, parton sums, Regge trajectories, glueballs) | — | out of scope |

What the new packs show about the model. The one place where tonight's evals ask a medium model something only
it can answer is the Bell and GHZ tests, and there its own answer fails. Everywhere else it either repeats
Newton and Maxwell from statements it keeps, or is silent because the manuscripts never say how light and
matter exchange energy. The inverse-square evals ask why a field spreads in three dimensions: the model's answer
is that its background is three-dimensional and flat, which is an assumption, not an explanation.

## Cost

**Version 0.2 in the final run of 15 December** (scoreboard/scoreboard.json): knob bits 157.9, of which the
declared charges 17.0, the parameters (the author's K and the label of the fitted form of F1) 37.9, and 13
counted literals 103.0; the original has 43.2. The thirteen literals, as the harness lists them: the two
sixteenths of the helium closure; the coefficients 3/2 and 13 of the scalar-wave rate and the grid size of its
orbit average; 9/4 and two 3/2 in the quadrupole and the tide; a grid size and 360 in the Bell module; the
arcsecond; and two numbers that stand in sentences and not in formulas (the "1100" of a reason for declining and
the "29" of the author's equation number). None is fitted; all are charged. Nothing is
borrowed (borrowed bits 0). Bits of the measurements reproduced 11293 (the original 9228). On the 52 cells it
answers, against the status quo: identical 30, the same within errors 4, worse 15, better 3, of which none
without a qualification (marginal, in-sample or selected); firm passes that differ from the status quo's
answer and that the status quo lacks: 0.

The table below is from the last run with probes **of version 0.1** (the original's numbers there are from the final run of the second session's board); it is kept to show what the borrowed general relativity of 0.1 was worth.

| | original | fork |
|---|---|---|
| knob bits (numbers carried in the source, declared parameters, charges) | 39.9 | 50.9 |
| of which: the author's K = 4200.4 Mpc | 16.6 | 16.6 |
| of which: literals in the code | 23.3 | 13.3 (the 5/16 and 3/16 of the helium closure) |
| of which: the label of the fitted form of F1 | 0 | 6 |
| of which: declared charges (form of F1 10, the 1/(2π) 3, choice of F6 2; since then 1 for the choice between the two printed dynamics and 1 for the field equation that completes F1, 17 in all) | 0 | 15 |
| of which: literals in borrowed modules | 0 | 0 |
| numbers fitted at run time (fit-rank probe) | 0 | 0 |
| bits of the measurements reproduced | 9065 | 10400 |
| counted evals passed | 14 | 22 |
| of those, with an answer of its own (not borrowed) | 14 | 15 |
| closeness of the answers given | 79% | 91% |

In 0.1 the fork moved up and to the right of the original: more was reproduced and more was carried, and most of
the gain in passes was borrowed general relativity (F2). In 0.2 that gain is gone from this row by design; what
remains above the original is the galaxies pack (which the board draws as "= mond", because with F1 it is MOND
with a computed a0), the higher closeness of the failing BAO, hydrogen and ion cells, and the cells listed in the
changelog, none of which is a firm pass that the status quo lacks.

No number in the fork was fitted by me. The one fitted number is the author's K (declared `fitted`, in
[observables.d/_shared.yaml](observables.d/_shared.yaml)); the form of F1 is declared as a fitted choice
(`yield_law`, [observables.d/galaxies.yaml](observables.d/galaxies.yaml)). The charges are in
[theory.yaml](theory.yaml).

## Changelog

### 0.2 (2026-12-15, third session)

The row now carries the model's own answers only. Numbers are from runs without probes on 2026-12-15;
"0.1" is the final board of the second session.

| change | cells | 0.1 → 0.2 |
|---|---|---|
| A table, no change of any cell: the printed plateau law in place of F1, run in a scratch copy on every galaxy eval after the reviewer ruled that the scored row keeps F1 ([derivations/yield_law_readings.py](derivations/yield_law_readings.py)) | none | rotation curves would be TENSION (2.28), the binned relation FAIL 10.2σ, KiDS PASS 38.4 on 29; the SPARC passes are F1's |
| The import F2 (Einstein's equations by postulate, answers borrowed from `status-quo`) is removed from this row and lives in `asymmetric-tensor-fork-plus-gr` | dynamics/binary-pulsar-orbital-decay | PASS 99% (borrowed) → **FAIL 7%**, 1.3 × 10⁴σ: the model's scalar wave radiates a sixth of the observed rate (double pulsar; B1913+16 unanswered) |
| | lorentz/gw-polarization | PASS 100% (= status quo) → **FAIL 37%**, 9.0σ: the manuscripts' longitudinal wave |
| | dynamics/double-pulsar-post-keplerian | PASS 100% (borrowed) → PARTIAL 70%: Einstein delay and Shapiro range own (χ²/dof 0.24), periastron advance unanswered |
| | dynamics/preferred-frame-gravity | PASS 100% (borrowed) → PARTIAL 12%: α₁ from eq. 29, the rest unanswered |
| | dynamics/g-dot, lorentz/electron-isotropy | PASS (borrowed) → PASS on the author's assertions; the same answers as the status quo, nothing added; the original row abstains on both |
| | dynamics/llr-nordtvedt, dynamics/gw170817-shapiro-delay | PASS (borrowed) → out of scope: the manuscripts do not say (reviewer's finding: the original row abstains on the same text) |
| | gravity/gyroscope-precession (frame dragging) | PASS (borrowed rate) → PASS (the rate from the 0i component of the author's eq. 29; same physics as the status quo) |
| The inference T(z) = T0 is withdrawn (its premise, a static medium, contradicts the manuscripts); T0(1+z) is not claimed (reviewer's ruling) | cosmology/cmb-temperature | FAIL 46%, 53σ → out of scope |
| The Bell tests are answered with the model's own local numbers | quantum/bell-atoms-munich-2016, bell-photons-innsbruck-1998, bell-photons-nist-2015 | (new evals) → **FAIL** 5.7σ, 63σ, 36σ |
| The GHZ test is answered as a local model | quantum/ghz-four-photons-2003 | (new eval) → **FAIL** 100σ |
| The author's printed vacuum term Λ = 2/R_h² is answered with the row's one horizon K (lead's ruling, made before the cell was written; the eval names the row under selected_for) | cosmology/dark-energy-density | (new eval) → TENSION 3.3σ, 9.3% high (with the R_h the author quotes: 2.6% low) |
| The new electromagnetism, mechanics and radiation evals are answered where a kept statement gives Newton's or Maxwell's answer, and declared out of scope with a reason elsewhere | electromagnetism (6 of 14 answered), mechanics (2 of 4), radiation (1 of 4) | (new evals) → 9 PASS, all twins, nothing added; the rest out of scope |
| Two cells moved from "needs the author" to "implied twin of Bohr's answer" on a second reading of C L1833 and C L4036-L4039 (with the reviewer): the printed energy of the wave taken up in a transition, over h. The frozen original row does not answer them; they add nothing and could not have failed | atomic/rydberg-from-e-m-h-1924, atomic/franck-hertz-1914 | (new evals) → PASS, PASS |
| a0(z) = a0/(1+z) kept (reviewer's ruling); the contradiction between the two printed forms recorded | galaxies lensing evals | unchanged |
| `claims:` block in the manifest; docs/GAPS.md; derivations/FIELD_EQUATION.md | none | |
| Class B, attempted, negative: with a second body the printed tensor cannot satisfy the full field equation at order 1/c⁴ (Result 8: two contradictory conditions on one function in a tidal field, for every one-body flow; with six spatial components the same configuration is solvable). The first post-Newtonian equations can be satisfied and give Einstein's potentials, which is recorded as a reading and changes no cell | none | no change |
| Class B, done: the printed covariant tensor with the medium in radial motion solves the full field equation exactly, and the solution is Schwarzschild's geometry (Result 7); the static matrix does not | the six gravity cells | unchanged (twins of general relativity); K2 is now a consequence of the author's equation for his tensor, not a choice between two printed forms |
| The printed fourth-order equation near a collapsed body has no horizon and no light ring (Result 6); recorded next to the shadow cell, which carries the other printed statement | none | |
| What source the printed cosmological metric needs under the author's eq. 32 (Result 5); the vacuum term Λ = 2/R_h² declared under `unseen` with share 0.67 | none | |

Changes of the evening of 15 December (after 20:00 PST), while new evals were landing. "Before" is the board of
20:00 for cells that existed then.

| change | cells | before → after |
|---|---|---|
| `galaxy.tully_fisher` answers at a named radius by the galaxy law (reviewer's ruling: one observable, one rule); written before the KMOS3D eval was in the tree, its number seen by accident before the commit | galaxies/kmos3d-peak-speed (counted, selected) | (new eval) → TENSION, χ²/dof 2.38 |
| | galaxies/sparc-btfr, lensing-btfr, lensing-circular-velocity (not counted) | PASS marginal → PASS in-sample (F1's, not the model's); FAIL 4.41 → TENSION 3.34; FAIL 4.97 → FAIL 4.31. A change after the data for these three |
| **Import, declared and charged 1 bit**: for a system inside a galaxy's field F1 is completed to the field equation of quasi-linear MOND (reviewer's ruling, after I reported that the literal reading gives the planets a uniform acceleration relative to the Sun) | dynamics/saturn-external-field-quadrupole (counted) | (new eval) → **FAIL** 8.4σ; the author's printed zones would pass |
| | galaxies/wide-binaries-chae2023, -banik2024 (not counted) | (new evals) → TENSION 3.4σ, FAIL 13.8σ |
| The scalar wave again | dynamics/pulsar-white-dwarf-orbital-decay (counted) | (new eval) → **FAIL** 7.5σ |
| The consequence of F6 for surface brightness, (1+z)⁴ (r_opt/r_true)² | cosmology/tolman-surface-brightness (not counted) | (new eval) → PASS 2.5σ, not distinguished from (1+z)⁴ |
| The printed fourth-order equation at laboratory ranges | gravity/short-range-inverse-square (counted) | (new eval) → PASS (Newton's answer in the tested window) |
| Twins by kept or printed statements | cosmology/supernova-time-dilation, supernova-spectral-aging, lorentz/vacuum-dispersion-lhaaso, dynamics/gw-graviton-mass, electromagnetism/quantum-hall-graphene-gaas-2011, particle/neutrality-of-matter-sf6 | (new evals) → PASS |
| Two twins by silence, answered and then withdrawn on the reviewer's ruling ("implied" means it follows from something printed, not that nothing printed contradicts it) | lorentz/fine-structure-drift, quantum/collapse-radiation-gran-sasso | (new evals) → PASS for a quarter of an hour → out of scope; question 18 |
| Declined with the reason | the atom gravimeter, the FIRAS spectrum, primordial helium, proton decay, the ultraviolet surface brightness, the refractivity of gases and noble liquids (4), two atomic evals of sodium and the lithium-like ions, the muonic Lamb shift (2), photon antibunching and two-photon interference | (new evals) → out of scope |
| 29 observables of older evals that the row had never declared are declined in words ([modules/scope.py](modules/scope.py)) | particle, matter, early universe, two nuclear, α, the mass ratio | empty cells → out of scope; no verdict changes |
| Tables and a negative derivation, no cell: the printed plateau law in place of F1 ([yield_law_readings](derivations/yield_law_readings.out)); Result 8 ([two bodies](derivations/two_bodies_post_newtonian.out)) | none | |

What was found while doing it (details above): the author's field equation contains no electromagnetism; his
printed symmetric part cannot radiate under it; his scalar wave radiates a sixth of Einstein's power; the
manuscripts' background is a linear expansion, not a static medium; a0(z) is printed in two contradictory forms;
under the author's field equation his cosmological metric needs a vacuum-like source of the critical density.

Four numbers, on the 105 counted evals of the final full run with probes (22:10 PST on 15 December 2026; they are
the numbers my own runs without probes gave at the freeze):

- **Firm passes that are the fork's own and that the status quo lacks: 0.** (One cell reads so on the board,
  the distance ladder; K was fitted by the author to those data, so it is in-sample and could not have failed.)
- **Firm passes that are imported: 0 counted** in this row (in 0.1: six borrowed counted cells, the polarization
  answer and the frame-dragging rate; they are in the plus-gr row). The two imports from the MOND literature fill
  two marginal counted passes (rotation curves, the lensing relation), one counted FAIL (Saturn) and one uncounted
  firm pass (sparc-btfr, which is McGaugh's function on the galaxies it was fitted to).
- **Evals where the model's own answer fails: 13**: DESI DR2 BAO, Pantheon+ nodes, hydrogen levels, helium
  ionization, the electron anomaly, the binary pulsar, the polarization of gravitational waves, the three Bell
  tests and the GHZ test (the last six are new in 0.2), Cassini's bound on the quadrupole that the Galaxy's
  field induces in the Sun's (new on 15 December; it is the fork's repair F1 that fails there, not the author's
  printed law), and the orbital decay of three pulsars with white-dwarf companions (new on 15 December; the
  scalar wave again, a sixth of the observed rate, 7.5σ). Besides these: two TENSIONs (DES nodes; the KMOS3D speeds, new on 15 December), two partial
  answers (double-pulsar timing, preferred frame), the uncounted BAO, lensing and ion evals, the uncounted
  vacuum term (TENSION), and PR-002 off the board.
- **Firm passes that are identical to Newton's, Maxwell's, Lorentz's, Bohr's or Einstein's answer by a kept,
  asserted or implied statement: 32 of the 33 firm passes** (the static line element: 6; null tests and
  kinematics: 6, with the absence of vacuum dispersion; three that landed at 20:45 on 15 December: no dispersion
  of gravitational waves, the Hall resistance the same in two materials, the neutrality of matter; the new electromagnetism, mechanics, radiation and atomic evals: 9; G constant, the wave speed,
  the solar-system excess, the chronometers, the strong-lensing ratio; the two supernova time-dilation evals,
  where the answer is every expanding model's; and the inverse-square law at short range, where the printed
  fourth-order equation gives Newton's answer at every range a laboratory reaches). They show that the model does not
  contradict those measurements. None is a result of the medium. The 33rd is the in-sample distance ladder.
  (Two more twins, "no drift of α" and "no spontaneous radiation of matter at rest", stood for a quarter of an
  hour on 15 December; they rested on the manuscripts' silence, not on a statement, and were withdrawn on the
  reviewer's ruling. Both cells are out of scope and both questions go to the author, item 18.)
  Two more passes are marginal (rotation curves, the lensing relation) and are MOND's with a computed a0.
- Out of scope: 53. (33 + 2 marginal + 13 + 2 + 2 + 53 = 105.)

One mistake of process in this session, recorded: a comparison script of mine edited `modules/medium.py` in
place for a few minutes, and a board built in that window showed a reading of a0 that the row does not carry.
The reviewer caught it; the script now works in a scratch copy.

### 0.1 (second session)

The fork as first made: F1 to F6, the inference T(z) = T0, the withdrawals after the second review. See the
history of this file.
