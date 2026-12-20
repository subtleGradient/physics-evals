# fluid4d: every knob, what it costs, and what became of it

> **0.6 (2026-12-20):** every borrowed cell this page counts is a TODO since 0.6 (docs/NARROWING.md); the knobs, their costs and their history are unchanged.

A knob is anything in this row that could have been otherwise: a number, a fitted parameter, a
postulate, a choice of functional form, a declared charge, a stated sigma, a borrowed module.
This file lists all of them at version 0.4 and says what version 0.5 does with each.

Fates: **REMOVED** (and what replaced it), **DERIVED** (the chain from earlier postulates is written
out), **KEPT** (why it cannot go), **DROPPED WITH ITS CELLS** (the cells become out of scope and score
zero; an honest gap is preferred to a borrowed fit).

This file lives in `docs/` because a file in the row's root can be read by the running theory and is
charged as an opaque file (36 kbit for this one, measured when it was first put there).

Costs are read, not remembered: `python3 theories/fluid4d/derivations/ledger.py` prints the
description length by component (the harness's `complexity.description`), each file compressed
alone, the parameter bits, and the tally of the last run of this row in `results/fluid4d/`. A
parameter costs its digits (3.3 bits per significant digit, at least one digit); a file costs 8 bits
per byte of its canonical source compressed alone (compressed together, as the board charges them,
the total is smaller than the sum). "Firm pass" is a strict PASS that survives errors 10% smaller or
larger, on a counted eval.

## Where it started (0.4, last run of 2026-12-15) and where it stands

| | 0.4 | 0.5 (run of 2026-12-16 UTC, this row alone, with probes) |
|---|---|---|
| postulates | 11 (P1 to P11) | 7 (P1 to P7) |
| declared parameters | 18, of which 14 fitted | 6, of which 3 fitted (Ω_m, H₀, and the word that names ν) |
| numbers fitted at run time | one per galaxy on one eval | none |
| parameter bits / charge bits / literal bits | 177.4 / 19 / 23.3 | 55 / 16 / 6.6 |
| description length | 126,460 bits: own 38,456, borrowed 34,520, SDK 53,288 | 117,871 bits: own 23,864, borrowed 40,648, SDK 53,288 (95,714 after the cuts, before the new packs were answered) |
| imported share of code | 47% | 63% |
| counted evals answered | 37 of 52 on the board of session 2; 37 of 84 on this session's | 39 of 90 (the board grew during the session) |
| firm passes | 26: 24 run from borrowed code, 2 from this directory's code (the primordial tilt, which is Starobinsky's, and lensing mass = dynamical mass, which is general relativity's) | 30: 28 and the same 2; the four new ones are Kepler's third law, the Moon test, aberration and Fizeau's drag. `galaxies/kmos3d-peak-speed`, the one new cell that is the model's own, is a marginal PASS and is flagged selected |
| firm passes not identical to the status quo's or a published row's answer | 0 | 0 |
| strict FAILs on counted evals | 7, all on atoms and nuclei, all imports | 4, the Bell and GHZ tests: the model's own consequence, run from `local-hidden-variables`' code |

## Numbers and fitted parameters

| knob | what it is | cost | cells that depend on it | fate |
|---|---|---|---|---|
| `Omega_m` = 0.295 | today's share of everything that dilutes as a⁻³ | 10.0 bits, fitted | all of `cosmology/*` but the tilt; through Λ, a₀ and so all of `galaxies/*` and the solar-system cell | **KEPT.** Nothing in P1 to P7 fixes how much of the conserved component there is. It is the same number as ΛCDM's, fitted to the same data, and the cells say in-sample. The tie a₀(Λ) could in principle replace it by a galactic a₀; run that way it gives Ω_Λ = 1.06, so it cannot (derivations/07, part e). |
| `H0_km_s_mpc` = 68.85 | the expansion rate today | 13.3 bits, fitted | the same | **KEPT.** With Omega_m it fixes the one material constant Λ = 3(1 − Ω_m)H₀²/c²; the second number says when "today" is, which no theory of the medium could fix. |
| `N_eff` = 3.046 | radiation in neutrinos, in units of one species | 13.3 bits, postulated | the sound horizon: `cosmology/planck2018-acoustic-scale`, `cosmology/desi-dr2-bao-absolute` | **KEPT AS AN IMPORT, and said.** It is the Standard Model's number. The model has no neutrinos; without this number those two cells cannot be computed. |
| constants `hbar`, `k_B` (with `T_cmb`) | the black-body energy density of the microwave background, in the radiation term of the expansion (the status quo's module) | not charged by the harness (universal constants are free) | the sound horizon: `cosmology/planck2018-acoustic-scale`, `cosmology/desi-dr2-bao-absolute`; negligible in the others | **KEPT AS AN IMPORT, and said.** The black-body law is quantum statistics, which the model does not contain; the temperature is measured. |
| `efolds` = 55 | e-folds of inflation after the pivot scale left the horizon | 6.6 bits, postulated | `cosmology/planck2018-primordial` | **KEPT.** Needs the reheating history, which needs the matter content and the scalaron mass (the amplitude of the spectrum, not scored here). P1 to P7 have neither. |
| `efolds_spread` = 5 | half-width of the range of N, returned as the answer's own uncertainty | 3.3 bits, postulated | the same | **KEPT.** It covers what the postulates leave uncomputed (reheating) and nothing else. The cell passes for every N in 50 to 60. |
| `response_law` = bose | which ν(y) | 8 bits as a word, plus the 12-bit charge below | `galaxies/*` but the mass ratio; the solar-system cell | see "Choices of form" |
| `upsilon_scatter_dex` = 0.1 | prior width on one stellar mass scale per galaxy, fitted at run time when part of a curve is offered | 3.3 bits, measured (Lelli et al. 2016, Sec. 5.3), and one fitted number per galaxy at run time | `galaxies/sparc-outer-from-inner` (shown, not counted) | **REMOVED; nothing replaces it.** The model now fits nothing at run time: the offered inner half of a curve is not used and the stellar masses are taken as given. The eval is built for theories that do use it and judges one that does not more strictly, by its own eval.yaml; the cell goes from a marginal PASS (χ²/dof 6.34) to TENSION (12.73). `mond` keeps the fit. |
| `r0_fm`, `a_volume_mev`, `a_surface_mev`, `a_asymmetry_mev`, `a_pairing_mev` | the liquid drop's five coefficients | 79.7 bits, fitted by `liquid-drop` | `nuclear/*` | **DROPPED WITH ITS CELLS** (P11 below). |
| six `sigma_*` of the drop | rms residuals of that fit, returned as uncertainties | 39.9 bits, fitted | `nuclear/*` | **DROPPED WITH ITS CELLS.** |
| literal `0.05` (/Mpc) in modules/cosmology.py | the scale at which N is counted | 0 bits (one digit) | the tilt | **KEPT.** A convention, Planck's pivot. |
| literals in modules/twoelectron.py, fluctuations.py | grid sizes, basis sizes | 23.3 bits | `atomic/*` | **DROPPED WITH ITS CELLS** (P8 to P10 below). |

`response_law` counts as the third "fitted" parameter in the tallies of this file: it is a word, not a number.

## Choices of form, and declared charges

| knob | what it is | cost | cells | fate |
|---|---|---|---|---|
| ν(y) = 1/(1 − e^(−√y)) | the response law of P6, selected among four candidates on the dev split; it is McGaugh, Lelli and Schombert's fitting function | 12-bit charge (2 for the choice, 10 for a shape fitted by its authors) | `galaxies/*`, solar-system cell | **KEPT, and it stays a choice.** P1 to P5 constrain it at both ends and not in between: see "Can P6 give one function?" below. |
| 1/2π in a₀ = c²√(Λ/3)/2π | a pure number | 3-bit charge | the same | **KEPT, not derived.** The model predicts a₀ = 8.94 × 10⁻¹¹ m/s² from the two fitted numbers. The SPARC dev split prefers 1.095 × 10⁻¹⁰ with the same function (derivations/03_output.txt), and the later lensing reductions put the zero point 14 to 15% higher in speed (second review), which for a point mass is a factor (1.14 to 1.15)⁴ ≈ 1.7 in a₀. Nothing is retuned. |
| Λ and not H₀ in a₀ | which rate the acceleration scale is tied to | 1-bit charge | the same | **KEPT, charged.** There is an argument (below), written after the data were seen; it does not remove the bit. |
| upper cutoff of P9 = mc²/ħ | Bethe's choice | 3-bit charge | hydrogen s levels | **DROPPED WITH ITS CELLS.** |
| signature of the medium's metric | one of the four directions of P1 is time-like | not charged at 0.4 and not stated | everything | **KEPT, and now stated in P1.** It is a postulate. It is why static fields spread over spheres in three dimensions. |
| the form P(X) = P₀ + P₂(X − X₀)² of P5, and its constant ε₁ | the equation of state of the dark component as a condensate | not charged at 0.4: no cell used it | none | **REMOVED**, killed by `galaxies/kids-lensing-rar` (derivations/09). Nothing replaces it: the model does not say what the component is made of. |
| the length ℓ of P7 | coefficient of the R² term | no number in the row | none (the amplitude of the primordial spectrum is not scored) | **KEPT as a free constant that no cell uses**, and said. If the amplitude were scored it would be a fitted number. **Changed 2026-12-15, 21:03 PST:** ℓ is no longer free and is still not a number in the row. `gravity/short-range-inverse-square` asks for the range of P7's Yukawa term, √6 ℓ, and the row computes it from N (the e-folds behind the tilt), H₀, T_cmb and N_eff: 6.0 × 10⁻²⁹ m, with e^(±10) from the spread of N. No parameter was added. One assumption was: the medium reheats at once into today's radiation. It is a choice and not a number, the harness does not charge it, and its effect is inside the spread of N; the amplitude of the primordial spectrum is still not used. |

## Postulates

| knob | what it is | fate |
|---|---|---|
| P1 one medium, state = metric | | **KEPT**; the signature is now part of it. |
| P2 fluid symmetry (relabelling) | | **KEPT.** |
| P3 second gradient | with P1, P2: Lovelock's theorem, Einstein's equations, two constants (G, Λ) | **KEPT.** |
| P4 matter is excitation on one cone | assumed, as the equivalence principle is in general relativity | **KEPT.** |
| P5 the elements are conserved | up to 0.4: one condensate with pressure P(X) near equilibrium, Λ plus a component that dilutes as a⁻³ | **KEPT as the one dark component, and its form changed.** The condensate form P(X) is **REMOVED**: it contradicted P6 (a pressureless fluid has no static equilibrium) and its own pressure gives halos that end inside 82 kpc, which the counted lensing eval excludes (below). P5 now says: one conserved, cold, collisionless component. That is cold dark matter. |
| P6 critical response | ν and a₀ | **KEPT, restated as where the P5 component sits in equilibrium**; no longer a second dark sector. |
| P7 next gradient order, R² | Starobinsky's inflation | **KEPT.** The cell is a twin of the published row `starobinsky-inflation` and is not this model's own. |
| P8 Dirac's equation | textbook | **DROPPED WITH ITS CELLS.** |
| P9 the electromagnetic field and its zero-point motion | textbook; "an additional field, not a mode of the medium" | **DROPPED WITH ITS CELLS.** |
| P10 two-electron Schrödinger equation with exchange | textbook | **DROPPED WITH ITS CELLS.** |
| P11 a nucleus is a drop | the liquid-drop formula with `liquid-drop`'s numbers | **DROPPED WITH ITS CELLS.** |

Can one postulate replace P8 to P10? Yes: "quantum electrodynamics holds". That is the status quo's
atomic sector whole, and the medium would add nothing to it: not ħ, not charge, not spin, not α. Three
imports or one, the cells were QED at a lower order (all FAIL strictly, 0 firm passes of 5 counted). They
are outside the model and are dropped.

Can a drop of this medium give P11's coefficients from fewer numbers? No. The medium's constants are
G, Λ and ℓ; no nuclear energy or length can be made of them without ħ and a mass, which the model does not
have. Dropped.

## Borrowed modules

| module | bits alone | cells | fate |
|---|---|---|---|
| `status-quo/modules/gravity.py` (+ SDK pe_gravity, pe_geodesics: 34,272) | 2,880 | `gravity/*` (6 firm passes) | **KEPT, declared.** P1 to P3 give Einstein's equations; the calculation from there is general relativity's and is not retyped. These cells are the status quo's and cannot favour this model. |
| `status-quo/modules/dynamics.py` | 13,200 | `dynamics/*` (7 firm passes) | **KEPT, declared**, the same. |
| `status-quo/modules/lorentz.py` | 5,448 | `lorentz/*` (6 firm passes) | **KEPT, declared**, the same. |
| `status-quo/modules/cosmology.py` (+ SDK pe_cosmology: 21,136) | 5,272 | `cosmology/*` but the tilt (5 firm passes) | **KEPT, declared.** Flat ΛCDM's distances with the same two fitted numbers. |
| `status-quo/modules/matter.py` | 5,032 | `matter/*` (not counted) | **DROPPED WITH ITS CELLS.** Thermodynamic identities between measured response functions; nothing of the medium is in them. |
| `liquid-drop/modules/nuclear.py` | 9,400 | `nuclear/*` (0 firm passes) | **DROPPED WITH ITS CELLS.** |
| SDK `pe_lensing.py` | 2,896 | `galaxies/kids-lensing-rar` | **KEPT.** The suite's thin-lens projection. |
| `local-hidden-variables/modules/local_realism.py` | 15,112 | three Bell evals and GHZ (4 counted FAILs) | **ADDED at 0.5, declared.** The model is local; the most favourable local answers are that row's. |
| `status-quo/modules/history_em.py` | 3,480 | aberration (1 firm pass), the delay of a signal (shown) | **ADDED at 0.5, declared.** Kinematics of the one light cone; special relativity's. |
| `status-quo/modules/history_mechanics.py` | 4,136 | Kepler's third law, the Moon test (2 firm passes) | **ADDED at 0.5, declared.** The Newtonian limit of Einstein's equations; Newton's calculation. |

## Stated sigmas

| sigma | covers | fate |
|---|---|---|
| tilt and tensor ratio: half the change from N − 5 to N + 5 | the uncomputed reheating history | **KEPT.** |
| hydrogen s levels: the factor-2 freedom of P9's cutoff | a choice inside an imported postulate | **DROPPED WITH ITS CELLS.** |
| two-electron levels: basis size, truncation | numerics of an imported postulate | **DROPPED WITH ITS CELLS.** |
| nuclear: six rms residuals | true by construction | **DROPPED WITH ITS CELLS.** |
| galaxy cells | none stated | unchanged |

## The arguments referred to above

### One statement of the dark component (P5 and P6)

At 0.4 the cosmology cells used the medium's excitation as cold dark matter and the galaxy cells
used a response law with no dark matter: two models sharing a name. At 0.5 both sectors use the
statement below. **It is not a derivation.** P6 remains a postulate, and its function ν was chosen
with galaxy data; the statement only says that P6 is about where the P5 component sits, not a second
mechanism.

> The only dark component is the medium's conserved excitation (P5). Its mean density is
> (Ω_m − Ω_b) ρ_crit and dilutes as a⁻³. Where visible matter is in equilibrium the component is
> displaced toward it, with density ρ_d − mean = ∇·[(ν(g_N/a₀) − 1) **g**_N]/4πG (P6). The extra
> attraction is the gravity of that density, through Einstein's equations, and nothing else.

Numbers, from one script, [derivations/07_one_dark_component.py](../derivations/07_one_dark_component.py)
(output in 07_output.txt; inputs read from the manifest and from dev data, none typed):

- **The profile it implies.** Around six SPARC galaxies of the dev split (the three largest and the
  three smallest by last measured radius) the component's mass inside the last measured radius is
  0.9 to 5.3 times the visible mass, and its density there is 2.6 × 10³ to 5.4 × 10⁵ times the cosmic mean.
  Around a visible mass of 10¹⁴ solar masses taken as a point (a cluster's; a round number, not a
  measurement) it is 2.1 times the visible mass inside 1 Mpc and 4.6 times inside 2 Mpc, where the
  cosmic ratio is 5.25: **the law is short in clusters** if they hold about the cosmic share. No cluster
  data are on this machine; this is expected to be a failure.
- **No second counting.** The density is defined as the divergence of (ν − 1)**g**_N, so for a sphere
  Poisson's equation with visible matter plus that density returns ν g_N by construction; the script
  checks its own arithmetic on this (4 × 10⁻¹⁰), which is a consistency check of the code and not a
  result. What it means: the rotation and lensing cells use ν g_N, so they contain the component's
  gravity once, and there is no separate halo to add. In a disc ν g_N is an
  approximation to the solution of that Poisson equation; the difference is not computed here.
- **Conservation, and a budget that can fail.** The excess is a divergence, so it leaves the cosmic
  mean untouched: what a halo gains its surroundings lose, and the density cannot fall below zero. A
  galaxy of 10¹¹ solar masses that follows the law out to 300 kpc, 1 Mpc, 2 Mpc has emptied a sphere
  of radius 2.6, 3.9, 5.0 Mpc. Summed over galaxies of flat speed v_f and number density n, the law can
  hold out to a mean radius r_h only if **r_h Σ n v_f² ≤ (3/8π) Ω_d H₀² = 140 (km/s)²/Mpc²**. Neither
  MOND (no budget) nor a halo model (its own profile) says this. The lensing evals reach 285 kpc
  (counted) and about 2 Mpc (shown) and see no break; for their isolated lenses (no comparable
  neighbour within 3 to 4 Mpc) the budget is close to spent at the edge of the data. Scoring it needs
  the velocity function of galaxies, which is not on this machine.
- **What holds the component there.** As first written, P5 made it a pressureless condensate, which
  has no static equilibrium: P5 and P6 contradicted each other (the reviewer's point).
  [derivations/09](../derivations/09_what_holds_the_dark_component.py) works out both ways of holding
  it. By the condensate's own second-order pressure (p ∝ ρ²) every halo ends inside 82 kpc if the
  component is dust since equality (1 + z_eq = 3342 from the fitted cosmology), and such halos give
  χ²/dof 5.67 on `galaxies/kids-lensing-rar` with four masses fitted, against 1.54 for the law. By
  random motions the Jeans equation needs σ → v_f/√2 (74 and 132 km/s around 10¹⁰ and 10¹¹ solar
  masses), w = σ²/c² of 10⁻⁷, which the expansion cannot tell from dust. So P5 was changed to "cold and
  collisionless", the condensate was withdrawn, and the dispersion is not derived.
- **What this does not resolve.** The model has no time-dependent equation for the component. The
  scored cosmology cells need only its mean density and that it is cold; they do not need it to
  cluster. But a cold collisionless component clusters under its own gravity before visible matter
  has condensed, and nothing here shows that it then settles into the profile of P6 and not into
  halos of its own shape; nor can the model compute the heights of the acoustic peaks or the growth
  of structure. The contradiction of 0.4 is Known failure 2 of the README: reworded, not removed.

Cells changed by the statement: none in value. `dynamics/gw170817-shapiro-delay` is now answered
(zero: the component acts on waves and on light through the one metric), with the status quo's code.

### Λ and not H₀ in a₀: an argument, and the bit stays

P1 to P3 give the medium two constants, G and Λ, besides c. A constitutive law of the medium can
contain its constants and not the state of one solution, and H₀ is a state (it changes with time).
The only acceleration that c, G and Λ make is c²√Λ times a pure number. That is an argument for
tying a₀ to Λ. It was written after galaxy data had been seen, the two candidates differ by
√(1 − Ω_m) = 0.84 in a₀, and the pure number is still asserted, so **the 1-bit charge stays**
(the reviewer's point; accepted). What the argument does give is a prediction: a₀ does not change
with redshift, where a₀ = cH(z)/2π would.

That prediction has one check on this machine, made after the choice
([derivations/08_high_redshift_bound.py](../derivations/08_high_redshift_bound.py)). The table was not
read by the script that made the choice (derivations/03 reads the SPARC dev split only), but it has
been known in this repository since the first session: a prediction of another row was registered
against it then, and the sign of its evolution was seen (first review, F15). It is not a blind test.

Because ν(y) ≥ y^(−1/2), no disc's
largest circular speed can be below (G M_bar a₀)^(1/4). On the 135 KMOS3D discs (Übler et al. 2017,
z = 0.6 to 2.5, VizieR table, unmodified):

| tie | below the bound | below by more than twice the mass error | median margin at z > 1.9 |
|---|---|---|---|
| a₀ from Λ, constant (this model) | 5 of 135 | 0 | +0.164 dex |
| a₀ = cH(z)/2π | 32 of 135; 21 of 46 at z > 1.9 | 15; 11 of 46 at z > 1.9 | +0.016 dex |

The table has no error on the speeds, only the paper's 0.15 dex on baryonic masses is used, and the
tabulated speed is a modelled maximum with a pressure-support correction. So this is weak: it says the
tie to H(z) is in difficulty at z > 1.9 and the tie to Λ is not contradicted. A bound that is met
confirms little. It does not remove the bit.

With sizes the bound becomes a prediction
([derivations/11_kmos3d_speeds_from_sizes.py](../derivations/11_kmos3d_speeds_from_sizes.py)). The
survey's catalogue (Wisnioski et al. 2019, VizieR, in ~/Uploads) has effective radii; 114 of the 135
discs match it one to one by redshift and stellar mass. Each disc is a thin exponential disc of its
baryonic mass; the predicted number is the maximum of Freeman's curve times √ν. The matching rule and
the decision rule (contradicted if the mean of log₁₀(v_obs/v_pred) exceeds 0.075 dex in either
redshift bin; 0.075 dex is the paper's 0.15 dex on baryonic mass, in speed) were committed before the
script was first run (commit c88a79d).

| law | z < 1.2 (56 discs) | z > 1.9 (40 discs) | by the rule |
|---|---|---|---|
| visible matter only, Newton | +0.164 ± 0.018 | +0.001 ± 0.019 | contradicted |
| this model: ν with a₀ from Λ, constant | +0.070 ± 0.012 | −0.037 ± 0.017 | not contradicted, marginally (by 0.005 dex) |
| ν with a₀ = cH(z)/2π | +0.027 ± 0.012 | −0.108 ± 0.015 | contradicted |
| added after the first run, for comparison: the row `mond`, a₀ = 1.1 × 10⁻¹⁰ fitted to SPARC | +0.058 ± 0.012 | −0.045 ± 0.016 | not contradicted |

What is honest to say: of the three laws of the rule, the model's tie is the one the rule does not
contradict, and it clears the rule by 0.005 dex in the first bin, which by the board's own definition
is marginal (the verdict flips if the allowance is 10% smaller). **The sharper test is the difference
between the two bins** (the reviewer's reading, accepted): the allowance stands for a common error of
the mass scale, and a common error cannot make the bins differ. There the model is off by
0.107 ± 0.021 dex, five times its error; `mond` by 0.103; visible matter alone by 0.163. Every law
with a constant scale shows the trend, so either the data carry it (gas masses from scaling
relations, sizes at different rest wavelengths, the pressure-support correction) or no law with a
constant a₀ survives; this table cannot tell which. That is what the check shows, more than the 0.005.
It is not to be quoted as a passed out-of-sample test: one check, marginal, not blind, not scored,
with an unexplained trend the size of the allowance.

**What the eval then showed: with the survey's disc, the rule contradicts the tie.** The check above
used an infinitely thin disc, the rule as committed. Another helper then built
`galaxies/kmos3d-peak-speed` (868f50a) with its own error model and the disc the survey assumed when
it derived the speeds (thick, axis ratio 0.25, peak 7.8% below Freeman's), which is the consistent
choice because the tabulated speed is the peak of that template. Its diagnostics print this file's
rule on its inputs (116 discs):

| law | z < 1.2 | z > 1.9 | by the rule of c88a79d |
|---|---|---|---|
| this model | +0.100 ± 0.013 | −0.011 ± 0.016 | **contradicted** |
| `mond` | +0.089 | −0.019 | contradicted |
| visible matter only | +0.186 | +0.026 | contradicted |
| the status quo's halo recipe | +0.067 | −0.047 | not contradicted |

The eval cell itself: PASS, marginal (χ²/dof 1.88 against a band edge of 2; 5.5σ as scored), flagged
selected because this row's owner asked for the eval after seeing derivations/11; `mond` 1.69
(marginal), the status quo's recipe 1.43. The difference between the bins is −0.112 ± 0.021 for this
row and about the same for every row, the status quo's included: unexplained by every law tried, and
not evidence for or against the tie. Nothing in the row was changed for or after the eval. The check separates a constant a₀
from one that follows H(z); it does not separate this model from `mond`, whose fitted a₀ does
slightly better in the first bin and slightly worse in the second. Its residual changes by 0.107 ± 0.021 dex between the
bins; the rule did not ask about a trend, and a constant a₀ does not produce one (gas masses from
scaling relations and sizes measured at different rest wavelengths could). A thick disc lowers the
peak speed by a few per cent and would take the first bin across the allowance; a bulge does the
opposite. The table has no errors on the speeds. It is one check, not blind (the table was known
here), not scored, and it does not remove the bit. As an eval, with its error model argued by someone
else, it would be the first place where this row's answer could differ from `mond`'s by more than a
zero point and from a halo model's in kind.

### Can P6 give one function with no choice?

No. P1 to P5 and the statement above constrain ν at its two ends and not in between. At high
acceleration the excess must vanish fast enough for the planets (an eval on this board, used as a
bound when the form was chosen). At low acceleration a scale-free response, ν → y^(−1/2), is what
"critical" means in P6; it is postulated, and it is what makes rotation curves flat. Conservation
(P5) bounds how far the law can extend (the budget above) and says nothing about its shape. The
Bose form was chosen among four on the dev split and is its authors' fit to the same galaxies: 12
bits, kept. A derivation would need the equation of state of the component in a gravitational
field, and P5's P(X) near equilibrium does not supply it: it gives dust. The one published
derivation of such a law from a P(X) (superfluid dark matter) gives a force that is not gravity and
does not bend light; that row fails the lensing eval here.

One form that would need no choice was looked at and rejected
([derivations/10](../derivations/10_a_form_without_a_choice_rejected.py)). Written for the true
acceleration, the Bose factor reads g(1 − e^(−g/a₀)) = g_N: "the pull of visible matter is amplified
by the occupation, at the temperature of the medium's de Sitter horizon, of quanta of energy ħg/c",
and the Gibbons–Hawking temperature then gives a₀ = c²√(Λ/3)/2π with no shape parameter. It is not a
derivation: the 2π comes from choosing that quantum (compare the Unruh temperature of g with the de
Sitter temperature and the 2π cancels, leaving a₀ 2π times too large); nothing in P1 to P7 says a pull
is amplified by an occupation number; the model has no ħ. And it fits worse: χ²/dof 5.15 on the dev
split at the model's a₀, against 4.74 for the chosen form (5.09 against 4.69 with a₀ fitted). Not adopted.

The natural alternative was also tried, and it fails
([derivations/12](../derivations/12_isothermal_alternative.py); rule committed before the run, commit
7c3740a). Since P5 now says the component is collisionless, a referee would ask why it is not in its
maximum-entropy state: an isothermal halo, ρ_d ∝ exp(−Φ/σ²), with σ² = √(G M_b a₀)/2 (the flat part
of P6) and one universal central surface density κ a₀/2πG. That would be a physical statement and one
fitted number in place of a function chosen among four. On the dev split of the SPARC rotation curves
it gives χ²/dof 17.3 at the best κ (2.0), against 4.74 for P6's function: with κ = 2 the halo is too
heavy inside (median predicted/observed speed 1.05 at the second measured point) and has not reached
its asymptotic speed outside (0.84 at the last point). So P6's halo is not an isothermal sphere of its
own asymptotic dispersion, P6's function stays a choice, and this is one more way in which P6 is not
derived from P5.

The model's a₀ is 8.94 × 10⁻¹¹ m/s², from the two fitted cosmological numbers and 1/2π. The lensing
reductions of Mistele et al. put the zero point 14 to 15% higher in speed. It is left as it is.

### What the model is on a Bell test

After the cut of P8 to P10 nothing in the model is quantum. P1 to P7 are fields with definite values,
local partial differential equations with an initial-value problem, and one light cone for every
excitation. With freely chosen settings that is a local realistic model, and Bell's theorem applies.
The model has no atoms, photons or detectors with which to say where inside the local bounds it
lies, so it answers the most favourable local values, which are the row `local-hidden-variables`'s,
borrowed and declared, and it **fails**: Munich atoms 5.7σ, NIST photons 5.7σ, Innsbruck scan
χ²/dof 47, the fourth GHZ correlation χ²/dof 9950. The delayed-choice cell (shown, not counted) is
answered in this directory as a classical wave and fails on the anticorrelation (χ²/dof 26). The
manifest's claims say `ftl: forbidden`, `entanglement: denied` (by construction, and refuted here).
Stating this failure costs 13.6 kbit of borrowed code; leaving the cells dark would have been
cheaper and would have hidden the model's largest failure.

### Why cells were added while knobs were being cut

A row that declines a question its postulates answer is shorter and is not more honest. The model's
equations in the gravity sector are Einstein's, so it answers the Moon test and Kepler's third law;
its light travels on the one cone, so it answers aberration, the delay of a signal and Fizeau's drag;
it is local, so it answers the Bell tests and fails. None of these cells is the model's own and each
is declared as someone else's. They cost 22.3 kbit of description by difference (Bell 14.3; the light cone
and mechanics together 8.0). The cuts alone took the row from 126.5 to 95.7 kbit; with these
answers and the reasons for what it declines it stands at 117.8.

## Log of the cuts

Firm passes are given as: all (run from borrowed code / from this directory's code / **of those, not identical to
the status quo's or a published row's answer**). The last number is the one to watch; retyping is not owning.

| knob | description bits | parameters (fitted) | charge bits | counted evals answered | firm passes | strict FAILs (counted) | note |
|---|---|---|---|---|---|---|---|
| start, 0.4 | 126,460 | 18 (14) | 19 | 37 of 84 | 26 (24 / 2 / **0**) | 7 | the 0.4 row on the board of this session (84 counted evals; it was 37 of 52 on the last board of session 2). The two from this directory's code are the primordial tilt (= `starobinsky-inflation`) and lensing mass = dynamical mass (= `general-relativity` and others). |
| P11, the liquid drop: dropped with its cells | 120,597 | 7 (3) | 19 | 33 of 84 | 26 (24 / 2 / **0**) | 3 | 11 fitted numbers (119.6 bits) and `liquid-drop`'s module (9,400 bits alone) gone; four counted nuclear FAILs become out of scope. `modules/out_of_scope.py` is new and costs own bits: it carries the reasons. |
| P8, P9, P10 (Dirac, Bethe-Welton, Hylleraas): dropped with their cells | 99,378 | 7 (3) | 16 | 30 of 85 | 26 (24 / 2 / **0**) | 0 | three textbook postulates, three modules (27,960 bits alone), the 3-bit cutoff charge, a 17-bit grid literal and the constants h, alpha, eV gone. Three counted atomic FAILs (hydrogen levels 80%, helium 57%, term values 74% closeness) become out of scope. The particle pack was already out of scope; its reasons moved to `modules/out_of_scope.py`. The imported share of code rises to 58% because own code fell, not because anything was borrowed. |
| `matter/*` (the status quo's thermodynamic identities, borrowed): dropped with its cells | 95,714 | 7 (3) | 16 | 30 of 85 | 26 (24 / 2 / **0**) | 0 | `status-quo/modules/matter.py` (5,032 bits alone) gone. The two cells it answered were shown, not counted, and identical to the status quo's. The white-dwarf slot and the other bulk-matter observables are declared out of scope with reasons; reasons are kept to one short line each because they are charged as own source. |
| P5 and P6: one statement of the dark component | 95,714 | 7 (3) | 16 | 30 of 85 | 26 (24 / 2 / **0**) | 0 | no scored value changes. Shown cell added: `dynamics/gw170817-shapiro-delay` PASS (status quo's code). New failure stated with a number: the law gives a cluster 2.1 to 4.6 times its visible mass where the cosmic ratio is 5.25. New prediction that can fail: r_h Σ n v_f² ≤ 140 (km/s)²/Mpc². Not resolved: no dynamics for the component (Known failure 2 of the README, reworded). derivations/06 is replaced by derivations/07, which reads its inputs. |

| the quantum question: decided (a local classical field theory), Bell and GHZ cells answered with the local bounds | 110,026 | 7 (3) | 16 | 34 of 85 | 26 (24 / 2 / **0**) | 4 | `local-hidden-variables/modules/local_realism.py` borrowed (+13,568 bits): four counted FAILs (Munich 5.7σ, NIST 5.7σ, Innsbruck χ²/dof 47, GHZ χ²/dof 9950), all = `local-hidden-variables`. Delayed choice (shown) from this directory's code: FAIL, = `semiclassical-radiation`. `claims:` block added: ftl forbidden, 3 + 1 dimensions, entanglement denied and refuted, unseen 95% of the energy budget, four untested predictions. |
| the new packs: electromagnetism (declared out of scope but for what needs only the one cone) and mechanics (the Newtonian limit) | 117,978 | 7 (3) | 16 | 38 of 86 | 30 (28 / 2 / **0**) | 4 | not a cut: cells the postulates answer and nobody had asked. `status-quo/modules/history_em.py` and `history_mechanics.py` borrowed; Fizeau's drag written here and declared `same_physics_as: status-quo`. Four more counted firm passes (aberration, Fizeau, Moon test, third law), every one the status quo's, Newton's or special relativity's. Eleven electromagnetic observables declined: no charge, no field, no quantum of light. Cavendish's density declined: G is consumed. Cost: 7,952 bits. |
| the stellar mass scale fitted per galaxy at run time: removed | 116,071 | 6 (3) | 16 | 38 of 86 | 30 (28 / 2 / **0**) | 4 | the model fits nothing at run time. `galaxies/sparc-outer-from-inner` (shown): marginal PASS χ²/dof 6.34 → TENSION 12.73; no counted cell changes. |
| out-of-scope reasons for the evals that landed during the session; README rewritten for 0.5 | 117,159 | 6 (3) | 16 | 38 of 87 | 30 (28 / 2 / **0**) | 4 | `modules/out_of_scope.py` names 57 observables with eight reasons and costs 9.5 kbit alone: saying no is charged. `cosmo.dark_energy_density` is declined (Λ is fitted); run backwards, the tie a₀(Λ) would give Ω_Λ = 1.06 against 0.705 (derivations/07, part e). |
| (no knob) a check of the Λ tie on a table the script that made the choice did not read | 117,159 | 6 (3) | 16 | 38 of 87 | 30 (28 / 2 / **0**) | 4 | derivations/08: on the KMOS3D discs the bound v_max ≥ (G M_bar a₀)^(1/4) is met with a constant a₀ (0 of 135 beyond twice the mass error) and not with a₀ = cH(z)/2π (11 of 46 at z > 1.9). Not scored; the bit stays. |
| the condensate form P(X) of P5: removed (the reviewer's objection: a pressureless fluid has no static equilibrium, so P5 contradicted P6) | 117,159 | 6 (3) | 16 | 38 of 87 | 30 (28 / 2 / **0**) | 4 | no cell changes: no cell used P(X). derivations/09: the condensate's halos end inside 82 kpc and fail `galaxies/kids-lensing-rar` (χ²/dof 5.67 against 1.54); random motions of σ = v_f/√2 can hold P6's profile (w ≈ 10⁻⁷) and are not derived. P5 is now cold dark matter by another name. Wording of the KMOS3D check corrected: the table was known here since the first session. |
| (no knob) run with probes; reasons for three more evals; a form without a choice looked at and rejected | 117,807 | 6 (3) | 16 | 38 of 89 | 30 (28 / 2 / **0**) | 4 | probes flag the NIST cell `insensitive` (the bound does not depend on the inputs) and the GHZ cell `lookup-like`; both are FAILs. `./pe scan` finds no scored number in the row's files. derivations/10: the thermal form g(1 − e^(−g/a₀)) = g_N fits worse (5.15 against 4.74) and is not a derivation. |
| (no knob) the Λ tie as a prediction with sizes, rule committed before the run | 117,807 | 6 (3) | 16 | 38 of 89 | 30 (28 / 2 / **0**) | 4 | derivations/11, 114 KMOS3D discs: mean log₁₀(v_obs/v_pred) +0.070 ± 0.012 (z < 1.2) and −0.037 ± 0.017 (z > 1.9) against an allowance of 0.075: not contradicted, marginally (by 0.005 dex). Visible matter alone (+0.164) and a₀ = cH(z)/2π (−0.108) are contradicted. The difference between the bins, 0.107 ± 0.021 dex, is the sharper test and is unexplained for every constant-scale law. Not scored; not a passed test. |
| refactor: the three modules that only borrow general relativity's code are one (`modules/relativity.py`) | 117,775 | 6 (3) | 16 | 38 of 89 | 30 (28 / 2 / **0**) | 4 | no cell changes; 32 bits. |
| (no knob) the natural alternative to the chosen function, an isothermal halo: tried by a rule committed first, and it fails | 117,775 | 6 (3) | 16 | 38 of 89 | 30 (28 / 2 / **0**) | 4 | derivations/12: χ²/dof 17.3 on the SPARC dev split against 4.74. The function of P6 stays a choice (12 bits). |
| (no knob) first out-of-sample look at the tie with sizes: contradicted by the row's own rule with the survey's disc | 117,871 | 6 (3) | 16 | 39 of 90 | 30 (28 / 2 / **0**) | 4 | `galaxies/kmos3d-peak-speed` (another helper's eval, asked for by this row's owner): marginal PASS, χ²/dof 1.88, flagged selected; `mond` 1.69, status quo 1.43. The rule of c88a79d on the eval's thick-disc inputs: +0.100 at z < 1.2 against 0.075: contradicted (thin disc, as committed: +0.070, not contradicted by 0.005). Nothing was changed for or after the eval. The bits on the tie stay charged. |
| (no knob) P6 inside the Galaxy's field: the reading committed before the code (5eda35f), the code before the run (3b1cc4d) | 126,655 | 6 (3) | 16 | 41 of 101 | 31 (29 / 2 / **0**) | **5** | two reviewer findings, 2026-12-15 20:29 to 20:35 PST. **g**_N in P6 is the total Newtonian field of visible matter, so P6 is the source term of quasi-linear MOND and has its external-field effect. `dynamics/saturn-external-field-quadrupole` (counted): Q₂ = 2.593 × 10⁻²⁶ s⁻² from this directory's integral (derivations/13: equal to a second evaluation to 3 parts in 10⁵ and to the reviewer's to better than 1 in 10⁴), **FAIL, 7.6σ**, as predicted. `galaxies/wide-binaries-banik2024` (shown): FAIL, 10.9σ, as predicted. `galaxies/wide-binaries-chae2023` (shown): TENSION, 4.7σ; a pass was predicted and did not happen. The binary cells borrow `mond`'s flux integral (+4.4 kbit; the own module +7.9 kbit, each counted alone). No parameter added or changed; the function ν was not reselected. "Zero to machine precision at Saturn" withdrawn. The counts in this row are the ledger's on the results of the lead's run of 20:24 to 20:30 PST plus these three cells (101 counted evals with a result at 20:34 PST; the rows above are on the board of 90). |
| (no knob) the board grew: every eval answered or declined in words; P7's Yukawa term stated before its run (effc633), the code and the run after (6ebcb5c) | 146,039 | 6 (3) | 16 | 46 of 105 | 36 (33 / 3 / **0**) | **5** | 2026-12-15, 21:00 to 21:30 PST, on the lead's brief and the reviewer's four points. Own: `gravity.yukawa_strength` from P7, strength 1/3 (chain in the module), range 6.0 × 10⁻²⁹ m from N with instant reheating assumed; answer 0, PASS, = the status quo's: a pass by distance. Imports from the status quo's code: graviton mass, pulsar-white-dwarf decay, time dilation (2 evals), Tolman's test (shown). Fourteen observables declined with reasons, none answered as a twin of a null result (α drift, spontaneous radiation, neutrality, quantum Hall, proton decay, muonic Lamb shift, helium, FIRAS, four refraction cells, big G by matter waves, UV Tolman pairs). The third number of the firm passes (from this directory's code) goes from 2 to 3 and the number to watch stays **0**. Knob bits 123.7 → 136.9: all 13.2 are literals inside the four borrowed modules; parameters, charge bits and this directory's literals are unchanged. Description 132,567 → 146,039 bits. By the harness merged at 21:25 PST (fe0cc24: rows run from a stage of what is charged) the same files measure 144,826 bits and 156.3 knob bits (parameter bits 55 → 74: the harness's charging changed, the parameters did not); the fixture `_patchwork`, given the same staples and declines, measures 131,584 bits, with 37 firm passes to this row's 36. |
