# fluid4d: what it would take

> **0.6 (2026-12-20):** the cells this page describes as borrowed (general relativity, the Lambda-CDM background, the Bell cells) are TODOs since 0.6 and are no longer answered (docs/NARROWING.md). What it would take to answer them from the medium is now the list of TODO reasons in modules/todo.py.

The owner's question, asked of this row: what would it take for the model to answer more of the board
without giving up its core (one medium whose state is a metric, fluid symmetry, gradient expansion,
matter as excitation: P1 to P4) and without importing another theory's answers?

The state is version 0.5, last run of this row alone on 2026-12-16 UTC (90 counted evals; numbers from
[derivations/ledger.py](../derivations/ledger.py)). The knobs are in [KNOBS.md](KNOBS.md), the failures
in the [README](../README.md).

## The answer in short

It cannot get much further on its core alone. Of 90 counted evals it answers 39 and passes 30 firmly,
and none of the 30 is its own: they are general relativity's, flat ΛCDM's with the same two fitted
numbers, Starobinsky's, Newton's and special relativity's. The three counted cells that are nobody
else's are marginal. The 51 it does not answer need quantum mechanics, a charge, or the Standard
Model, and nothing in the core leads to any of them. The four it fails (the Bell and GHZ tests) it
fails because of the core, not for lack of work: see "What the Bell cells imply". A fifth counted FAIL
was added on 2026-12-15 (20:31 PST), after the run these numbers come from: the quadrupole of the
Sun's field in the Galaxy's field, which Cassini bounds. It fails because of P6, not because of the
core (README, "P6 inside a galaxy's field" and Known failures, item 10).

## The four classes

- **A**: follows from the postulates already. Done. A cell that is a twin of a published theory's answer
  shows that the model does not contradict the measurement there and is not progress.
- **B**: needs a derivation that looks possible inside the model. The target is written as an equation.
- **C**: needs a new postulate in the model's spirit. Stated with what it costs and what else it would predict.
- **D**: cannot be had without importing another theory whole. A class D row is a result.

## Pack by pack

"Counted / answered / firm" are from the last run. Cells not counted are mentioned where they matter.

| pack | counted / answered / firm | class | what it would take |
|---|---|---|---|
| `gravity` | 6 / 6 / 6 | **A**, all twins | Nothing. P1 to P3 with Lovelock's theorem are Einstein's equations; every cell is general relativity's, run from its code. Nothing more can be had here, and nothing here can favour the model. |
| `dynamics` | 7 / 7 / 7 | **A**, all twins | The same, but for P6. P6's spherical excess around an isolated Sun is zero to machine precision at Saturn; the Sun is not isolated, and in the Galaxy's field P6 gives a quadrupole that Cassini bounds (`dynamics/saturn-external-field-quadrupole`, counted, added after the last run of this row): Q₂ = 2.59 × 10⁻²⁶ s⁻² against (3 ± 3) × 10⁻²⁷, **FAIL at 7.6σ**, the row's own calculation and its one cell in this pack that is not a twin. To pass: **C**, and it costs a cell whichever way. Either another function ν, chosen now with this eval in view and then charged and refitted to the rotation curves (the eval's source lists one inside the bound; not tried here); or the statement that the component of P5 does not follow P6 around a star, for which the model has no dynamics and which withdraws P6 for every bound system inside a galaxy. |
| `lorentz` | 6 / 6 / 6 | **A**, all twins | The same, from P2 and P4. P4 assumes the one light cone; a microscopic account of the medium would have to prove it (**B** in name only: no target equation exists, because the model has no microstructure). |
| `mechanics` | 4 / 2 / 2 | **A** twins (Moon test, third law); **D** (Cavendish's density; the speed of sound) | G is a constant of the medium: to give the Earth's density without it the model would have to predict G, and no theory on the board does. Sound in air is the statistical mechanics of molecules. |
| `cosmology` | 8 / 8 / 6 | **A** with two fitted numbers, twins of ΛCDM; tilt twin of Starobinsky | *The expansion cells* cannot become the model's own: P5 is cold dark matter and the two numbers are ΛCDM's. *The Cepheid ladder* (TENSION) is inherited. *Λ itself* (`dark-energy-density`, shown): the model has one formula that gives it, the tie a₀ = c²√(Λ/3)/2π run from galaxies, and it gives Ω_Λ = 1.06 against 0.705. To pass it would need the pure number to be 0.195 instead of 1/2π = 0.159, and a reason for it: **C**, and no candidate. *N* (e-folds): **B** if the model had matter: the target is N = N(ℓ, reheating), which needs the decay rate of the breathing mode into matter fields the model does not have; so in fact **D**. *N_eff* and the black-body radiation density: **D** (Standard Model, quantum statistics). *Acoustic peak heights, growth*: not on the board; as ΛCDM's if P5 is cold dark matter and nothing else. |
| `galaxies` | 4 / 4 / 1 (the one firm is general relativity's) | **A** as postulated (P6), marginal; to make it firm or derived: **C** | Three things are missing and none is a derivation inside the model. (1) *The function ν.* Target equation, if it were class B: a relaxed state of the cold component of P5 around visible matter with ρ_d − mean = ∇·[(ν − 1)**g**_N]/4πG. Two candidates were worked out tonight and both fail: the condensate's own pressure (halos end inside 82 kpc; derivations/09) and the maximum-entropy state of a collisionless component (χ²/dof 17.3 against 4.74; derivations/12). Collisionless dynamics alone is what ΛCDM simulates, and it gives halos of another shape. So a new ingredient is needed: an interaction between the dark component and visible matter, or a field. The published theory that has one is Skordis and Złośnik's (row `aest`): adopting it is importing it whole (**D**). (2) *The pure number.* 1/2π puts a₀ 18% below the galaxies' own value; the lensing zero point is 14 to 15% low in speed. **C**, no candidate. (3) *Distant discs.* The row's own rule contradicts the law at z < 1.2 on `kmos3d-peak-speed` (+0.100 dex against 0.075); the status quo's halo recipe is not contradicted. Nothing in the model can change with redshift; if the deficit is real the law is wrong there. |
| `quantum` | 4 / 4 / 0, four FAILs | **D** | See the next section. Shown and not counted: light from one emitter behind a beam splitter (`quantum/photon-antibunching-quantum-dot`): a classical wave gives a ratio of at least 1, measured 0.02; class **D** (it needs the quantum of light). |
| `electromagnetism` | 10 / 2 / 2 | **A** twins (aberration, Fizeau; the delay of a signal, shown): kinematics of the one cone. The rest: **C** for the classical field cells (two counted) at a price that other evals refuse; **D** for everything with a quantum in it | *Inverse-square law, the ratio of units, Hertz's waves* need a massless vector field with a conserved source. There is a postulate in the model's spirit that gives one: a fifth direction of the medium, small and closed (Kaluza 1921). Lovelock's argument in five dimensions then gives Einstein's equations, Maxwell's equations and one more scalar. Cost: the claim "three dimensions of space" becomes four; one radius; and the scalar couples to matter like a Brans–Dicke field with a parameter of order one, which `gravity/cassini-shapiro-delay` excludes by four orders of magnitude unless something not in the model freezes it. It would also predict that every charged excitation is about as heavy as the Planck mass, which cathode rays refute. (All of this paragraph from memory; nothing was computed.) So: available, and killed by cells the model now passes. *Black body, photoelectric effect, Compton, Stern–Gerlach, magnetism by rotation, contact charging*: **D**; they need ħ and the electron. |
| `atomic` | 10 / 0 / 0 | **D** | Quantum mechanics and QED. Version 0.4 imported them as three postulates and every cell failed strictly at the order it stopped at. The Madelung analogy (Schrödinger's equation as a second-gradient fluid) is an analogy between two constitutive laws; for one particle it is a rewriting of quantum mechanics, and for two it is not a flow in space (next section). |
| `radiation` | 4 / 0 / 0 | **D** | The same, with nuclear decay. |
| `nuclear` | 5 / 0 / 0 | **D** | No nuclear energy or length can be made of G, Λ and ℓ. Version 0.4 borrowed the liquid drop with eleven fitted numbers; every cell failed strictly. |
| `particle` | 22 / 0 / 0 | **D** | The Standard Model. Nothing in the core gives a gauge group, a generation or a mass. |
| `matter` (shown) | 0 counted; 5 shown, 0 answered | **D** | Thermodynamics and the quantum mechanics of molecules and condensates. The thermodynamic identities are true in any theory and were never this model's. |
| `cross/white-dwarf-mass-radius` (a slot, no data) | | **D** | Degenerate electrons. The one question on the board that needs two sectors in one calculation, and the model has one of the two. |

*Added 2026-12-15, 21:10 PST: the board now has 105 counted evals, 46 answered; the table and the
tally below are of the 90. Among the counted evals that came since, the row answers the Sun's
quadrupole (its own FAIL), four imports of general relativity's and the Robertson–Walker metric's
results (the graviton mass, the decay of pulsar–white-dwarf orbits, the time dilation of supernovae
twice) and the short-range law (its own calculation from P7, a twin of the status quo's zero because
the Yukawa term's range is 6 × 10⁻²⁹ m); it declines nine, all **D**: the drift of α, the neutrality
of matter, the quantum Hall resistance, proton decay, the muonic Lamb shift, spontaneous radiation,
primordial helium, the FIRAS spectrum and big G by matter waves. Three of the nine are cross-sector
questions (gravity with matter waves; expansion with nuclear and weak reactions; thermal radiation
with the quantum): the kind the board was built to ask, and the model has one sector of each.
Nothing in this addition could become the model's own: the only new cell it computes itself is
unobservable by 24 orders of magnitude.*

Tally of the 90 counted evals. Answered, 39: **A**, of which 36 are twins or run from borrowed code
(the four Bell and GHZ cells among them: answered with the local bounds, and failed) and 3 are the
model's own and marginal. Not answered, 51: **B** none that survives a look; **C** 2 (the
inverse-square law of electric force and the ratio of the electric units, through a fifth dimension,
at a price that a cell the model now passes refuses); **D** 49. Among the answered cells, making the
galaxy law firm or derived is class **C** with no postulate on offer, and turning the Bell cells green
is class **D** in the sense of the next section.

## What the Bell cells imply, for this model and for any fluid model of space

1. **A local field on spacetime cannot pass them.** The premises of Bell's theorem are: the state is a
   set of values attached to points of spacetime; what happens at a point depends on its past light
   cone; the settings are chosen freely. Any continuum model of space whose excitations propagate at
   or below c satisfies the first two by construction, whatever its constitutive law, gradient order
   or number of fields. The loophole-free tests on the board (NIST photons, Munich atoms) then bound
   what it can give, and the measurements are outside the bound by 5.7σ each. This is not a feature
   of fluid4d's particular postulates. No amount of work on the medium's equation of state changes it.
2. **The continuum theory that does pass is the pilot wave**, and its fluid is not in space. For one
   particle, de Broglie's and Bohm's theory is Madelung's fluid: a density and a velocity field in
   three dimensions with a second-gradient stress. For N particles the same equations hold for a
   density and a velocity in the 3N-dimensional space of configurations. The velocity of one particle
   depends on where all the others are at that instant, however far away. That dependence is what
   violates the Bell bounds, and it needs a preferred notion of "that instant".
3. **Is adopting it a postulate in the model's spirit, or quantum mechanics imported whole?** The
   second. (a) P1 has one medium in four dimensions; the pilot wave's fluid lives in a different space
   for every number of particles, and nothing maps it to the medium. (b) P2 says the medium has no
   rest frame and the manifest claims `ftl: forbidden`; the pilot wave needs a preferred foliation and
   an instantaneous influence, so both would have to be given up or declared hidden. (c) It reproduces
   every prediction of quantum mechanics by construction and makes none of its own on this board: the
   row `pilot-wave` borrows every answer. The cells would turn green and would be quantum theory's.
   That is class D.
4. **The other ways out.** Deny free settings (superdeterminism): then any correlation is possible
   and nothing is predicted; the row `superdeterminism` answers nothing. Or restrict the model to what
   it is, a classical mechanics of the vacuum at long wavelengths, and decline the quantum pack: then
   the first sentence of P4, "matter and radiation are excitations of the medium", has to go, and with
   it the claim that this is a model of more than gravity. Version 0.5 keeps P4 and takes the FAILs,
   so that the board shows what P4 costs.

The plain conclusion for the owner's programme: a fluid of space can be a reading of general
relativity, and this one is; it cannot also be what matter is made of, unless the fluid is allowed to
be non-local, and then it is quantum mechanics under another name.

## The measurements that would most sharply decide what is left of the model

What is left of the model's own is P6 with its tie to Λ, and the one dark component it is asserted of.
One measurement has already decided against P6 as written: Cassini's bound on the Sun's quadrupole
(7.6σ, counted). The list below is what would decide the rest; item 0 needs no new observation.

0. **Wide binary stars in Gaia DR3: a decision between two analyses that exist.** P6 in the total
   field says that two stars more than a few thousand astronomical units apart, near the Sun, attract
   each other 23 to 25% more strongly than Newton's law gives (the boost saturates because the
   Galaxy's field, 2.4 to 2.5 a₀ for this row, dominates). There is no free number in that. Two
   reductions of the same catalogue are on this machine as papers and as uncounted evals. Banik et
   al. find no boost (−0.0035 ± 0.0092 dex): against it the row FAILs at 10.9σ. Chae finds a larger
   one (0.154 ± 0.018 dex in the lower bin): against it the row is in TENSION at 4.7σ, low. If Banik
   et al. are right, P6 with this ν is refuted at the Sun a second time and independently of Cassini;
   if Chae is right, Newton's law is refuted there and this row's boost is too small (`mond`, with a
   larger a₀, is nearer: TENSION at 3.5σ). The row agrees with neither as they stand. What would
   settle it, in the words of the evals' READMEs: the two catalogues themselves, per binary, so that
   one selection and one error cut can be applied to both with a stated model of hidden companions.
   Neither catalogue is on this machine. The same question decides the
   other reading of P6 (the component of P5 does not respond around a star: ratio 1), which Banik et
   al.'s result would favour and Chae's would refute.

1. **Stacked weak lensing of isolated galaxies out to 5 Mpc, with the velocity function (or the
   baryonic mass function) of galaxies in the same volume.** The model is the only row that says the
   lensing acceleration relation must fall below the response law at a radius set by a budget:
   r_h Σ n v_f² ≤ (3/8π) Ω_d H₀² = 140 (km/s)²/Mpc². The present profiles end at 2.6 Mpc, where for an
   isolated lens of 10¹¹ solar masses the budget is nearly spent. A relation that continues
   unbroken well beyond it refutes the conservation statement of P5 applied to P6; a break at the
   predicted radius is something neither MOND nor a halo model predicts. Needs: the galaxy velocity or
   mass function (a table), and lensing profiles beyond 3 Mpc with their covariance.
2. **Mass and gas profiles of galaxy clusters to 1 to 2 Mpc** (hydrostatic or lensing masses with the
   gas and stellar masses of the same clusters). The law gives 2.1 to 4.6 times the visible mass in
   dark component where the cosmic ratio is 5.25. This is expected to fail and would end P6 as a
   universal law with one number. No cluster profile is on this machine.
3. **Rotation curves at redshift 1 to 2.5 that reach the flat part, with measured gas masses and
   sizes.** The model says a₀ is made of Λ and is the same at every epoch. On the KMOS3D peak speeds
   the row's own rule already contradicts the law at z < 1.2, and every row shows a difference of
   0.11 dex between z ≈ 0.9 and z ≈ 2.3 that the table cannot attribute. Gas masses measured per galaxy
   (CO, dust or HI) instead of scaling relations, and curves that reach the flat part, would say
   whether the deficit and the trend are real. If they are, no law with a constant a₀ survives.
