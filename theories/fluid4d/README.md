# fluid4d — the vacuum as a four-dimensional second-gradient fluid

A continuum model built inside this repository by invalidation: each postulate is
here because an eval killed the simpler alternative. It was designed without reference
to the Asymmetric Metric-Tensor model and differs from it in every structural choice;
the one thing the two share is noted under P6. It is a synthesis of known results, chosen and
assembled so that one medium carries as much physics as the evals will let it; it
is not a claim of new mathematics.

**Version 0.4, read this first.** The medium (P1–P7) gives gravity, the null tests, the
expansion history and the galaxy law. It does **not** give atoms, nuclei or particles.
Version 0.4 answers the atomic and nuclear packs by adding four postulates, P8 to P11, each
of which is a textbook result adopted whole: Dirac's equation, the zero-point
electromagnetic field (Bethe, Welton), the two-electron Schrödinger equation with exchange
(Hylleraas), and the liquid-drop model. The atomic cells are the status quo's calculation at
lower order, reimplemented; no cell there can differ from QED except by omission. The
nuclear cells are `liquid-drop`'s, borrowed with its fitted numbers. The particle pack is
declined. So the model is unified only in this sense: one medium carries gravity, cosmology and
galaxies with two fitted numbers and one response law chosen with data (and with the
contradiction between the last two that is item 1 of Known failures). It is not unified
across all of physics: the quantum sectors are attached to it, not derived from it. The table
["Every observable"](#every-observable-and-where-its-answer-comes-from) says which is which.

**What this row is, as scored (version 0.4).** It is a union of other rows' answers, and a
reader should start from that. Gravity, the dynamics pack and the Lorentz tests are general
relativity's calculations, borrowed. Cosmology is flat ΛCDM with the same two fitted numbers,
borrowed. The primordial tilt is Starobinsky's inflation. The galaxy law is MOND's
interpolating function (the one McGaugh, Lelli and Schombert fitted to SPARC) with a₀ tied to
Λ. Atoms are Dirac's equation, the Bethe–Welton shift and Hylleraas's two-electron
calculation, taken as postulates and reimplemented at lower order than the status quo's.
Nuclei are the liquid-drop formula, borrowed with its fitted coefficients. Two of the sectors
contradict each other ([Known failures](#known-failures-and-gaps), item 1). What the
postulates add to the union is (a) the tie a₀(Λ), which saves one number at the price of a
worse fit than `mond`'s fitted a₀ (binned acceleration relation: χ²/dof 1.85 here against
0.694 for `mond`, last run; out of sample, on Mistele et al.'s lensing reductions, the
zero point is low by 14–15% in speed where `mond`'s is low by 9–10%: Known failures, item 2),
and (b) the reading of general relativity as the mechanics of a
fluid with no reference configuration. A fixture with no postulates at all,
[`_patchwork`](../_patchwork/), is on the board to show where such a union lands: in the
results directory of the last run it has a unified closeness of 76% with 252 knob bits,
and this model has 77% with 220.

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

**P8 — One electron: Dirac's equation (postulated; textbook; revised in 0.4).** A bound
electron obeys Dirac's equation in the Coulomb field of the nucleus. The motivation for
putting quantum mechanics next to this medium is Madelung's observation (1927) that
Schrödinger's equation is the equation of a Korteweg fluid with capillarity
ħ²/(4*m*²ρ) and circulation quantized in units of *h*/*m*, the same kind of second-gradient
law as P3. That is an analogy between two constitutive laws, not a derivation: the
relativistic equation with spin is Dirac's and is taken as such (Takabayasi's hydrodynamic
variables, 1957, are a rewriting of it). ħ, α and the masses are consumed, not derived.
Version 0.3 had only the non-relativistic, spinless form.

**P9 — The electromagnetic field and its zero-point motion (NEW in 0.4; postulated;
textbook).** There is an electromagnetic field, coupled to the electron with strength α, and
each of its modes carries ħω/2. It is an **additional field, not a mode of the medium**: the
medium's own transverse modes are gravitational (P1–P3) and would shake an electron with
coupling *Gm*²/ħ*c* ≈ 10⁻⁴⁵, not α. The model has no account of charge. With P9 the electron is
shaken, the Coulomb potential it sees is smeared, and s levels rise (Welton 1948); the lower
cutoff of the logarithm is the mean excitation energy of the atom (Bethe 1947), which is
computed; the upper cutoff is *chosen* as *mc*²/ħ, Bethe's choice.

**P10 — Two electrons: the Schrödinger equation in six dimensions with exchange (NEW in
0.4; postulated; textbook).** Two electrons are one wave function of both positions, with
Coulomb repulsion, symmetric under exchange for a singlet and antisymmetric for a triplet.
Non-relativistic. This is not a flow in space, so the fluid picture of P8 does not extend to
it; the postulate is quantum mechanics as it stands.

**P11 — A nucleus is a drop of the medium (NEW in 0.4; postulated; this is the liquid-drop
model).** Incompressible, uniformly charged, with surface tension. Nothing in P1–P10 fixes
the drop's coefficients, and two of its five terms (asymmetry, pairing) are not continuum
mechanics at all. Module and fitted numbers are [`liquid-drop`](../liquid-drop/)'s.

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
| P8 | Levels of one-electron atoms: Dirac's formula (Gordon, Darwin 1928), the invariant-mass recoil rule (Brezin, Itzykson and Zinn-Justin 1970), the finite-size shift of s levels from the given charge radius. Fine structure comes out; the anomalous moment does not. | postulated (textbook, reimplemented) | `atomic/hydrogen-*`, `atomic/hydrogenlike-ionization` |
| P8, P9 | The shift of s levels, (4/3)(α/π)(Zα)⁴μc²/n³ · ln(*mc*²/K), K the computed mean excitation energy: 1047 MHz for 2s of hydrogen, where 2s½ − 2p½ is measured at 1057.8 MHz. Vacuum polarization and the anomalous moment are left out; the upper cutoff is a choice. The closeness to the measurement is better than the argument deserves: the omitted terms happen to cancel against the chosen cutoff to 0.08 of the unit α(Zα)⁴μc²/πn³, where the cutoff freedom alone, which is the stated uncertainty, is 0.92 of it. | postulated (Bethe 1947, Welton 1948, reimplemented) | the same |
| P10 | Two-electron atoms, non-relativistic: 1s², 1s2s ³S and 1s2s ¹S variationally in Hylleraas coordinates with the nuclear motion (mass polarization); 1s.nl by first-order penetration and exchange, plus core polarization for l ≥ 2; higher s levels by a constant quantum defect. No Breit–Pauli and no radiative terms: P10 does not contain them; they are not computed and not covered by the stated uncertainty. | postulated (Hylleraas 1929, Heisenberg 1926; the same algorithms as `status-quo`'s, truncated) | `atomic/helium-ionization`, `atomic/heliumlike-*` |
| P11 | Binding energies, radii, separation energies, mirror differences, surface-phonon energies of a charged drop. | fitted; borrowed whole from `liquid-drop` | `nuclear/*` |
| (none) | Clausius–Clapeyron and the adiabatic speed of sound are identities of equilibrium thermodynamics between measured response functions. They are not specific to any theory of the vacuum. | borrowed from `status-quo`; identical | `matter/*` |

Checks by machine of the steps that can be checked: numerical and computer-algebra
scripts in [derivations/](derivations/) (04 checks the computed cutoff of P9 against an
independent closed-form calculation and against the literature; 05 checks the two-electron
calculations), and Lean theorems with a table of what is and is not formalized in
[derivations/lean/](derivations/lean/). **The Lean files cover P1–P7 and the 0.3 form of P8
(the non-relativistic levels); nothing of P8's Dirac form, P9, P10 or P11 is formalized.**
Lovelock's theorem, on which the first row rests, is cited, not checked.

## Every observable, and where its answer comes from

"Own" means the number is computed by code in this directory from this model's postulates and
differs from the status quo's. "= status quo" means the cell is the status quo's calculation,
borrowed, and cannot favour either theory. "Lender's" means another theory's module and
numbers. The status column is the manifest's.

| observable | evals | status | whose calculation | from |
|---|---|---|---|---|
| `orbit.perihelion_advance`, `light.deflection`, `light.shapiro_delay`, `clock.gravitational_redshift`, `gyro.precession`, `bh.shadow_diameter` | `gravity/*` | derived | = status quo (general relativity), borrowed | P1–P4, Lovelock |
| `gw.speed`, `binary.orbital_decay`, `binary.post_keplerian`, `freefall.self_gravity`, `gravity.constant_drift`, `gravity.preferred_frame` | `dynamics/*` | derived | = status quo, borrowed | P1–P4 |
| `orbit.anomalous_acceleration` | `dynamics/solar-system-extra-acceleration` | postulated | status quo's Λ term plus this model's P6 response | P3, P6 |
| `lorentz.*`, `gw.polarization_content` | `lorentz/*` | derived | = status quo, borrowed | P2, P4 |
| `freefall.eotvos_parameter` | `lorentz/free-fall-universality` | postulated | = status quo, borrowed | P4 |
| `cosmo.distance_modulus`, `cosmo.distance_modulus_absolute`, `cosmo.bao`, `cosmo.bao_absolute`, `cosmo.hubble_rate`, `cosmo.cmb_acoustic_scale`, `cosmo.cmb_temperature` | `cosmology/*` | fitted (Ω_m, H₀) | = status quo (flat ΛCDM), borrowed | P1–P3, P5 |
| `cosmo.primordial_spectrum` | `cosmology/planck2018-primordial` | derived given N | own | P7 |
| `galaxy.rotation_curve`, `galaxy.radial_acceleration`, `galaxy.tully_fisher`, `lensing.galaxy_acceleration` | `galaxies/*` | postulated; the law was fitted to SPARC by its authors | own (a MOND-like law with a₀ from Λ) | P6 |
| `lensing.mass_ratio` | `galaxies/slacs-light-vs-matter` | derived | own (one metric: the ratio is 1) | P1–P4 |
| `atom.level_energy` | `atomic/hydrogen-levels`, `-lamb-shift`, `-fine-structure` | postulated | QED at lower order, reimplemented here (Dirac + Bethe–Welton) | P8, P9 |
| `atom.ionization_energy` | `atomic/hydrogenlike-ionization`, `helium-ionization`, `heliumlike-*` | postulated | QED at lower order, reimplemented here (non-relativistic Hylleraas and first order) | P8, P9, P10 |
| `constants.alpha`, `constants.proton_electron_mass_ratio` | `atomic/fine-structure-constant`, `atomic/proton-electron-mass-ratio` | — | out of scope: both are consumed | — |
| `nucleus.binding_energy`, `nucleus.charge_radius`, `nucleus.mirror_binding_difference`, `nucleus.separation_energies`, `nucleus.shell_gaps`, `nucleus.excitation_energy` | `nuclear/*` except the n–p cross section | fitted | lender's: `liquid-drop`, module and 11 numbers | P11 |
| `nn.np_total_cross_section` | `nuclear/np-total-cross-section` | — | out of scope: no nuclear force in the postulates | — |
| `phase.coexistence_slope`, `fluid.sound_speed` | `matter/*` | postulated (first and second laws) | = status quo, borrowed | thermodynamic identities |
| `lepton.anomalous_magnetic_moment` | `particle/electron-anomaly` | declined | out of scope: P9 shakes the electron's position, not its spin; Welton's own estimate of the moment has the wrong sign | — |
| `qcd.alpha_s_running`, `collider.r_ratio`, `collider.total_cross_section`, `hadron.multiplet_mass`, `decay.leptonic_rate`, `particle.mass` | the rest of `particle/*` | — | out of scope: no weak interaction, no colour, no particle spectrum. The lowest-order Standard-Model answers (`sm-lowest-order`) could be borrowed as general relativity is; they are not, because no postulate here leads to them and a borrowed cell would hide that. | — |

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
  and again here among four candidates; see the journal), so on the SPARC evals the
  cells are in-sample and only the absence of per-galaxy numbers is a success. The tie
  of *a*₀ to Λ removes the one remaining number; its factor 1/2π and the use of Λ
  instead of H₀ are asserted, and both choices are charged as knob bits.
- **P8, P9 and P10 are quantum mechanics and lowest-order QED, postulated.** They are
  not consequences of P1–P7, and the medium explains nothing about them: not charge, not
  spin, not ħ, not α. The Madelung analogy is the reason they sit next to this medium and
  is no more than an analogy. The atomic cells are the status quo's calculation at lower
  order, reimplemented in this directory (the manifest marks them
  `same_physics_as: status-quo`); no cell there can differ from QED except by omission.
  The algorithms in `modules/twoelectron.py` and `modules/fluctuations.py` are the same
  textbook algorithms as `status-quo`'s `atomic_twoelectron.py` and `atomic_bethe.py`,
  written again and truncated. They were not borrowed because borrowing would import the
  relativistic and radiative terms of QED, which P8–P10 do not contain.
- **P9 is not about this medium.** The field that shakes the electron is the
  electromagnetic field, added by hand. The medium's own modes are gravitational and
  their effect on an electron is smaller by forty-odd orders of magnitude.
- **The stated uncertainties cover only what the postulates themselves leave open**: the
  factor-of-two freedom in P9's upper cutoff (s levels), the basis size of the variational
  calculations, and the truncation of the first-order two-electron methods. They do not
  cover effects the postulates lack (the anomalous moment, vacuum polarization,
  Breit–Pauli terms); there the answers are wrong by those effects and read FAIL within
  their own ±. No "within its own ±" verdict is counted as a pass anywhere in this file.
- **P11 is the liquid-drop model with another theory's numbers.** Five fitted
  coefficients, and six stated errors that are rms residuals of the fit, so its "within
  its own ±" verdicts are true by construction. The asymmetry and pairing terms are used
  and are not continuum mechanics. Nothing connects the drop's coefficients to the
  medium's constants.
- **The particle pack is out of scope**, and so are the fine-structure constant, the
  proton-to-electron mass ratio and the neutron–proton cross section. The model has no
  weak interaction, no colour and no particle spectrum. Nothing was borrowed to fill those
  cells.

## Known failures and gaps

Numbers are from the run of 2026-12-15 at version 0.4 (`./pe run -t fluid4d -j 2`, with
probes), read from `results/fluid4d/`.

1. **P5 and P6 contradict each other as implemented, and this is the first thing a
   referee would say.** The cosmology cells use the medium's excitation as cold dark
   matter: five sixths of the matter, and it has to cluster for the acoustic scale
   and the BAO ruler to come out as ΛCDM's. The galaxy cells then compute every
   galaxy as visible matter times ν(g_N/a₀), with no gravity from a separate halo of that
   component. So `fluid4d` passes cosmology as ΛCDM and galaxies as MOND, and no single
   set of equations in this repository does both. Until one does, the two sectors are two
   models sharing a name. Version 0.4 does not resolve this. It can state the failure more
   sharply:
   - *The one reading under which both sectors speak of the same component.* Take the
     extra attraction of P6 to be the gravity of the P5 excitation itself, whose
     equilibrium density around visible matter is ρ_d = −∇·[(ν − 1) **g**_N]/4πG (the
     "phantom" density of the response law). This is what the lensing cell already
     assumes: the excess bends light as mass does.
   - *What that reading predicts and nothing here tests.* In the low-acceleration regime
     the dark mass bound to a galaxy of visible mass M_b grows as M_b · r/r_M with
     r_M = √(GM_b/a₀). It reaches the cosmic ratio Ω_d/Ω_b = 5.2 (from the fitted Ω_m and
     the baryon density the cosmology evals supply) at r = 5.2 r_M: 65 kpc for 10¹¹ solar
     masses of visible matter, 21 kpc for 10¹⁰. The weak-lensing eval, which this model
     answers with the response law, uses radii up to 300 kpc; there the bound dark mass
     is 24 M_b for the heavier galaxy, 4.6 times the cosmic ratio. So either less than
     about a fifth of the cosmic visible matter sits in such galaxies, or the galaxies
     hold more dark matter than the cosmology allots. The estimate is in
     [derivations/06](derivations/06_dark_budget_of_a_galaxy.py); no module computes it
     and no eval scores it.
   - *What is still missing.* (a) No equation derives that slaved equilibrium from the
     P(X) of P5. (b) Before recombination the cosmology needs the same component to
     cluster freely under its own gravity, with no visible matter to be slaved to; that is
     ΛCDM's cold dark matter and not P6. (c) A pressureless component that clusters
     freely forms halos, and a halo added to the P6 response would spoil the
     rotation-curve and lensing fits; superfluid dark matter, which keeps the halo's
     gravity, fails the lensing eval for it.
2. **Out of sample, the shape of the galaxy law holds and its zero point is low; the tie
   a₀(Λ) makes the zero point worse than `mond`'s fitted a₀ in every reduction.** Three
   reductions of the KiDS-1000 lenses by Mistele et al., none counted (the counted
   `galaxies/kids-lensing-rar` is Brouwer et al.'s reduction of the same survey, where this
   model reads a marginal PASS at χ²/dof 1.54). The shape of the law holds to 1 Mpc. The
   zero point is low by 14–15% in speed (`mond`: 9–10%), which is 2.6 to 2.9 times the
   stellar-mass systematic the authors quote. The verdicts, from the last run here unless
   stated:
   - `galaxies/lensing-rar-deprojected`, which profiles a common mode: PASS, χ²/dof 0.62
     (`mond` 0.57).
   - `galaxies/lensing-btfr`, systematic per stack as scored: TENSION, 3.64 (`mond` PASS,
     1.75).
   - `galaxies/lensing-circular-velocity`, as scored: FAIL, 4.68 (`mond` TENSION, 2.40).
   - If the systematic is treated as one common offset instead (the reviewer's script
     [review/lensing_btfr_common_mode.py](../../review/lensing_btfr_common_mode.py), not
     rerun here): PASS and TENSION, 1.64 and 2.13 (`mond` 1.06 and 1.60).

   a₀ computed from Λ is 8.9 × 10⁻¹¹ m/s²; `mond`'s fitted value is 1.1 × 10⁻¹⁰. The SPARC
   cells cannot show the difference cleanly because the response law was fitted to SPARC.
   Nothing was retuned after seeing these numbers.
3. **Most of what the model says is another row's answer.** Of its 37 answers on
   counted evals, 27 are identical to the status quo's to one part in 10⁴ of χ²
   and cannot favour either (0.3: 31 answers, 27 identical). The
   atomic answers differ from the status quo's only because they stop at a lower order. The
   nuclear answers are `liquid-drop`'s. What is left as this model's own: the galaxy cells
   (MOND's function with a₀ from Λ), the solar-system response term, and the primordial
   tilt (Starobinsky's).
4. **The galaxy verdicts are marginal, and the tie a₀(Λ) costs fit quality.** Binned
   acceleration relation: PASS, χ²/dof 1.85 (`mond` with a fitted a₀: PASS, 0.694).
   Rotation curves: PASS, median χ²/n 1.82, TENSION on the held-out galaxies (`mond`: PASS, 1.87).
   Tully–Fisher: PASS, χ²/dof 1.20 (`mond`: 1.13).
   Weak lensing: PASS, 1.54, where the status quo's halo recipe reads FAIL;
   that recipe is flagged `approximate` and the source paper finds that a full ΛCDM mock
   reproduces the measurement. All SPARC cells are in-sample for the response law.
5. **Galaxy clusters are expected to kill P6, and no eval here asks.** A universal
   response ν(g_N/a₀) is known from the literature to fall short of the measured
   accelerations in clusters by about a factor of two. No cluster profile data are on
   this machine, so the board cannot show it; it is the cheapest missing test of this
   model and the first dataset to ask for.
6. **It inherits the Hubble tension** against the Cepheid distance ladder with the ΛCDM
   background (`cosmology/shoes-distance-ladder`: TENSION).
7. **Every atomic cell fails strictly.** The data are ten digits deep and the postulates
   stop at lowest-order QED.

   | eval | closeness | status quo | within its own ± | what is missing |
   |---|---|---|---|---|
   | `atomic/hydrogen-levels` (counted) | 79.9% | 86.5% | PASS, through the cutoff freedom of P9 alone | vacuum polarization, anomalous moment, higher orders |
   | `atomic/hydrogen-lamb-shift` | 53.7% | 87.5% | PASS, the same | the same; 2s½ − 2p½ comes out at 1046 MHz against 1057.8 |
   | `atomic/hydrogen-fine-structure` | 73.7% | 98.2% | FAIL | the anomalous moment: the cell is Dirac's formula, as in `dirac` (73.7%) |
   | `atomic/hydrogenlike-ionization` | 68.6% | 76.2% | PASS, cutoff freedom | as hydrogen, growing with Z |
   | `atomic/helium-ionization` (counted) | 57.0% | 85.8% | FAIL | relativistic and radiative terms (24.58763 eV against 24.58739 measured) |
   | `atomic/heliumlike-ionization` | 56.3% | 96.9% | FAIL | the same, growing as Z⁴ |
   | `atomic/heliumlike-term-values` (counted) | 74.4% | 74.0% | FAIL | second order for the p levels (errors up to 1.4%), relativity for 1s2s |

   The hydrogen numbers are closer to the measurements than the postulates deserve: the
   terms P9 leaves out (vacuum polarization, the anomalous moment) happen to cancel
   against the choice of cutoff to 0.08 of the unit α(Zα)⁴μc²/πn³, where the cutoff
   freedom alone is 0.92 of it. On the term values the closeness equals the status
   quo's because both use the same first-order method for the p levels, which dominate
   the error; it is not an independent success.
8. **The nuclear cells are `liquid-drop`'s and fail strictly with it**: binding energies
   50.6%, charge radii 64.6%, separation energies 44.8%,
   shell gaps 47.0% (a smooth drop has no shells), mirror differences 22.5%,
   light nuclei 20.9%, excitation energies 2.4%. No answer on the
   neutron–proton cross section.
9. **Out of scope, scored zero:** all of `particle/*`, `atomic/fine-structure-constant`,
   `atomic/proton-electron-mass-ratio`, `nuclear/np-total-cross-section`.
10. **The primordial tilt** passes (0.9650 ± 0.0031 against 0.9649 ± 0.0042), for any
   N between 50 and 60. The module first used the leading-order 1 − 2/N (0.9636) and
   was refined to the full slow-roll expression after its first score; both pass.

## Changelog

**0.4 (2026-12-15).** Before and after, counted evals, from `scoreboard/scoreboard.json` of
the final 0.3 run and of the 0.4 run of this directory alone:

| | 0.3 | 0.4 |
|---|---|---|
| unified closeness (mean over packs, out of scope = 0) | 63% | 77% |
| firm passes | 26 | 26 |
| answers on counted evals | 31 | 37 |
| of those, identical to the status quo's | 27 | 27 |
| knob bits | 76 | 220 |

Per pack at 0.4: atomic 74% (0/5 pass, 3 answered); cosmology 96% (6/8 pass, 8 answered); dynamics 100% (7/7 pass, 7 answered); galaxies 93% (1/3 pass, 3 answered); gravity 100% (6/6 pass, 6 answered); lorentz 100% (6/6 pass, 6 answered); nuclear 51% (0/5 pass, 4 answered); particle 0% (0/8 pass, 0 answered).

The rise in closeness is bought, not derived: it comes from three new postulates that are
textbook quantum mechanics (atoms: 14% to 74% of that pack, no pass) and from
`liquid-drop`'s formula with its 11 declared numbers (nuclei: 0 to 51%, no pass). Of the 143
new knob bits, 120 are `liquid-drop`'s parameters, 17 are one grid-size literal in the
two-electron module, and 7 are the charges for the asserted choices in a₀ and in P9's cutoff. There is no new firm pass. The two `matter` evals, answered with the status
quo's thermodynamic identities, are not counted evals and do not enter these numbers. The
fixture `_patchwork`, which stitches published rows together with no postulates, lands at
76% with 252 knob bits on the same results. What changed:

- P8 revised from the non-relativistic Madelung levels to Dirac's equation with
  invariant-mass recoil and the finite-size shift; P9 (zero-point electromagnetic field,
  Bethe–Welton), P10 (two electrons) and P11 (liquid drop) added, all postulated.
- `modules/atomic.py`, `modules/fluctuations.py`, `modules/twoelectron.py` written here;
  `modules/nuclear.py` borrows `liquid-drop`; `modules/matter.py` borrows `status-quo`;
  `modules/particle.py` declines the electron anomaly with its reason.
- After an independent review the same day: the atomic observables are declared
  `postulated` and `same_physics_as: status-quo`, not `derived`; P9 names the
  electromagnetic field as an additional field; the upper cutoff of P9 is declared a choice
  (3 bits); the two asserted choices in a₀ are charged (3 + 1 bits); the response law is
  declared fitted on all three SPARC evals; stated uncertainties no longer cover effects
  the postulates lack; `built_here: true`.
- The Lean files in [derivations/lean/](derivations/lean/) were not touched: they cover
  P1–P7 and the 0.3 form of P8.

**0.3.** P7 (R² term, primordial tilt), P8 in its non-relativistic form; see
[journal/0004](../../journal/0004-a-continuum-model-by-invalidation.md).

## References

For P8–P11 (version 0.4), all textbook results adopted as postulates:

- E. Madelung, Z. Phys. 40, 322 (1927) (Schrödinger's equation as a fluid); T. Takabayasi, Prog. Theor. Phys. Suppl. 4, 1 (1957) (hydrodynamic variables for Dirac's equation).
- P. A. M. Dirac, Proc. R. Soc. A 117, 610 (1928); W. Gordon, Z. Phys. 48, 11 (1928); C. G. Darwin, Proc. R. Soc. A 118, 654 (1928).
- E. Brezin, C. Itzykson and J. Zinn-Justin, Phys. Rev. D 1, 2349 (1970); I. T. Todorov, Phys. Rev. D 3, 2351 (1971) (the invariant-mass recoil rule).
- H. A. Bethe, Phys. Rev. 72, 339 (1947); T. A. Welton, Phys. Rev. 74, 1157 (1948) (the shift of s levels from field fluctuations).
- E. A. Hylleraas, Z. Phys. 54, 347 (1929); E. A. Hylleraas and B. Undheim, Z. Phys. 65, 759 (1930); W. Heisenberg, Z. Phys. 39, 499 (1926) (two electrons).
- C. F. von Weizsäcker, Z. Phys. 96, 431 (1935); H. A. Bethe and R. F. Bacher, Rev. Mod. Phys. 8, 82 (1936) (the liquid drop; see [`liquid-drop`](../liquid-drop/)).

For P1–P7:


- D. Lovelock, J. Math. Phys. 12, 498 (1971); 13, 874 (1972).
- W. Noll, Arch. Rational Mech. Anal. 2, 197 (1958) (material symmetry; fluids).
- M. O. Katanaev and I. V. Volovich, Ann. Phys. 216, 1 (1992) (defects in solids as geometry).
- T. G. Tenev and M. F. Horstemeyer, Int. J. Mod. Phys. D 27, 1850083 (2018) (general relativity as solid mechanics).
- R. J. Scherrer, Phys. Rev. Lett. 93, 011301 (2004) (one kinetic fluid as dark matter and dark energy).
- L. Berezhiani and J. Khoury, Phys. Rev. D 92, 103510 (2015) (superfluid dark matter; phonon force).
- M. Milgrom, Astrophys. J. 698, 1630 (2009) (scale invariance of the low-acceleration limit).
- S. McGaugh, F. Lelli and J. Schombert, Phys. Rev. Lett. 117, 201101 (2016) (the fitting function used in P6).
- A. Jenkins, arXiv:0904.0453 (constraints on emergent gravity); G. E. Volovik, arXiv:gr-qc/0005091; C. Barceló, S. Liberati and M. Visser, arXiv:gr-qc/0505065; A. J. S. Hamilton and J. P. Lisle, arXiv:gr-qc/0411060.
