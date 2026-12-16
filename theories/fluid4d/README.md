# fluid4d — the vacuum as a four-dimensional second-gradient fluid

A continuum model built inside this repository by invalidation: each postulate is
here because an eval killed the simpler alternative. It was designed without reference
to the Asymmetric Metric-Tensor model and differs from it in every structural choice;
the one thing the two share is noted under P6. It is a synthesis of known results, chosen and
assembled so that one medium carries as much physics as the evals will let it; it
is not a claim of new mathematics.

## Lineage

| version | idea | what killed it |
|---|---|---|
| [`fluid3d-sink`](../fluid3d-sink/) | a classical fluid in absolute time; masses are sinks; gravity is the inflow; light is a wave carried by the flow | detectable motion through the medium (`lorentz/*`), no perihelion advance, no time dilation |
| [`fluid3d-river`](../fluid3d-river/) | all matter is waves of the medium, so rods and clocks are made of the same stuff and motion is undetectable; the inflow at escape speed gives the acoustic metric | its waves are longitudinal (gravitational-wave polarization), the inflow violates conservation for a medium of uniform density, no rotation |
| **`fluid4d`** (this) | the medium is four-dimensional and has no reference configuration | see "Known failures and gaps" |

## Postulates

**P1 — One medium, no container.** There is one continuous medium. Its state at a
point is the spacing of neighbouring elements in four independent directions: a
symmetric tensor *g* (ten numbers), the medium's internal metric. Lengths and
durations are relations between elements of the medium, not properties of a
background.

**P2 — Fluid symmetry in four dimensions.** The medium has no preferred reference
configuration: its action is unchanged by any smooth relabelling of its elements.
In three dimensions this is Noll's definition of a fluid as opposed to a solid.
Here it holds in four.

**P3 — Second gradient, stable.** At leading order in curvature the action density
depends on *g* and its first and second derivatives (a second-gradient material,
like Korteweg's capillary fluids), and the equations of motion are second order.
(P7 adds the next order, where the equations are fourth order and Lovelock's
uniqueness no longer applies.)

**P4 — Matter is excitation.** Matter and radiation are excitations of the medium.
At wavelengths long compared with its microstructure they are fields on *g*,
coupled to it universally.

**P5 — The elements are conserved.** The number of elements is conserved, so the
medium has a phase θ with a shift symmetry and an excitation pressure *P(X)*,
*X* = −*g*^{μν}∂_μθ∂_νθ, with an equilibrium *P′(X₀)* = 0.

**P6 — Critical response at low stress.** Where the medium is condensed around a
galaxy, its phonons add to the attraction of visible matter by the factor
ν(*y*) = 1/(1 − e^{−√y}), *y* = *g*_N/*a*₀, with *a*₀ = *c*²√(Λ/3)/2π. Both the form of ν and the tie
are postulates, and neither is derived. The form is the empirical fitting function
of McGaugh, Lelli & Schombert 2016, selected here among four candidates with the
data. The tie is the known coincidence *a*₀ ≈ *cH*₀/2π, which the Asymmetric
Metric-Tensor model also uses, written with the medium's equilibrium tension
instead of the Hubble rate (a factor √(1 − Ω_m) = 0.84); the 1/2π has no derivation
in either model.

**P7 — The next gradient order.** P3 is the leading order at low curvature. The only
correction at the next order that P2 allows and that keeps the medium stable is ℓ²R²
(the other invariant, the square of the Weyl tensor, brings a ghost). It adds one
massive scalar mode, the medium's breathing mode, and makes the early universe
inflate (Starobinsky 1980).

**P8 — Matter excitations are second-gradient flows.** A bound excitation of mass
*m* is a stationary state of a fluid with capillarity ħ²/(4*m*²ρ) whose
circulation is quantized in units of *h*/*m* (Madelung 1927). This is Schrödinger's
equation in hydrodynamic variables: ħ and the coupling α are consumed, not derived.


## What follows

| from | consequence | status | evals |
|---|---|---|---|
| P1–P3 | Lovelock's theorem (1971): in four dimensions the only such action is ∫√−g (R − 2Λ)/2κ. The medium has two material constants: a curvature stiffness 1/κ = c⁴/8πG (a force, 4.8 × 10⁴² N) and an equilibrium tension Λ. Its equations of motion are Einstein's. | derived | `gravity/*` |
| P1–P3 | Waves of the medium are transverse, two polarizations, speed *c*. A longitudinal mode exists only at the next gradient order and is massive. | derived | gravitational-wave speed and polarization |
| P2, P4 | The ground state has stress −(Λ/κ) *g*: isotropic in four dimensions. A medium whose stress is proportional to its metric has no rest frame (P2). With P4, rods and clocks are excitations on the same cone, and motion through the medium is undetectable. | derived | `lorentz/*` |
| P4 | One light cone for all species; universal free fall. | postulated | MICROSCOPE, matter-sector anisotropy |
| P5 | Near equilibrium the excitation has energy density ρ_Λ + ρ_m a⁻³ to relative accuracy ε/4, ε the fractional departure from equilibrium (Scherrer 2004): one fluid gives both a cosmological constant and pressureless matter. The expansion history is that of flat ΛCDM in the limit ε → 0. | derived, with the same two fitted numbers as ΛCDM | `cosmology/*` |
| P6 | Rotation curves, the radial acceleration relation and the baryonic Tully–Fisher relation from the visible matter, with no number per galaxy. | postulated | `galaxies/*` |
| P7 | The fluctuations inflation leaves have a tilt and a tensor ratio fixed by the number N of e-folds (to leading order n_s = 1 − 2/N, r = 12/N²; the module uses the full slow-roll expressions, which at N = 55 give 0.9650 and 0.0035). N is not computed: it is postulated at 55 ± 5. This is Starobinsky's inflation; it is equally available to the status quo, whose implementation here fits n_s instead. | derived in slow roll, given N | `cosmology/planck2018-primordial` |
| P8 | The levels of one-electron atoms, −μc²(Zα)²/2n². No spin and no relativity: no fine structure, no Lamb shift; two electrons are a flow in six dimensions and are out of reach. | postulated | `atomic/*` |

Checks by machine of the steps that can be checked: numerical and computer-algebra
scripts in [derivations/](derivations/), and Lean theorems with a table of what is
and is not formalized in [derivations/lean/](derivations/lean/). Lovelock's theorem,
on which the first row rests, is cited, not checked.

## Honest accounting

- **In its gravity sector this model is general relativity.** P1–P3 are a
  continuum-mechanics reading of diffeomorphism invariance and Lovelock's theorem.
  Every gravity eval is passed or failed exactly as GR passes or fails it. The
  reading buys an answer to "why is motion through the medium undetectable" that
  is a symmetry of the material rather than a coincidence, and it evades the
  Weinberg–Witten obstruction to emergent gravity the same way GR does: the
  relabelling symmetry is exact, not emergent.
- **P4 assumes what a microscopic theory would have to prove**: that every
  excitation sees the same light cone. Condensed-matter analogues generically give
  each species its own speed.
- **P5 reproduces ΛCDM's expansion and does not improve on it.** Its extra
  prediction (a small sound speed in the dark component) is not tested by any eval
  here yet.
- **P6 is where the model differs from the status quo, and it is the weakest
  postulate.** The functional form was chosen by the SPARC data (by McGaugh et al.,
  and again here among four candidates; see the journal), so on rotation curves
  only the absence of per-galaxy numbers is a success. The tie of *a*₀ to Λ removes
  the one remaining number; whether the data tolerate it is an eval result, not an
  assumption.
- **P8 is quantum mechanics written as hydrodynamics**, not a derivation of it. It
  is there because the two second-gradient laws (P3 for the vacuum, P8 for matter)
  are the same kind of constitutive statement, and because it puts a number on the
  board: about five digits of the hydrogen levels, where the status quo has ten.
- **The model says nothing yet about charge, spin, the particle spectrum or
  nuclei.** It abstains on those evals. The abstentions are the to-do list.

## Scope

The claim is one medium for everything, so the manifest declares `scope: all` and every eval
the model cannot answer is shown as **no answer**, not as out of scope. The atomic, nuclear
and particle packs are almost all "no answer": the model has the Bohr–Schrödinger hydrogen
levels (a fail at the precision of the data) and nothing else in the quantum sector. It would
be easy to borrow the Standard Model's modules as "the excitation spectrum of the medium" and
turn twenty cells blue-grey at no cost in ideas; that is not done, because a borrowed cell
shows consistency with the lender and nothing about this model. What a unified theory would
have to answer on its own is listed in `docs/DATA_WANTED.md`, section 1.

## Known failures and gaps

From the scoreboard ([../../scoreboard/SCOREBOARD.md](../../scoreboard/SCOREBOARD.md)) and
the independent review ([../../review/](../../review/)).

1. **P5 and P6 contradict each other as implemented, and this is the first thing a
   referee would say.** The cosmology cells use the medium's excitation as cold dark
   matter: five sixths of the matter, and it has to cluster for the acoustic scale
   and the BAO ruler to come out as ΛCDM's. The galaxy cells then compute every
   galaxy as visible matter times ν(g_N/a₀), with no gravity from that component at
   all. A pressureless component that clusters is a halo; added to the P6 response it
   would spoil the rotation-curve and lensing fits, and if it does not cluster it is
   not the matter the cosmology assumed. Superfluid dark matter, which keeps the
   halo's gravity, fails the lensing eval for it. So `fluid4d` passes cosmology as
   ΛCDM and galaxies as MOND, and no single set of equations in this repository does
   both. Until one does, the two sectors are two models sharing a name.
2. **Most of what the model says is the status quo's answer.** Every gravity, dynamics
   and Lorentz cell and all but one cosmology cell is general relativity's or ΛCDM's
   calculation, borrowed. Of its 31 answers on counted evals, 28 are identical to the
   status quo's at the precision of the data and cannot favour either (the primordial
   tilt is among them: the derived 0.9650 and the fitted 0.965 are the same answer
   against ±0.0042). Three differ: the weak-lensing relation and the rotation curves
   (both marginal passes, against a status-quo recipe flagged `approximate`), and the
   hydrogen levels, where both fail strictly and this model is the further off (47%
   closeness against 87%). The scoreboard's first table counts this as 2 better (0
   unqualified), 1 same, 0 worse.
3. **The galaxy verdicts are marginal.** Rotation curves: median χ²/n 1.82 against a
   band edge of 2, and TENSION on the held-out galaxies. The binned acceleration
   relation passes at 1.85 with the distance ladder in the cosmology fit and is in
   tension (2.08 to 2.19) without it, because a₀ moves with H₀ and Ω_m. On the
   Tully–Fisher eval MOND with a fitted a₀ is slightly ahead (1.13 against 1.20).
   The weak-lensing relation passes at 1.54, where the status quo's halo recipe
   fails; that recipe is flagged `approximate` and the source paper finds that a full
   ΛCDM mock reproduces the measurement.
4. **Galaxy clusters are expected to kill P6, and no eval here asks.** A universal
   response ν(g_N/a₀) is known from the literature to fall short of the measured
   accelerations in clusters by about a factor of two. No cluster profile data are on
   this machine, so the board cannot show it; it is the cheapest missing test of this
   model and the first dataset to ask for.
5. **It inherits the Hubble tension** (3.9σ against the Cepheid distance ladder)
   with the ΛCDM background.
6. **Hydrogen to five digits of ten; nothing on fine structure, the Lamb shift,
   helium, nuclei, charges or the particle spectrum.**
7. **The primordial tilt** passes (0.9650 ± 0.0031 against 0.9649 ± 0.0042), for any
   N between 50 and 60. The module first used the leading-order 1 − 2/N (0.9636) and
   was refined to the full slow-roll expression after its first score; both pass.

## References

- D. Lovelock, J. Math. Phys. 12, 498 (1971); 13, 874 (1972).
- W. Noll, Arch. Rational Mech. Anal. 2, 197 (1958) (material symmetry; fluids).
- M. O. Katanaev and I. V. Volovich, Ann. Phys. 216, 1 (1992) (defects in solids as geometry).
- T. G. Tenev and M. F. Horstemeyer, Int. J. Mod. Phys. D 27, 1850083 (2018) (general relativity as solid mechanics).
- R. J. Scherrer, Phys. Rev. Lett. 93, 011301 (2004) (one kinetic fluid as dark matter and dark energy).
- L. Berezhiani and J. Khoury, Phys. Rev. D 92, 103510 (2015) (superfluid dark matter; phonon force).
- M. Milgrom, Astrophys. J. 698, 1630 (2009) (scale invariance of the low-acceleration limit).
- S. McGaugh, F. Lelli and J. Schombert, Phys. Rev. Lett. 117, 201101 (2016) (the fitting function used in P6).
- A. Jenkins, arXiv:0904.0453 (constraints on emergent gravity); G. E. Volovik, arXiv:gr-qc/0005091; C. Barceló, S. Liberati and M. Visser, arXiv:gr-qc/0505065; A. J. S. Hamilton and J. P. Lisle, arXiv:gr-qc/0411060.
