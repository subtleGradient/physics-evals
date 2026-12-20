# fluid4d — the vacuum as a four-dimensional second-gradient fluid

A continuum model built inside this repository by invalidation: each postulate is here because an
eval killed the simpler alternative. It is a synthesis of known results and is not a claim of new
mathematics. It was designed without reference to the Asymmetric Metric-Tensor model; the one thing
the two share is noted under P6.

**Version 0.6, read this first.** Up to 0.5 most of this row's answers were other rows' code: general
relativity and flat ΛCDM run from the status quo, `mond`'s flux integral, `local-hidden-variables`' Bell
cells, `semiclassical-radiation`'s coincidences, and Fizeau's drag typed again. A fixture, `_patchwork`,
stapled the same sectors and landed on the same spot. Version 0.6 removes every borrow and every retyped
copy, and the fixture with them. The row now answers only what this directory computes from P1 to P7.
Where the postulates claim a domain and the row has not written the calculation, the cell is a **TODO**:
it abstains with a reason that begins "todo:" and says what the row would need
([modules/todo.py](modules/todo.py)). Where they do not claim it, the cell is out of scope, as before.
Before and after, cell by cell: [docs/NARROWING.md](docs/NARROWING.md).

**What this row is, as scored at 0.6.**

- **Answered, all from this directory's code (15 evals, 8 of them counted):** the galaxy cells of P5 and
  P6 (rotation curves, the radial acceleration relation, Tully–Fisher, weak lensing, distant discs), the
  Sun's quadrupole in the Galaxy's field (a counted **FAIL at 7.6σ**, the row's own), the extra
  acceleration at Saturn (the medium's tension Λ and P6, both computed here), lensing mass = dynamical
  mass (one metric), the primordial tilt and the short-range law from P7, and delayed choice (P4 read as a
  classical wave; shown, FAIL).
- **TODO (46 evals that 0.5 answered with borrowed or retyped code):** the gravity, dynamics, mechanics
  and Lorentz packs (P1 to P3 give Einstein's equations by Lovelock's theorem, and P2 and P4 give no rest
  frame and one cone, but the medium's own solutions are not written here); the expansion history, the
  BAO, the acoustic scale and the CMB temperature (the medium's expansion is not integrated here, and the
  sound horizon needs a photon–baryon plasma the postulates do not describe); the light-cone cells of the
  electromagnetism pack; the wide binaries (P6's flux integral); the Bell, GHZ and antibunching cells (no
  source or detector of the medium's own; the reasons state the FAIL the postulates imply).
- **Out of scope, unchanged:** atoms, nuclei, particles, charge, bulk matter, Λ itself, Cavendish's density.
- **What 0.6 does not change:** the seven postulates, the six parameters, the 16 charged bits, and every
  answer the row still gives (same numbers to the digit as at 0.5).

What the board now says about the row is short (one run without probes, 2026-12-20). Of 105 counted
evals it answers 8: four firm passes, all twins of a published answer (the primordial tilt,
`starobinsky-inflation`'s; lensing mass = dynamical mass and the short-range zero, every metric theory's;
the extra acceleration at Saturn, zero and in-sample for the choice of ν), two marginal passes of P6
(KiDS lensing, distant discs), one marginal in-sample pass (SPARC rotation curves) and one FAIL, the Sun's
quadrupole, which is P6's own. Its one cross-sector formula (a₀ from Λ) costs it fit quality on every
galaxy eval, and the only counted cell P6 decides outside galaxies fails. The pages below keep the 0.5 analysis where it is still about the row's own
cells; where they describe a borrowed cell, it is history.

*The 0.5 text of this section, kept for the record:*

**Version 0.5, read this first.** Version 0.4 answered atoms and nuclei by importing textbook
quantum mechanics as three postulates and the liquid-drop formula with eleven fitted numbers. Version
0.5 removes all of that. What is left is seven postulates about one medium, two fitted numbers, one
function chosen with data and one asserted pure number. Every knob the row ever had, what it cost and
what became of it is in [docs/KNOBS.md](docs/KNOBS.md). What it would take to answer more of the board,
and what the Bell tests imply for any fluid model of space, is in
[docs/WHAT_IT_WOULD_TAKE.md](docs/WHAT_IT_WOULD_TAKE.md).

**What this row is, as scored.** A smaller model than 0.4. It no longer states two different dark
sectors. It has nothing on the board that is its own and passes firmly:

- Its gravity is general relativity (Lovelock's theorem applied to P1 to P3). Those cells run the
  status quo's code and are the status quo's.
- Its cosmology is flat ΛCDM's expansion with the same two fitted numbers, from the status quo's code,
  and its dark component is cold dark matter.
- Its primordial tilt is Starobinsky's. The same R² term (P7) adds a Yukawa term of strength 1/3 to
  Newton's law with a range of 6 × 10⁻²⁹ m, computed here from the e-folds behind the tilt: zero at
  the 39 to 56 µm where torsion balances test the law, by a factor e^(−8.7 × 10²³). The cell is the
  row's own calculation and its answer is the status quo's (`gravity/short-range-inverse-square`).
- Its galaxy law is MOND's interpolating function (the one McGaugh, Lelli and Schombert fitted to
  SPARC) with a₀ tied to Λ. These are the only cells that are nobody else's, and none of them is a
  firm pass: the three counted ones are marginal (one of them in-sample), on later lensing data the
  zero point is 14 to 15% low, and on distant discs the row's own pre-stated rule contradicts it
  (Known failures, item 3).
- **Its galaxy law fails inside the solar system.** P6 is a density in the total Newtonian field of
  visible matter, so around the Sun, in the Galaxy's field, it has a quadrupole:
  Q₂ = 2.59 × 10⁻²⁶ s⁻² against Cassini's (3 ± 3) × 10⁻²⁷, a counted **FAIL at 7.6σ** with no free
  number (`dynamics/saturn-external-field-quadrupole`; Known failures, item 10). This is MOND's known
  failure with this function, reached from the row's own postulate with its own a₀. Earlier versions
  of this page said P6 was "zero to machine precision at Saturn"; that is true only of an isolated Sun.
- It is a **local classical field theory**. It answers the Bell and GHZ tests with the local bounds and
  **fails** all four counted ones.
- Atoms, nuclei, particles, electromagnetism (but for the kinematics of the light cone) and bulk
  matter are **out of scope**: 59 of the 105 counted evals on the board at 21:05 PST on 2026-12-15
  (51 of 90 at the run the rest of this page describes). Every one is declined with a reason in the
  row's words; none is answered as a twin of the status quo's null result (no "no drift of α", no "no
  spontaneous radiation", no "matter is neutral": the row has no charge and no wave function to say
  it with).

**The control (deleted at 0.6).** The fixture `_patchwork` (deleted at 0.6; `git log -- theories/_patchwork`) stapled the same sectors from published
rows (the status quo, `mond`, `starobinsky-inflation`, `local-hidden-variables`, `fresnel-ether-drag`,
`semiclassical-radiation`) and has no postulates. The two
rows side by side, from one spot run of both (`./pe run -t fluid4d -t _patchwork --no-probes --no-board -q`,
2026-12-15, 21:06 to 21:10 PST, after the fixture was given the same five new staples and the same
declines, and again at 21:25 to 21:30 PST from stages, after the harness change "run what is
charged" (fe0cc24), with every line of the listing unchanged; 105 counted evals): **46 counted evals
answered by each; firm passes 37 for the fixture and 36 for this row; 5 counted FAILs each (the same
five); description length 131,584 bits for the fixture and 144,826 for this row** (by the harness as
merged at 21:25 PST; 133,232 and 146,039 by the harness of twenty minutes earlier). The one firm pass between them is the weak-lensing cell, firm with
`mond`'s fitted a₀ and marginal with this row's a₀ from Λ. The fixture is 13.2 kbit shorter; it was
3.3 kbit shorter at 20:32 PST (41 and 41 answered, 32 and 31 firm, 123,320 and 126,655 bits) and
0.1 kbit before the answers for the Galaxy's field. The gap grew because this row now pays for
things the fixture gets for less or does not do: its own Yukawa module where the fixture borrows the
status quo's three-line zero, and a reason in words for each thing it declines where the fixture has
one sentence for all of them (`modules/out_of_scope.py` is 16 kbit alone). One difference below the
counted board: the fixture answers the uncounted Hong–Ou–Mandel eval as its lender does (FAIL) and
this row declines it.
On this board the seven postulates buy nothing that stapling the same lenders does not buy at less
length. What they add is not on the board: one fitted number
fewer (a₀ from Λ, which costs fit quality on every galaxy eval), a single dark component where the
fixture contradicts itself between cosmology and galaxies, and the conservation budget of P5, which
is untested. Nothing measurable yet.

**The three numbers a reader needs** (the spot run of this row and the fixture above, 2026-12-15,
21:06 to 21:10 PST, without probes; [derivations/ledger.py](derivations/ledger.py) prints them from
`results/fluid4d/`; 159 evals on the board, 105 of them counted, 46 answered, 59 declined):

| | |
|---|---|
| firm passes that are the model's own and that the status quo lacks | **0** |
| firm passes identical to someone else's answer | **36** (32 run from the status quo's code, five of them new imports: the graviton mass, the orbital decay of pulsars with white-dwarf companions, the time dilation of supernovae twice; Fizeau's drag is the status quo's calculation written again and declared so; the primordial tilt is Starobinsky's; lensing mass = dynamical mass is every metric theory's; the short-range law is this row's own calculation from P7 and its answer, zero, is the status quo's) |
| consequences of the model's own postulates that fail | **5** counted (three Bell tests, the GHZ test, and the Sun's quadrupole in the Galaxy's field, 7.6σ); shown and not counted: delayed choice, light from one emitter behind a beam splitter (antibunching), one lensing reduction (FAIL) and another (TENSION), the wide binaries of Gaia in Banik et al.'s reduction (FAIL, 10.9σ) and in Chae's (TENSION, 4.7σ); by the row's own rule, written before the data were scored: the speeds of distant discs at z < 1.2 (Known failures, item 3; the eval cell itself reads a marginal PASS); not scored: the tie a₀(Λ) run from galaxies to cosmology (item 4) |

The five firm passes gained since the run of 101 counted evals (31 firm passes) are four imports and
one twin: none is evidence for the model. **The lead's final full run with probes (2026-12-15, 21:39
to 22:10 PST, from stages) gives the same numbers** (the ledger on `results/` at 22:11 PST: 105
counted, 46 answered, 36 firm passes, 33 / 3 / **0**, 5 counted FAILs; 144,826 bits against the
fixture's 131,584 and its 37 firm passes). The probes flag four of the five new passes
`insensitive`, which is the honest description: the graviton mass, the time dilation (twice) and
the short-range zero do not move when the inputs are jittered. For the short-range cell that is
true of this row as of the status quo: its answer is a step in the range asked, and the step is at
6 × 10⁻²⁹ m. The rest of this page keeps the numbers of the earlier run
of 90 counted evals where it says so.

Version 0.5 is smaller than 0.4 and answers fewer questions, on purpose. Sixteen cells that 0.4
answered with imported postulates or borrowed fits are dark; one shown cell of its own went from a
marginal PASS to TENSION when the last run-time fit was removed; four counted FAILs are new and are
its own, and a fifth was added when the reviewer showed that P6 as written implies it. Description
length 117,871 bits (0.4: 126,460) with 63% of the code imported, before the module for the Galaxy's
field; 126,655 bits and 60% with it (7.9 kbit of its own and 4.4 kbit borrowed from `mond`, each
counted alone): answering the three evals cost 8.8 kbit and bought one counted FAIL.

## Lineage

| version | idea | what killed it |
|---|---|---|
| [`fluid3d-sink`](../fluid3d-sink/) | a classical fluid in absolute time; masses are sinks; gravity is the inflow; light is a wave carried by the flow | detectable motion through the medium (`lorentz/*`), no perihelion advance, no time dilation |
| [`fluid3d-river`](../fluid3d-river/) | all matter is waves of the medium, so rods and clocks are made of the same stuff and motion is undetectable; the inflow at escape speed gives the acoustic metric | its waves are longitudinal (gravitational-wave polarization), the inflow violates conservation for a medium of uniform density, no rotation |
| **`fluid4d`** (this) | the medium is four-dimensional and has no reference configuration | see "Known failures and gaps"; the Bell tests, if the model is taken as a theory of matter |

## Postulates

**P1 — One medium, no container; three directions of space and one of time.** There is one
continuous medium. Its state at a point is the spacing of neighbouring elements in four independent
directions: a symmetric tensor *g* (ten numbers), the medium's internal metric. One of the four
directions is time-like (signature − + + +). Lengths and durations are relations between elements of
the medium, not properties of a background. "Four-dimensional" means spacetime: static fields spread
over spheres in three dimensions. The signature is postulated; nothing here explains it.

**P2 — Fluid symmetry in four dimensions.** The medium has no preferred reference configuration:
its action is unchanged by any smooth relabelling of its elements. In three dimensions this is Noll's
definition of a fluid as opposed to a solid. Here it holds in four.

**P3 — Second gradient, stable.** At leading order in curvature the action density depends on *g*
and its first and second derivatives (a second-gradient material, like Korteweg's capillary fluids),
and the equations of motion are second order.

**P4 — Matter is excitation.** Matter and radiation are excitations of the medium. At wavelengths
long compared with its microstructure they are fields on *g*, coupled to it universally, on one light
cone. The model does not say which fields: it has no charge, no spin and no ħ.

**P5 — The elements are conserved: one cold dark component.** The medium carries a conserved
excitation, and it is the only dark component of the model, in cosmology and in galaxies alike. It
gravitates through Einstein's equations like any matter. It is cold and collisionless: its random
speeds are far below *c*, so its density dilutes as a⁻³. How much of it there is, is not fixed: one
fitted number. What it is made of is not stated. (Up to the first commits of 0.5 the component was a
condensate with a pressure *P(X)*, after Scherrer 2004. That form is withdrawn: a pressureless
condensate has no static equilibrium around a galaxy, and the pressure it does have gives halos that
end inside 82 kpc, which the counted lensing eval excludes;
[derivations/09](derivations/09_what_holds_the_dark_component.py).)

**P6 — Where the dark component sits: critical response at low acceleration.** Where visible matter
is in equilibrium, the component of P5 is displaced toward it, with density

    ρ_d − mean = ∇·[(ν(g_N/a₀) − 1) g_N] / 4πG,   ν(y) = 1/(1 − e^{−√y}),   a₀ = c²√(Λ/3)/2π,

**g**_N the Newtonian field of the visible matter. The extra attraction is the gravity of that
density and nothing else, so it bends light as mass does. **Nothing in P6 is derived.** The function ν
is the empirical fitting function of McGaugh, Lelli and Schombert (2016), selected here among four
candidates with data. The tie of a₀ to Λ is the known coincidence a₀ ≈ cH₀/2π, which the Asymmetric
Metric-Tensor model also uses, written with the medium's constant Λ instead of the Hubble rate (a
factor √(1 − Ω_m) = 0.84); the 1/2π has no derivation in either model. What 0.5 changes is that P6
is a statement about the component of P5 and not a second mechanism
([docs/KNOBS.md](docs/KNOBS.md), "One statement of the dark component").

**P6 inside a galaxy's field: the reading this row takes (written 2026-12-16 UTC, before any run of
the three evals it decides and before the calculation was written).** **g**_N in P6 is the *total*
Newtonian field of the visible matter: for the Sun, or for two stars, inside the Galaxy it is their
own field plus the Galaxy's. P6 is then, term for term, the source term of Milgrom's quasi-linear
MOND (2010) with McGaugh's function, and the field of the Galaxy changes the dark density around a
bound system inside it (MOND's external-field effect). With **g** = −∇Φ the density is
ρ_d − mean = −∇·[(ν − 1)**g**_N]/4πG; the formula above takes **g**_N positive toward the matter.
Three evals test this reading, and the row answers all three by it with its own a₀ and no new number:

- `dynamics/saturn-external-field-quadrupole` (counted). The density of P6 around the Sun is not
  spherical in the Galaxy's field and has a quadrupole along the direction of the Galactic centre.
  **Expected: FAIL.** The reviewer's independent evaluation of Milgrom's integral with this row's a₀
  gives Q₂ = 2.59 × 10⁻²⁶ s⁻² against Cassini's (3 ± 3) × 10⁻²⁷, 7.6σ
  (review/q2_external_field_check.py). The row's own calculation is not written yet; it will be
  compared with that number.
- `galaxies/wide-binaries-chae2023` and `galaxies/wide-binaries-banik2024` (both shown, not
  counted: two disputed reductions of one survey). **Expected: a pass on Chae's reduction and a FAIL
  on Banik's**, since they contradict each other and the law predicts a boost of tens of per cent.

**What the run gave** (2026-12-15 20:31 PST, these three evals alone, with probes; the reading above
was committed at 5eda35f and the module at 3b1cc4d, both before it):

| eval | this row | verdict | `mond` (fitted a₀ = 1.1 × 10⁻¹⁰) | status quo |
|---|---|---|---|---|
| `dynamics/saturn-external-field-quadrupole` (counted) | Q₂ = 2.593 × 10⁻²⁶ s⁻² against (3 ± 3) × 10⁻²⁷ | **FAIL, 7.6σ**, as expected | FAIL, 8.4σ | PASS |
| `galaxies/wide-binaries-banik2024` (shown) | ratio 1.252 (0.098 dex) against −0.0035 ± 0.0092 dex | **FAIL, 10.9σ**, as expected | FAIL, 13.8σ | PASS |
| `galaxies/wide-binaries-chae2023` (shown) | ratios 1.025 and 1.234 (0.011 and 0.091 dex) against 0.048 ± 0.010 and 0.154 ± 0.018 dex | **TENSION, 4.7σ** (χ²/dof 13.0). **The pass expected above did not happen.** | TENSION, 3.5σ (7.56) | FAIL, 9.4σ |

The quadrupole is the row's own integral ([modules/galactic_field.py](modules/galactic_field.py)); it
agrees with the same quantity computed with no integration by parts to 3 parts in 10⁵ and with the
reviewer's independent evaluation to better than 1 part in 10⁴ ([derivations/13](derivations/13_output.txt)). The
wide-binary ratio is `mond`'s flux integral, borrowed and declared, with this row's a₀. The row's a₀
is smaller than `mond`'s, so the Galaxy's field at the Sun is 2.1 to 2.5 a₀ (the three evals pass
three estimates of it) and the boost is smaller: that
helps a little on Cassini and on Banik et al. and hurts on Chae. The law in this reading agrees with
neither reduction of the wide binaries: it predicts 23 to 25% more acceleration than Newton's, Banik et
al. measure none and Chae measures 43% in the lower bin. Nothing was changed after the run.

*The other reading, not taken.* P5 says the component is cold and collisionless. Such a component
would not rearrange itself around the Sun or around a pair of stars 10 kAU apart: then Q₂ = 0 and the
ratio is 1, the status quo's answers. The row does not take it, because it cannot state the dynamics
that would make the component follow P6 around a galaxy and not around a star inside it, and because
it would withdraw every "P6 gives" sentence for a bound system inside a galaxy, the cell
`dynamics/solar-system-extra-acceleration` among them. This is the third place where the component
of P5 and the law of P6 are different things. The first: nothing holds a cold component where P6
puts it (Known failures, item 2). The second: the relaxed state of a collisionless component is a
halo of another shape (derivations/12). The third: a collisionless component has no reason to respond
on the scale of a star, and P6 as written says it does.

**P7 — The next gradient order.** P3 is the leading order at low curvature. The only correction at
the next order that P2 allows and that keeps the medium stable is ℓ²R² (the other invariant, the
square of the Weyl tensor, brings a ghost). It adds one massive scalar mode, the medium's breathing
mode, and makes the early universe inflate (Starobinsky 1980). The length ℓ is not a new number: the
e-folds N that fix the tilt also fix ℓ to within the spread of N (next paragraph).

**P7 in the laboratory: the short-range law (written 2026-12-15 at 21:03 PST, before this row was
first run on `gravity/short-range-inverse-square`; until this commit the row did not answer it).**
P7 is the one postulate of this row that changes Newton's law at short distance, and the row has to
say so. With the action density R + ℓ²R², the scalar mode has mass M = 1/(√6 ℓ) (in units of inverse
length) and couples to matter with gravitational strength, so the potential of a point mass is

    Φ(r) = −(G m / r) [1 + (1/3) e^(−r/λ)],   λ = 1/M = √6 ℓ

(Stelle 1978 for the R² term, cited from memory; the textbook result for every f(R) action, not this
row's. When this paragraph was first committed the 1/3 was from memory; the five-step chain from the
field equations is now written out in `modules/short_range.py` and gives the same number). A Yukawa term of strength **+1/3** is therefore a consequence of P7.
Its range follows from numbers the row already carries, with no new parameter:

- During inflation on the R² plateau the expansion rate is H = (M c/2)(1 − 1/x) (Einstein frame, slow
  roll; x is the field variable of `modules/cosmology.py`; the height of Starobinsky's plateau is
  taken from memory), so M sets the rate.
- The scale k = 0.05/Mpc left the horizon N e-folds before the end of inflation (N = 55 ± 5, the
  postulated number behind the tilt). If the medium reheats at once into the radiation seen today
  (density from T_cmb and N_eff, diluting as a⁻⁴), then k = a H at the exit gives

      M c = 2 k² c² e^(2N) (1 − 1/x_end) / [√x_end (1 − 1/x)² √Ω_r H₀],   x_end = 1 + 2/√3.

- Numbers ([derivations/14](derivations/14_breathing_mode_range.py) prints them from the module, with a
  numerical check of the potential): M c = 5.0 × 10³⁶ s⁻¹, **λ = 6.0 × 10⁻²⁹ m** (ℓ = 2.5 × 10⁻²⁹ m) for N = 55; each e-fold is
  a factor e² = 7.4, so N = 50 to 60 gives λ = 1.3 × 10⁻²⁴ m to 2.7 × 10⁻³³ m. That is nine orders of
  magnitude and it is not an error: the scale enters N logarithmically, so N fixes the scale
  exponentially, and a number postulated to ±5 leaves e^(±10) in λ. The spread of N is the
  reheating history, which the row does not compute; instant reheating, the neglect of any change in
  the number of radiation species, and the order-one factors at the end of slow roll are all inside
  it. The usual way to fix M, from the measured amplitude of the primordial spectrum, needs the
  quantum fluctuations of the scalar and a measured number this row does not carry, and is not used.
  (Corrected 21:12 PST: the first version of this sentence said that route "needs ħ", as if this one
  did not. It does: the radiation density today is the black-body law at T_cmb, with ħ and k_B, the
  same import the cosmology cells already carry. The model has no ħ of its own in either route.)

**Expected answer, stated before the run: 0, a PASS identical to the status quo's.** The eval asks for
the summed strength of the Yukawa terms whose range is at least 38.6 µm (2020) or 56 µm (2006); the
row's one term has a range 24 orders of magnitude shorter (19 to 28 for N = 50 to 60), so the sum is
zero. At the smallest separation of the experiments, 52 µm, the term itself is (1/3) e^(−8.7 × 10²³),
that is 10^(−3.8 × 10²³) of Newton's force (10^(−1.7 × 10¹⁹) at N = 50). The cell is the row's own
calculation (`modules/short_range.py`), it is the only place where P7 reaches a laboratory, and it
cannot be told from general relativity by any experiment on a bench: a pass by distance, not a test.
The verdict does not depend on the 1/3: any strength of order one with a range
of 10⁻²⁴ m or less is zero at 40 µm (at 38.6 µm the term is of order e^(−3 × 10¹⁹) at the longest range
of the band, N = 50).
**Run after that commit (21:03 PST): 0 at both ranges, PASS, χ² = 0, identical to the status quo's answer.**
The module answers 1/3 if asked at a range below its λ; no eval on this board does.

**Removed at 0.5:** P8 (Dirac's equation), P9 (the electromagnetic field and its zero-point
motion), P10 (the two-electron Schrödinger equation with exchange), P11 (the liquid drop). They were
textbook results adopted whole, none followed from P1 to P7, and their cells were another theory's.

## What follows

| from | consequence | status | evals |
|---|---|---|---|
| P1–P3 | Lovelock's theorem (1971): in four dimensions the only such action is ∫√−g (R − 2Λ)/2κ. The medium has two material constants: a curvature stiffness 1/κ = c⁴/8πG and an equilibrium tension Λ. Its equations of motion are Einstein's. The theorem is cited, not checked. | derived | `gravity/*`, `dynamics/*` (among them, since 2026-12-15 21:04 PST, the graviton mass and the orbital decay of pulsars with white-dwarf companions: imports), `mechanics/moon-test`, `mechanics/principia-third-law` |
| P1–P3 | Waves of the medium are transverse, two polarizations, speed *c*. A longitudinal mode exists only at the next gradient order and is massive. | derived | gravitational-wave speed and polarization |
| P2, P4 | The ground state has stress −(Λ/κ) *g*: isotropic in four dimensions, so the medium has no rest frame. With P4, rods and clocks are excitations on the same cone, and motion through the medium is undetectable. Light obeys the kinematics of that cone. | derived | `lorentz/*`, aberration, the delay of a signal, Fizeau's drag |
| P4 | One light cone for all species; universal free fall. | postulated | MICROSCOPE, matter-sector anisotropy |
| P1–P3, P5 | The expansion history is that of flat ΛCDM: Λ is the medium's tension, the dark component is cold. | derived, with the same two fitted numbers as ΛCDM | `cosmology/*` |
| P1–P5 | A uniform medium has a Robertson–Walker metric, and light follows its null rays (P4): intervals stretch by 1 + z and surface brightness falls as (1 + z)⁴, whatever the expansion history. | derived (the status quo's chain, borrowed) | `cosmology/supernova-time-dilation`, `cosmology/supernova-spectral-aging`, `cosmology/tolman-surface-brightness` (shown; its verdict is set by the stars' fading, which is not computed) |
| P5, P6 | Rotation curves, the radial acceleration relation, the baryonic Tully–Fisher relation and galaxy–galaxy lensing from the visible matter, with no number per galaxy and nothing fitted at run time. Gravitational waves and light are delayed alike by a galaxy. | postulated | `galaxies/*`, `dynamics/gw170817-shapiro-delay` |
| P5, P6 | Conservation bounds the law: a halo is gathered from its surroundings, so r_h Σ n v_f² ≤ (3/8π) Ω_d H₀² = 140 (km/s)²/Mpc². | derived from P5 given P6 ([derivations/07](derivations/07_one_dark_component.py)) | none: no velocity function of galaxies on this machine |
| P6 | a₀ is made of Λ and is the same at every redshift, and ν(y) ≥ y^(−1/2): no disc's largest circular speed is below (G M_bar a₀)^(1/4) with today's a₀. | derived from P6 ([derivations/08](derivations/08_high_redshift_bound.py)) | none scored. Checked on the 135 KMOS3D discs at z = 0.6 to 2.5 that are on this machine (a table not read by the script that made the choice of Λ, but known in this repository since the first session, when the sign of its evolution was seen): 5 below the bound, none by more than twice the mass error. The other candidate tie, a₀ = cH(z)/2π, has 21 of 46 below at z > 1.9, 11 by more than twice the mass error. Speed errors are not in the table. A bound that is met confirms little. |
| P6 | With its size, a distant disc's largest circular speed is a prediction: a disc of the visible mass and measured size, its Newtonian curve, times √ν with today's a₀. | derived from P6 ([derivations/11](derivations/11_kmos3d_speeds_from_sizes.py)) | `galaxies/kmos3d-peak-speed`: PASS, marginal (χ²/dof 1.88 against a band edge of 2; 5.5σ as scored), on an eval asked for by this row's owner after derivations/11 and flagged selected; the status quo's halo recipe does better (1.43), `mond` 1.69. **By the rule this row committed before any number (a law is contradicted if the mean of log₁₀(v_obs/v_pred) exceeds 0.075 dex in either redshift bin), with the thickness the survey assumed when it derived the speeds: +0.100 at z < 1.2, −0.011 at z > 1.9: contradicted at z < 1.2.** That is the consistent comparison. With an infinitely thin disc, the rule as first run: +0.070, −0.037: not contradicted, by 0.005 dex. `mond` is contradicted too (+0.089); visible matter alone (+0.186) and a₀ = cH(z)/2π (−0.108 at z > 1.9, thin disc) are; the status quo's recipe (+0.067, −0.047) is the only row tried that is not. The difference between the bins, which a common error of the mass scale cannot make, is about 0.11 dex for every row (this one: −0.112 ± 0.021): unexplained by every law tried, and not evidence for or against the tie. |
| P7 | The tilt and the tensor ratio are fixed by the number N of e-folds (to leading order n_s = 1 − 2/N, r = 12/N²; the module uses the full slow-roll expressions, which at N = 55 give 0.9650 and 0.0035). N is not computed: it is postulated at 55 ± 5. This is Starobinsky's inflation. | derived in slow roll, given N | `cosmology/planck2018-primordial` |
| P7 | The breathing mode adds a Yukawa term of strength 1/3 to Newton's potential. Its range is 1/M, and M follows from N if the medium reheats at once into today's radiation: 6.0 × 10⁻²⁹ m at N = 55, 1.3 × 10⁻²⁴ to 2.7 × 10⁻³³ m for N = 50 to 60. | derived given N; instant reheating is assumed ([derivations/14](derivations/14_breathing_mode_range.py)) | `gravity/short-range-inverse-square`: 0 at the ranges asked, PASS, identical to the status quo's answer; unobservable by 24 orders of magnitude |
| P1–P5, P7 | The model is a local classical field theory: fields with definite values, local equations with an initial-value problem, one cone. With freely chosen settings Bell's theorem applies to it. | derived (Bell's theorem cited) | `quantum/*`: **fails** |

Checks by machine: numerical and computer-algebra scripts in [derivations/](derivations/), and Lean
theorems with a table of what is and is not formalized in [derivations/lean/](derivations/lean/). The
Lean files cover P1 to P7 as they stood at 0.3, including the condensate form of P5 and the
non-relativistic hydrogen levels, neither of which the model still claims; they were not touched at
0.5.

## What the model is on a quantum question

Nothing in P1 to P7 is quantum. The state is a set of fields with definite values; they obey local
partial differential equations fixed by initial data; every excitation travels on one light cone;
there is no wave function of several particles, no future boundary condition and no influence
outside the cone. If the analyser settings of a Bell test are chosen freely, that is a local
realistic model, and Bell's theorem bounds what it can give. The model has no atoms, photons or
detectors with which to say where inside the bounds it lies. Up to 0.5 it answered the most
favourable local values by running the row [`local-hidden-variables`](../local-hidden-variables/)'s
module; since 0.6 those cells are TODOs whose reason states the FAIL (no answer of a local model can
reach the measured values). The table is the 0.5 run; only the delayed-choice row is still answered.

| eval | the model's answer | verdict |
|---|---|---|
| `quantum/bell-atoms-munich-2016` | S at the local bound 2 | FAIL, 5.7σ |
| `quantum/bell-photons-nist-2015` | Clauser–Horne ratio at the bound 1 | FAIL, 5.7σ |
| `quantum/bell-photons-innsbruck-1998` | the nearest curves that obey every CHSH inequality | FAIL, χ²/dof 47 |
| `quantum/ghz-four-photons-2003` | the local lower end for the fourth correlation | FAIL, χ²/dof 9950 |
| `quantum/delayed-choice-single-photon-2006` (shown) | a classical wave: detectors fire independently, α = 1 | FAIL, χ²/dof 26 |
| `quantum/photon-antibunching-quantum-dot` (shown) | a classical wave behind one beam splitter: zero-delay coincidences at least as many as at other delays, ratio 1 | FAIL, χ²/dof 96 (measured 0.02) |

This is the model's largest failure (since 0.6 declared in the TODO reasons rather than scored) and it is the reason the atoms of 0.4 could not be derived: a
medium with definite local fields cannot be all there is to matter. The manifest's `claims:` block
says `ftl: forbidden` and `entanglement: denied`; the second is by construction, not by conviction,
and the evals above refute it. The two ways out are the ones the quantum pack's notes list: add a
non-local element and declare it, or be a theory of the vacuum's long-wavelength mechanics only and
decline the quantum pack. The pack stays claimed (TODO, not out of scope) because the first sentence of
P4 claims matter for the medium.

## Every observable, and where its answer comes from

At 0.6 every answer is computed in this directory; nothing is borrowed and nothing is another row's
calculation typed again. "Twin" means the number equals a published row's answer. The status column is
the manifest's.

| observable | evals | status | answer | from |
|---|---|---|---|---|
| `galaxy.rotation_curve`, `galaxy.radial_acceleration`, `galaxy.tully_fisher`, `lensing.galaxy_acceleration` | `galaxies/*` (SPARC, KiDS, the lensing reductions, `kmos3d-peak-speed`) | postulated; the law was fitted to SPARC by its authors | own: McGaugh's function with a₀ from Λ | P5, P6 |
| `lensing.mass_ratio` | `galaxies/slacs-light-vs-matter` | derived | own code; the ratio is 1, every metric theory's twin | P1–P4 |
| `orbit.external_field_quadrupole` | `dynamics/saturn-external-field-quadrupole` (counted) | postulated | own integral of P6's density; **FAIL** 7.6σ | P6 |
| `orbit.anomalous_acceleration` | `dynamics/solar-system-extra-acceleration` | postulated | own: the tension's push Λc²r/3 plus P6's spherical excess about an isolated Sun (zero at Saturn). Until 0.5 the tension term was read from the status quo's module | P3, P6 |
| `cosmo.primordial_spectrum` | `cosmology/planck2018-primordial` | derived given N | own slow roll on the R² potential; twin of `starobinsky-inflation` | P7 |
| `gravity.yukawa_strength` | `gravity/short-range-inverse-square` | derived given N | own: strength 1/3, range 6.0 × 10⁻²⁹ m; 0 at the ranges asked, twin of general relativity's zero | P7 |
| `photon.delayed_choice_interferometer` | `quantum/delayed-choice-single-photon-2006` (shown) | derived | own: a classical wave (α = 1); twin of `semiclassical-radiation`; **FAIL** | P4 |
| the field of one body, the Newtonian limit, waves and binaries, Ġ and the preferred frame (`orbit.*`, `light.deflection`, `light.shapiro_delay`, `clock.*`, `gyro.*`, `bh.*`, `gw.*`, `binary.orbital_decay*`, `binary.post_keplerian`, `freefall.*`, `gravity.constant_drift`, `gravity.preferred_frame`) | `gravity/*`, `dynamics/*`, `mechanics/moon-test`, `mechanics/principia-third-law` | — | **TODO**: the medium's equations of motion (Einstein's, by Lovelock) solved in this directory | P1–P4 |
| `lorentz.*`, `gw.polarization_content`, `freefall.eotvos_parameter` | `lorentz/*` | — | **TODO**: the null tests from P2 and P4, written here for each apparatus | P2, P4 |
| `light.annual_aberration`, `em.propagation_delay`, `light.moving_medium_fringe_shift` | `electromagnetism/stellar-aberration-1729`, `hertz-wave-speed-air`, `fizeau-drag-1886` | — | **TODO**: kinematics of light on the one cone, written here | P2, P4 |
| `cosmo.distance_modulus*`, `cosmo.bao*`, `cosmo.hubble_rate`, `cosmo.cmb_acoustic_scale`, `cosmo.cmb_temperature`, `cosmo.time_dilation`, `cosmo.surface_brightness_dimming` | `cosmology/*` | — | **TODO**: the expansion of the medium integrated here; a sound horizon needs a photon–baryon plasma the postulates do not describe | P1–P5 |
| `binary.internal_acceleration_ratio` | `galaxies/wide-binaries-*` (shown) | — | **TODO**: P6's flux integral about the pair, written here | P6 |
| `bell.*`, `ghz.fourth_correlation`, `photon.pulsed_coincidence_ratio` | `quantum/*` | — | **TODO**, stating the FAIL: local fields cannot exceed the local bounds; a classical wave gives a coincidence ratio of at least 1 | P1–P5 |
| everything in `atomic/*`, `nuclear/*`, `particle/*`, `radiation/*`, `matter/*`, the rest of `electromagnetism/*`, `cosmology/dark-energy-density`, `cosmology/cmb-spectrum-firas`, `cross/*`, `mechanics/cavendish-earth-density-1798`, `mechanics/sound-speed-air`, `lorentz/fine-structure-drift` | | — | out of scope, each with its reason (`modules/out_of_scope.py`; unchanged from 0.5) | — |

Why static fields spread in three dimensions (the question `electromagnetism/inverse-square-*` puts
to a "4D" medium): P1 makes one of the four directions time-like, so a static field fills three. The
model's own static field, gravity, is then inverse-square at second-gradient order (tested by
`gravity/*` and the two mechanics cells, TODOs since 0.6); P7 adds a Yukawa term of strength 1/3 and range √6 ℓ = 6.0 × 10⁻²⁹ m,
computed from the e-folds behind the tilt and answered on `gravity/short-range-inverse-square` (see
"P7 in the laboratory" under the postulates; up to 2026-12-15 21:03 PST this paragraph gave only an
estimate from memory and ℓ was not computed). For electric charges the
model has no answer because it has no charge.

## Honest accounting

- **In its gravity sector this model is general relativity.** P1 to P3 are a continuum-mechanics
  reading of diffeomorphism invariance and Lovelock's theorem. Up to 0.5 every gravity eval was passed
  or failed exactly as general relativity passes or fails it, with general relativity's code. Since 0.6
  those cells are TODOs: the row has not solved its own equations in its own terms, and running another
  row's solutions is not a result of the medium.
- **P4 assumes what a microscopic theory would have to prove**: that every excitation sees the same
  light cone. Condensed-matter analogues generically give each species its own speed.
- **P5 is the statement that cold dark matter exists**, with the medium's name on it. Its expansion
  would be ΛCDM's and would not improve on it; since 0.6 the row does not compute it (TODO) and keeps
  Ω_m and H₀ only for Λ, and through Λ for a₀ and for P7's range. The two numbers are fitted to the
  same data, and the cells say in-sample. The radiation term of the expansion uses the black-body law
  at the measured temperature (the constants ħ and k_B, through the status quo's module) and the
  Standard Model's count of neutrino species (N_eff = 3.046): two imports inside the cosmology cells
  that need the sound horizon, from physics the model does not contain.
- **P6 is where the model differs from the status quo, and it is the weakest postulate.** The
  function was chosen with the SPARC data (by McGaugh et al., and again here among four candidates),
  so the SPARC cells are in-sample and only the absence of per-galaxy numbers is a success. The 1/2π
  is asserted. That a₀ is made of Λ and not of H₀ has an argument (a constitutive law can contain the
  medium's constants and not the state of one solution), written after the data were seen; all three
  choices are charged (12 + 3 + 1 bits).
- **A published theory has what this model lacks.** Skordis and Złośnik's relativistic MOND (row
  [`aest`](../aest/)) has field equations that give a dust-like component in cosmology and MOND's
  law, with lensing, in galaxies. Its galaxy cells here are `mond`'s with a fitted a₀ and do as well
  as or better than this model's on every galaxy eval. What this model states that it does not is the
  tie of a₀ to Λ, which costs fit quality (Known failures, items 3 and 4), and the conservation
  budget, which is untested.
- **P7 is Starobinsky's inflation**, reached as the next order of the medium's action. Its cell is
  identical to the row `starobinsky-inflation` and is not this model's own. Its one consequence in a
  laboratory, the Yukawa term, is computed here and is unobservable: its range is 24 orders of
  magnitude below the ranges the torsion balances test, so the cell is a twin of the status quo's
  zero. The range rests on one assumption beyond the postulates (instant reheating
  into today's radiation), inside the spread of N.
- **The model consumes** c, G, the parsec, the day and year, T_cmb, ħ and k_B (the black-body law
  above, which now also enters the range of P7's Yukawa term through the radiation density), the
  Sun's GM (the unit of the pulsar masses, in a borrowed module) and four particle masses (the
  compositions of the free-fall test bodies, in the borrowed module). It derives none of them.
- **Nothing is fitted at run time** and nothing was retuned after any score of this session.

## Known failures and gaps

Numbers are from the last run of 2026-12-16 (UTC) at version 0.5, this row alone, without probes
(a run with probes an hour earlier gave the same verdicts), read from `results/fluid4d/`; numbers for other rows are from their last results on this machine.

**At 0.6** items 1 (Bell), 6 (most answers another row's), 7 (the Hubble tension, an expansion cell), the
wide binaries of item 10 and item 11 (one emitter) are about cells that are TODOs now: the failures and
the borrowing they describe are no longer scored, and the TODO reasons of the Bell, GHZ and antibunching
cells state the FAIL. Items 2 to 5, 9 and the quadrupole of item 10 are about cells the row still
answers, with the same numbers.

1. **The model fails every Bell test on the board** (section above). Four counted FAILs. The fifth
   counted FAIL is item 10.
2. **One dark component; what holds it where P6 puts it is not derived, and the first wording
   contradicted itself.** At 0.4 cosmology used cold dark matter and galaxies used a response law
   with none. At 0.5 both use the component of P5, displaced as P6 says
   ([derivations/07](derivations/07_one_dark_component.py)). That is one statement and **not a
   resolution**:
   - *The contradiction in the first wording* (the reviewer's point). P5 made the component a
     pressureless condensate, and a pressureless fluid has no static equilibrium in a gravitational
     field: it falls or it orbits. Both ways of holding it were worked out
     ([derivations/09](derivations/09_what_holds_the_dark_component.py)). (a) By the pressure the
     condensate has at second order, p ∝ ρ²: every halo is then a polytrope that ends inside
     82 kpc if the component is to be dust since equality, and on `galaxies/kids-lensing-rar`
     (36 to 285 kpc) such halos give χ²/dof 5.7 with four masses fitted, against 1.54 for the law: the
     condensate is not the component of P6. (b) By random motions: the Jeans equation gives the
     dispersion P6's profile needs, σ → v_f/√2 (74 km/s around 10¹⁰ solar masses of visible matter,
     132 km/s around 10¹¹), a pressure-to-density ratio of 10⁻⁷ that the expansion cannot tell from
     dust. The model does not derive that dispersion. P5 now says cold and collisionless, and the
     model no longer claims a condensate. The contradiction as worded is gone; what is left is that
     **the model's dark component is ΛCDM's cold dark matter plus the assertion that it sits where
     P6 says**.
   - *Not derived.* Why a collisionless component settles into the profile of P6 and not into halos
     of its own shape; there is no time-dependent equation. Its maximum-entropy state, an isothermal
     halo of the same asymptotic speed with one universal central surface density, was tried by a rule
     written first and does not describe the rotation curves (χ²/dof 17.3 on the dev split against
     4.74 for P6's function; [derivations/12](derivations/12_isothermal_alternative.py)). The heights of the acoustic peaks and
     the growth of structure cannot be computed. "Fluid" (P2) describes the medium, not this
     component.
   - *In a cluster the law gives too little.* Around a visible 10¹⁴ solar masses (a round number) it
     puts 2.1 times the visible mass in dark component inside 1 Mpc and 4.6 times inside 2 Mpc; the
     cosmic ratio is 5.25. No cluster profiles are on this machine, so no eval shows it; it is the
     cheapest missing test of this model and is expected to fail.
   - *Conservation sets a budget* (r_h Σ n v_f² ≤ 140 (km/s)²/Mpc²) that the lensing relation of
     isolated galaxies, which is seen to hold to about 2 Mpc, has nearly spent. Untested.
3. **Out of sample, the shape of the galaxy law holds and its zero point is low; the tie a₀(Λ)
   makes the zero point worse than `mond`'s fitted a₀ in every reduction.** The model's a₀ is
   8.94 × 10⁻¹¹ m/s²; `mond`'s fitted value is 1.1 × 10⁻¹⁰. Three reductions of the KiDS-1000 lenses
   by Mistele et al., none counted:
   - `galaxies/lensing-rar-deprojected`, which profiles a common mode: PASS, χ²/dof 0.62 (`mond` 0.57).
   - `galaxies/lensing-btfr`: TENSION, 3.64 (`mond` marginal PASS, 1.75).
   - `galaxies/lensing-circular-velocity`: FAIL, 4.68 (`mond` TENSION, 2.40).
   The zero point is low by 14 to 15% in speed (`mond`: 9 to 10%; numbers of the second review,
   [review/REPORT-2.md](../../review/REPORT-2.md), not recomputed here). Nothing was retuned.

   **On distant discs the row's own rule contradicts it.** The rule was written before the numbers
   ([derivations/11](derivations/11_kmos3d_speeds_from_sizes.py), commit c88a79d): the law is
   contradicted if the mean of log₁₀(v_obs/v_pred) exceeds 0.075 dex in either redshift bin of the
   KMOS3D discs. With an infinitely thin disc, the rule as committed: +0.070 and −0.037, not
   contradicted, by 0.005 dex. With the thickness the survey assumed when it derived the speeds (the
   eval `galaxies/kmos3d-peak-speed`, built afterwards by another helper): +0.100 ± 0.013 at z < 1.2
   and −0.011 ± 0.016 at z > 1.9: **contradicted at z < 1.2**; the discs there rotate 26% faster than
   the law gives from their visible mass and size. The second is the consistent comparison. `mond` is
   contradicted too (+0.089); the status quo's halo recipe (+0.067, −0.047) is not. The eval cell
   reads PASS, marginal (χ²/dof 1.88 against a band edge of 2; 5.5σ as scored; flagged selected,
   because this row's owner asked for the eval after seeing derivations/11), and the status quo's
   recipe does better on it (1.43). With the mass error carried to the speed at this law's own
   response instead of the Newtonian one, which gives it more room than it needs, the cell would read
   TENSION (2.56; the eval's sensitivity.out). In every row, the status quo's included, the residual differs
   between the two bins by about 0.11 dex (this row: −0.112 ± 0.021), which a common error of the mass
   scale cannot make and no law tried explains; it is not evidence for or against the tie.
4. **The model's one cross-sector consequence fails.** The tie a₀ = c²√(Λ/3)/2π joins a number of
   cosmology to a number of galaxies, and it is the only place where the model's sectors meet in one
   formula. From cosmology to galaxies it gives an a₀ that is 18% below what the SPARC rotation
   curves prefer with the same function (1.095 × 10⁻¹⁰ m/s² on the dev split,
   [derivations/03_output.txt](derivations/03_output.txt)). From galaxies to cosmology it gives
   Ω_Λ = 1.06, where the fitted cosmology has 0.705: more vacuum energy than a flat universe holds
   in all ([derivations/07](derivations/07_one_dark_component.py), part e). A relation that loose in
   a₀ cannot predict Λ. No eval scores this; `cosmology/dark-energy-density` is out of scope for
   the row because it fits Ω_m.
5. **Its own cells are marginal.** The counted ones: `galaxies/kmos3d-peak-speed` PASS but marginal
   (item 3); `galaxies/kids-lensing-rar` PASS but marginal,
   χ²/dof 1.54 (`mond` PASS 1.47; the status quo's halo recipe FAIL 4.57, flagged approximate);
   `galaxies/sparc-rotation-curves` PASS but marginal and in-sample, median χ²/n 1.82, TENSION on
   the held-out galaxies (`mond`: the same verdicts, 1.87). Shown: binned acceleration relation PASS
   but marginal, 1.85 (`mond` 0.69); Tully–Fisher PASS 1.20 (`mond` 1.13); the outer curve from the
   inner, with nothing fitted per galaxy since 0.5, TENSION 12.7 (it was a marginal PASS, 6.34, with
   one stellar scale fitted per galaxy; `mond`, which fits one, TENSION 6.26).
6. **Most of what the model says is another row's answer.** Of its 39 answers on counted evals, 36
   are identical to the status quo's or a published row's, or run from borrowed code. The other three
   are item 5. (Since then a fortieth answer of its own code was added, and it fails: item 10.)
7. **It inherits the Hubble tension** against the Cepheid distance ladder with the ΛCDM background
   (`cosmology/shoes-distance-ladder`: TENSION, χ²/dof 5.94).
8. **Out of scope, scored zero:** 59 of the 105 counted evals at 21:05 PST on 2026-12-15 (51 of 90 at
   the earlier run): all of `atomic/*`, `nuclear/*`,
   `particle/*`, most of `electromagnetism/*` and `radiation/*`, bulk matter, the white dwarf, Λ
   itself, Cavendish's density. At 0.4 sixteen of these cells were answered with imported postulates or
   borrowed fits: fourteen failed strictly (seven of them counted) and two, not counted, were the
   status quo's thermodynamic identities.
9. **The primordial tilt** passes (0.9650 ± 0.0031 against 0.9649 ± 0.0042), for any N between 50
   and 60, as Starobinsky's row does.
10. **P6 fails inside the solar system, and agrees with neither analysis of the wide binaries.**
   (Added 2026-12-15; the reviewer's finding.) As the row writes it, P6 is a density in the total
   Newtonian field of visible matter, which is the source term of quasi-linear MOND. Around the Sun in
   the Galaxy's field that density has a quadrupole, Q₂ = 2.59 × 10⁻²⁶ s⁻², and nine years of Cassini
   ranging give (3 ± 3) × 10⁻²⁷: a counted FAIL at 7.6σ (`dynamics/saturn-external-field-quadrupole`;
   the bound is quoted second-hand and only a quadrupole of this shape is bounded, see the eval). No
   number of the row can move it: a₀ is fixed by Λ, and the function was chosen on rotation curves.
   The source of the eval (Hees et al. 2016, its Table 2 as typed in
   data/cassini-quadrupole/hees2016.yaml) lists this function far above the bound and another (its row nu-bar_2) inside it; whether that
   function fits the rotation curves as well was not tried here, and choosing it now would be a
   choice made with this eval. On wide binaries (shown, two
   disputed reductions of one survey) the same law gives 23 to 25% more acceleration than Newton's:
   FAIL at 10.9σ against Banik et al., TENSION at 4.7σ against Chae, whose measured boost is larger.
   The pass on Chae's reduction that this page predicted before the run did not happen. The sentence
   "P6 in the solar system is zero to machine precision at Saturn", which this page and
   WHAT_IT_WOULD_TAKE carried, was true only of an isolated Sun and is withdrawn. The one way out
   that was considered, that the collisionless component of P5 does not follow P6 around a star, is
   not taken ("P6 inside a galaxy's field"): the row has no dynamics that would make it so.

11. **Light from one emitter.** Behind one beam splitter the row says the zero-delay coincidences are at least
    as many as at other delays (ratio at least 1, P4 read as a classical wave); measured 0.02
    (`quantum/photon-antibunching-quantum-dot`, an uncounted eval). A shown FAIL; the counted tallies above do not change.

## Changelog

**0.6, narrowed to what the medium computes itself (2026-12-20).** Tom's rule for turn 5: no row may be
several theories used together, and a theory's scope widens only where its core concept earns it
([docs/DECOMPOSITION.md](../../docs/DECOMPOSITION.md)). Removed: every `borrows:` (the status quo's gravity,
dynamics, Lorentz, mechanics, cosmology, time-dilation, Tolman and history modules; `mond`'s external-field
integral; `local-hidden-variables`' local-realism module; `semiclassical-radiation`'s coincidences) and the one
retyped copy (Fizeau's drag, `same_physics_as: status-quo`). The 41 observables they answered are TODOs with
what the row would need (`modules/todo.py`); no new physics code was written to replace them. The tension term
of the Saturn cell is now computed from the medium's own Λ (the same number). The fixture `_patchwork` is
deleted. No postulate, parameter or charge changed. On one run without probes, before and after: 61 → 15
evals answered (counted: 43 → 8), firm passes 44 → 6 (counted: 34 → 4), FAILs 9 → 3 (counted: 5 → 1, the
quadrupole), description length 144,858 → 69,474 bits, imported share of code 56% → 0%. Cell by cell:
[docs/NARROWING.md](docs/NARROWING.md).

**0.5, the board grew: every eval answered or declined in words (2026-12-15, 21:00 to 21:30 PST; no
version change, no parameter).** About twenty evals had landed since the row's last maintainer left,
and the row read "not implemented" on 19 observables. Now: (1) **P7 in the laboratory.** The R² term's
Yukawa correction to Newton's law (strength 1/3, range 6.0 × 10⁻²⁹ m from the e-folds behind the
tilt) was stated with its expected answer in commit effc633, before any code or run; the cell
(`modules/short_range.py`, this row's own calculation) then answered 0 and passed, as the status quo
does. ℓ is no longer "a free constant that no cell uses". One assumption was added and is declared:
instant reheating into today's radiation. (2) **Four imports**, declared borrowed from the status quo:
the graviton mass, the orbital decay of pulsars with white-dwarf companions, cosmological time
dilation (two evals), Tolman's surface brightness (shown). (3) **Fourteen observables declined** with
reasons in the row's words (the table above); none answered as a twin of a null result. Counted
evals answered 41 of 101 → 46 of 105; firm passes 31 → 36 (33 from borrowed code or a declared copy,
3 from this directory's code, **0** not identical to a published row's answer); counted FAILs 5,
unchanged. Description length 132,567 → 146,039 bits: +9,048 of its own (the Yukawa module, and
the reasons for declining, which are charged) and +4,424 borrowed; by the harness merged at 21:25
PST (fe0cc24, rows run from a stage of what is charged) the same files measure 144,826 bits, and a
spot run from the stage gave the same listing line for line. A stale result of an eval no
longer on the board is now left out by `derivations/ledger.py`. After the final run (22:12 PST,
the reviewer's item, the lead's leave): `galaxies/sparc-btfr` (shown, not counted) is listed under
`fitted_on` of the response law and its cell now carries the in-sample flag, as the same law's cell
in `asymmetric-tensor-fork` does; the answer and the verdict are unchanged (PASS, χ²/dof 1.20).

**0.5, P6 inside the Galaxy's field (2026-12-15, 20:29 to 20:35 PST; no version change, no knob).**
Two reviewer findings. The row now states that **g**_N in P6 is the total Newtonian field of visible
matter (commit 5eda35f, before any code), answers the Sun's quadrupole by its own integral and the
wide binaries by `mond`'s borrowed one (3b1cc4d, before any run), and takes the results: a fifth
counted FAIL (7.6σ), and on the two uncounted wide-binary evals FAIL and TENSION where FAIL and pass
were expected. "Zero to machine precision at Saturn" is withdrawn wherever it stood. No parameter was
added or changed. Description length 117,871 → 126,655 bits.

**0.5 (2026-12-16 UTC).** Knobs cut, one commit each; the log with every intermediate number is at
the end of [docs/KNOBS.md](docs/KNOBS.md). "0.4" is the 0.4 row run on this session's board.

| | 0.4 | 0.5 |
|---|---|---|
| postulates | 11 | 7 |
| declared parameters (fitted) | 18 (14) | 6 (3: Ω_m, H₀ and the choice of ν) |
| numbers fitted at run time | one per galaxy on one eval | none |
| charge bits / parameter bits | 19 / 177.4 | 16 / 55 |
| description length | 126,460 bits | 117,871 bits (95,714 after the cuts and before the new packs were answered) |
| imported share of code | 47% | 63% |
| counted evals answered | 37 of 84 | 39 of 90 (the board grew during the session) |
| firm passes | 26 | 30 |
| of those, not identical to the status quo's or a published row's answer | 0 | 0 |
| strict FAILs on counted evals | 7 (atoms, nuclei: imports) | 4 (the Bell and GHZ tests: the model's own consequence) |

What was cut: P11 with `liquid-drop`'s module and 11 fitted numbers; P8, P9, P10 with three modules
written for them; the two thermodynamic identities borrowed for `matter/*`; the stellar mass scale
fitted per galaxy. The seven counted cells that went dark were all strict FAILs (hydrogen levels
80% closeness, helium 57%, helium-like term values 74%, binding energies 51%, charge radii 65%,
light nuclei 21%, excitation energies 2%). What was added: the four firm passes are Kepler's third law,
the Moon test, aberration and Fizeau's drag, new evals of this session that the model's postulates
answer with the status quo's or Newton's calculation; none is the model's own. What was decided: one
dark component for both sectors, cold and collisionless (the condensate form of P5 was withdrawn
after the reviewer showed that it contradicted P6; the lensing eval excludes it); a local
classical field theory on the quantum pack. What was not
achieved: no knob of P6 was derived, the contradiction of 0.4 became a gap (no dynamics), the first
look at the tie on distant discs contradicts it by the row's own rule, and the row still has no firm
pass of its own.

**0.4 (2026-12-15).** Atoms by three textbook postulates (Dirac, Bethe–Welton, Hylleraas), nuclei by
the borrowed liquid drop; unified closeness 63% → 77%, no new firm pass, knob bits 76 → 220. After an
independent review the same day the atomic cells were declared `postulated` and
`same_physics_as: status-quo`. All of it was removed at 0.5; the code is in the history
(`git log -- theories/fluid4d/modules/atomic.py`).

**0.3.** P7 (R² term, primordial tilt), the non-relativistic hydrogen levels; see
[journal/0004](../../journal/0004-a-continuum-model-by-invalidation.md).

## References

- D. Lovelock, J. Math. Phys. 12, 498 (1971); 13, 874 (1972).
- W. Noll, Arch. Rational Mech. Anal. 2, 197 (1958) (material symmetry; fluids).
- M. O. Katanaev and I. V. Volovich, Ann. Phys. 216, 1 (1992) (defects in solids as geometry).
- T. G. Tenev and M. F. Horstemeyer, Int. J. Mod. Phys. D 27, 1850083 (2018) (general relativity as solid mechanics).
- R. J. Scherrer, Phys. Rev. Lett. 93, 011301 (2004) (one kinetic fluid as dark matter and dark energy).
- L. Berezhiani and J. Khoury, Phys. Rev. D 92, 103510 (2015) (superfluid dark matter; phonon force).
- M. Milgrom, Astrophys. J. 698, 1630 (2009) (scale invariance of the low-acceleration limit); Mon. Not. R. Astron. Soc. 403, 886 (2010) (the law as Poisson's equation with a density computed from the Newtonian field).
- S. McGaugh, F. Lelli and J. Schombert, Phys. Rev. Lett. 117, 201101 (2016) (the fitting function used in P6).
- A. A. Starobinsky, Phys. Lett. B 91, 99 (1980).
- J. S. Bell, Physics 1, 195 (1964); J. F. Clauser, M. A. Horne, A. Shimony and R. A. Holt, Phys. Rev. Lett. 23, 880 (1969); J. F. Clauser and M. A. Horne, Phys. Rev. D 10, 526 (1974).
- A. Jenkins, arXiv:0904.0453 (constraints on emergent gravity); G. E. Volovik, arXiv:gr-qc/0005091; C. Barceló, S. Liberati and M. Visser, arXiv:gr-qc/0505065; A. J. S. Hamilton and J. P. Lisle, arXiv:gr-qc/0411060.

All citations are from memory.
