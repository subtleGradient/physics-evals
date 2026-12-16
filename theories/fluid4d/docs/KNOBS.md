# fluid4d: every knob, what it costs, and what became of it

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

| | 0.4 | 0.5 (updated as the cuts land) |
|---|---|---|
| postulates | 11 (P1 to P11) | see the end of this file |
| declared parameters | 18, of which 14 fitted | |
| parameter bits / charge bits / literal bits | 177.4 / 19 / 23.3 | |
| description length | 126,460 bits: own 38,456, borrowed 34,520, SDK 53,288 | |
| imported share of code | 47% | |
| counted evals answered | 37 of 52 | |
| firm passes | 26: 24 run from borrowed code, 2 from this directory's code (the primordial tilt, which is Starobinsky's, and lensing mass = dynamical mass, which is general relativity's) | |
| firm passes of its own that the status quo lacks | 0 | |
| strict FAILs on counted evals | 7, all on atoms and nuclei, all imports | |

## Numbers and fitted parameters

| knob | what it is | cost | cells that depend on it | fate |
|---|---|---|---|---|
| `Omega_m` = 0.295 | today's share of everything that dilutes as a⁻³ | 10.0 bits, fitted | all of `cosmology/*` but the tilt; through Λ, a₀ and so all of `galaxies/*` and the solar-system cell | **KEPT.** The medium does not fix it: in P5 the amount of conserved excitation is an integration constant (derivations/02). It is the same number as ΛCDM's, fitted to the same data, and the cells say in-sample. |
| `H0_km_s_mpc` = 68.85 | the expansion rate today | 13.3 bits, fitted | the same | **KEPT.** With Omega_m it fixes the one material constant Λ = 3(1 − Ω_m)H₀²/c²; the second number says when "today" is, which no theory of the medium could fix. |
| `N_eff` = 3.046 | radiation in neutrinos, in units of one species | 13.3 bits, postulated | the sound horizon: `cosmology/planck2018-acoustic-scale`, `cosmology/desi-dr2-bao-absolute` | **KEPT AS AN IMPORT, and said.** It is the Standard Model's number. The model has no neutrinos; without this number those two cells cannot be computed. |
| `efolds` = 55 | e-folds of inflation after the pivot scale left the horizon | 6.6 bits, postulated | `cosmology/planck2018-primordial` | **KEPT.** Needs the reheating history, which needs the matter content and the scalaron mass (the amplitude of the spectrum, not scored here). P1 to P7 have neither. |
| `efolds_spread` = 5 | half-width of the range of N, returned as the answer's own uncertainty | 3.3 bits, postulated | the same | **KEPT.** It covers what the postulates leave uncomputed (reheating) and nothing else. The cell passes for every N in 50 to 60. |
| `response_law` = bose | which ν(y) | 8 bits as a word, plus the 12-bit charge below | `galaxies/*` but the mass ratio; the solar-system cell | see "Choices of form" |
| `upsilon_scatter_dex` = 0.1 | prior width on one stellar mass scale per galaxy when part of a curve is offered | 3.3 bits, measured (Lelli et al. 2016, Sec. 5.3) | `galaxies/sparc-outer-from-inner` | **KEPT.** It is a property of stars, not of the medium; `mond` carries the same. |
| `r0_fm`, `a_volume_mev`, `a_surface_mev`, `a_asymmetry_mev`, `a_pairing_mev` | the liquid drop's five coefficients | 79.7 bits, fitted by `liquid-drop` | `nuclear/*` | **DROPPED WITH ITS CELLS** (P11 below). |
| six `sigma_*` of the drop | rms residuals of that fit, returned as uncertainties | 39.9 bits, fitted | `nuclear/*` | **DROPPED WITH ITS CELLS.** |
| `response_law` counts as the third "fitted" parameter in the tallies below: it is a word, not a number. | | | | |
| literal `0.05` (/Mpc) in modules/cosmology.py | the scale at which N is counted | 0 bits (one digit) | the tilt | **KEPT.** A convention, Planck's pivot. |
| literals in modules/twoelectron.py, fluctuations.py | grid sizes, basis sizes | 23.3 bits | `atomic/*` | **DROPPED WITH ITS CELLS** (P8 to P10 below). |

## Choices of form, and declared charges

| knob | what it is | cost | cells | fate |
|---|---|---|---|---|
| ν(y) = 1/(1 − e^(−√y)) | the response law of P6, selected among four candidates on the dev split; it is McGaugh, Lelli and Schombert's fitting function | 12-bit charge (2 for the choice, 10 for a shape fitted by its authors) | `galaxies/*`, solar-system cell | **KEPT, and it stays a choice.** P1 to P5 constrain it at both ends and not in between: see "Can P6 give one function?" below. |
| 1/2π in a₀ = c²√(Λ/3)/2π | a pure number | 3-bit charge | the same | **KEPT, not derived.** The model predicts a₀ = 8.9 × 10⁻¹¹ m/s² from the two fitted numbers; the later lensing reductions want about 1.2 × 10⁻¹⁰ or more (zero point 14 to 15% low in speed). Nothing is retuned. |
| Λ and not H₀ in a₀ | which rate the acceleration scale is tied to | 1-bit charge | the same | **REMOVED by an argument** (below): a constitutive law can contain only the medium's constants, and H₀ is not one. |
| upper cutoff of P9 = mc²/ħ | Bethe's choice | 3-bit charge | hydrogen s levels | **DROPPED WITH ITS CELLS.** |
| signature of the medium's metric | one of the four directions of P1 is time-like | not charged at 0.4 and not stated | everything | **KEPT, and now stated in P1.** It is a postulate. It is why static fields spread over spheres in three dimensions. |
| the length ℓ of P7 | coefficient of the R² term | no number in the row | none (the amplitude of the primordial spectrum is not scored) | **KEPT as a free constant that no cell uses**, and said. If the amplitude were scored it would be a fitted number. |

## Postulates

| knob | what it is | fate |
|---|---|---|
| P1 one medium, state = metric | | **KEPT**; the signature is now part of it. |
| P2 fluid symmetry (relabelling) | | **KEPT.** |
| P3 second gradient | with P1, P2: Lovelock's theorem, Einstein's equations, two constants (G, Λ) | **KEPT.** |
| P4 matter is excitation on one cone | assumed, as the equivalence principle is in general relativity | **KEPT.** |
| P5 the elements are conserved | one conserved fluid near equilibrium: Λ plus a component that dilutes as a⁻³ | **KEPT, and made the one statement of the dark component** (below). |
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

## Stated sigmas

| sigma | covers | fate |
|---|---|---|
| tilt and tensor ratio: half the change from N − 5 to N + 5 | the uncomputed reheating history | **KEPT.** |
| hydrogen s levels: the factor-2 freedom of P9's cutoff | a choice inside an imported postulate | **DROPPED WITH ITS CELLS.** |
| two-electron levels: basis size, truncation | numerics of an imported postulate | **DROPPED WITH ITS CELLS.** |
| nuclear: six rms residuals | true by construction | **DROPPED WITH ITS CELLS.** |
| galaxy cells | none stated | unchanged |

## The arguments referred to above

(Filled in with the commits that act on them: the one statement of the dark component; Λ and not H₀; can
P6 give one function; what the model is on a Bell test.)

## Log of the cuts

Firm passes are given as: all (run from borrowed code / from this directory's code / **of those, not identical to
the status quo's or a published row's answer**). The last number is the one to watch; retyping is not owning.

| knob | description bits | parameters (fitted) | charge bits | counted evals answered | firm passes | strict FAILs (counted) | note |
|---|---|---|---|---|---|---|---|
| start, 0.4 | 126,460 | 18 (14) | 19 | 37 of 84 | 26 (24 / 2 / **0**) | 7 | the 0.4 row on the board of this session (84 counted evals; it was 37 of 52 on the last board of session 2). The two from this directory's code are the primordial tilt (= `starobinsky-inflation`) and lensing mass = dynamical mass (= `general-relativity` and others). |
| P11, the liquid drop: dropped with its cells | 120,597 | 7 (3) | 19 | 33 of 84 | 26 (24 / 2 / **0**) | 3 | 11 fitted numbers (119.6 bits) and `liquid-drop`'s module (9,400 bits alone) gone; four counted nuclear FAILs become out of scope. `modules/out_of_scope.py` is new and costs own bits: it carries the reasons. |
| P8, P9, P10 (Dirac, Bethe-Welton, Hylleraas): dropped with their cells | 99,378 | 7 (3) | 16 | 30 of 85 | 26 (24 / 2 / **0**) | 0 | three textbook postulates, three modules (27,960 bits alone), the 3-bit cutoff charge, a 17-bit grid literal and the constants h, alpha, eV gone. Three counted atomic FAILs (hydrogen levels 80%, helium 57%, term values 74% closeness) become out of scope. The particle pack was already out of scope; its reasons moved to `modules/out_of_scope.py`. The imported share of code rises to 58% because own code fell, not because anything was borrowed. |
| `matter/*` (the status quo's thermodynamic identities, borrowed): dropped with its cells | 95,714 | 7 (3) | 16 | 30 of 85 | 26 (24 / 2 / **0**) | 0 | `status-quo/modules/matter.py` (5,032 bits alone) gone. The two cells it answered were shown, not counted, and identical to the status quo's. The white-dwarf slot and the other bulk-matter observables are declared out of scope with reasons; reasons are kept to one short line each because they are charged as own source. |
