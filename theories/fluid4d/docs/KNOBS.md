# fluid4d: an inventory of knobs, taken at version 0.4 before anything was changed

Written on 2026-12-15 (third session) from the files of version 0.4 as they stood at commit 2836af7,
before any removal. "Knob" here means anything a person could have set differently and that an eval
could have informed: a declared parameter, a charged choice, a literal, a borrowed file, a textbook
result adopted as a postulate, or a form chosen among candidates. For each one the table says what
data chose it and what can be done about it. The removals themselves are separate commits; each
records what was gained and which cells were lost in the changelog of the README.

The harness's numbers for version 0.4 (scoreboard of commit 7943027, all packs, with probes):
description length 74,756 bits (own code 39,248; borrowed code 35,312; parameters 177; charges 19),
knob bits 220 (parameters 177, charges 19, literals 23), shared core 0.0, imported share 0.50 of
the executed lines, 27 firm passes on counted evals, 0 of them from the model's own code where the
status quo is silent or worse.

## 1. Declared parameters (18; 177 bits)

| parameter | value | bits | status | what data chose it | what can be done |
|---|---|---|---|---|---|
| `Omega_m` | 0.295 | 10.0 | fitted | six cosmology evals, through the status quo's fit; the value is copied | Stays as long as the cosmology cells stay. It cannot be derived: P5 gives the form Λ + matter, not the amounts. Dropped only together with all fitted cosmology cells. |
| `H0_km_s_mpc` | 68.85 | 13.3 | fitted | the same | The same. |
| `N_eff` | 3.046 | 13.3 | postulated | none here; a Standard-Model number about neutrinos, on which the model says nothing | Cannot be derived. It is an input the borrowed cosmology module needs; it should be named as borrowed from the Standard Model, which the model does not contain. |
| `efolds` | 55 | 6.6 | postulated | typed by someone who knew that 1 − 2/N ≈ 0.965 needs N ≈ 57; "50 to 60" is the textbook range | Can be replaced by a computed bracket: N follows from the amplitude of the fluctuations, the temperature of the black body today and the reheating temperature, and only the last is unknown to the model (between instant reheating and the latest that nucleosynthesis allows). The centre 55 is then no longer typed; the stated range gets wider and the pass weaker. |
| `efolds_spread` | 5 | 3.3 | postulated | the same | Removed by the same computation. |
| `response_law` | bose | 8.0 | fitted | the dev split of SPARC among four candidates here; all of SPARC by McGaugh, Lelli and Schombert | See section 6. It can be removed only by deriving a law from P5, or by dropping P6 with the galaxy cells. |
| `upsilon_scatter_dex` | 0.1 | 3.3 | measured | Lelli, McGaugh and Schombert 2016, their scatter of stellar mass-to-light ratios | A property of stars, not of the medium. It stays as long as the rotation-curve eval offers calibration data, and goes with P6. |
| `r0_fm`, `a_volume_mev`, `a_surface_mev`, `a_asymmetry_mev`, `a_pairing_mev` | 1.228, 15.529, 16.879, 22.948, 11.555 | 79.7 | fitted | the dev splits of the nuclear evals, by `liquid-drop`'s own fit | Removable today. Nothing in P1–P10 constrains them. They buy four counted nuclear cells, all of which fail strictly. |
| six `sigma_*` | 3.3, 0.12, 2.6, 1.5, 1.9, 1.1 | 39.9 | fitted | rms residuals of that fit | Removable with the five above. |

## 2. Declared charges (4; 19 bits)

| charge | bits | what data informed the choice | what can be done |
|---|---|---|---|
| the response law was selected with data | 12 | SPARC | As `response_law` above. |
| the factor 1/2π in a₀ = c²√(Λ/3)/2π | 3 | the known value of a₀ from rotation curves | No derivation exists in this model or in the literature it draws on. It goes only with P6, or by fitting a₀ (which costs more bits and, by the lensing evals, fits better). |
| Λ in place of H₀ in that tie | 1 | none decisive; the two differ by 16% and the out-of-sample lensing zero point prefers H₀ | The same. It was chosen before the lensing evals existed and is not to be retuned. |
| the upper cutoff of P9 | 3 | none (Bethe's choice of 1947), but a factor 2 moves the Lamb shift by 8 to 10% | Goes with P9. |

## 3. Literals of two or more digits in the model's own files

| literal | file | charged | what it is | what can be done |
|---|---|---|---|---|
| `16` | modules/cosmology.py | 6.6 bits | r = 16 ε, a coefficient of slow roll | Mathematics; stays. |
| `40001` | modules/twoelectron.py | 16.6 bits | points of a radial grid | Numerical resolution, not physics; goes with P10. |
| `3000`, `30` | modules/fluctuations.py | 0 (one significant digit) | grid points and box edge of the Bethe sum | Numerical; go with P9. |
| `40.0` | modules/twoelectron.py | 0 | box edge in units of n²/(Z − 1) | Numerical; goes with P10. |
| `0.05` | modules/cosmology.py | 0 | the pivot scale, per megaparsec, from which N is counted | A convention of the data (Planck's pivot). It should come from the eval's inputs, not from the module. |
| `1e-6`, `1e-10`, ±5 prior widths, the token 1 km/s | modules/galaxies.py, twoelectron.py | 0 | tolerances, bounds of a one-dimensional search, a floor | Numerical; no data chose them. |
| powers of ten for units (`1e3`, `1e6`, `1e-15`, `100.0`) | several | 0 | unit conversions | Stay. |

There is no other literal of two or more significant digits in the model's own code.

## 4. Borrowed files (6; 35,312 bits of the description, 0.50 of the executed lines)

| file | bits alone | what it buys | what can be done |
|---|---|---|---|
| `liquid-drop/modules/nuclear.py` | 9,768 | four counted nuclear cells, none passing | Removable today, with its eleven parameters. |
| `status-quo/modules/matter.py` | 5,136 | two uncounted cells that are identities of thermodynamics | Removable today. Nothing in the model is specific to them. |
| `status-quo/modules/dynamics.py` | 13,448 | seven counted cells, all passing, all identical to general relativity's | Stays while the row claims Einstein's equations (P1–P3 with Lovelock's theorem). The borrow is honest (the equations are the same) and is the largest single item of the description. It could be shrunk only by writing the calculations again, which would move bits from "borrowed" to "own" without removing a single one. |
| `status-quo/modules/gravity.py` | 2,984 | six counted cells, passing, identical | The same. |
| `status-quo/modules/lorentz.py` | 5,600 | six counted cells, passing, identical | The same. |
| `status-quo/modules/cosmology.py` | 5,536 | seven counted cells with the two fitted numbers | Stays while P5 stays. |

## 5. Postulates that are textbook or literature results adopted whole

Every postulate of this model is a known result. The table says which ones the model could not
have written itself.

| postulate | whose result | what the model adds | what can be done |
|---|---|---|---|
| P1–P3 | Einstein's equations by Lovelock's theorem (1971) | the reading as a fluid with no reference configuration | Kept. This is the core. |
| P4 | the equivalence principle | nothing | Kept as a postulate; named as one. |
| P5 | Scherrer's k-essence (2004): one kinetic fluid near the minimum of P(X) is Λ plus dust | nothing beyond flat ΛCDM's background | Kept or dropped in step (3), where P5 and P6 are confronted. |
| P6 | the fitting function of McGaugh, Lelli and Schombert (2016) with Milgrom's coincidence a₀ ≈ cH₀/2π | the tie to Λ instead of H₀ | Step (3). |
| P7 | Starobinsky's inflation (1980) | nothing; the row `starobinsky-inflation` has the same cell | Kept; N handled as in section 1. |
| P8 | Dirac's equation; the levels of Gordon and Darwin; the recoil rule of Brezin, Itzykson and Zinn-Justin; the finite-size shift | nothing | To be cut back to what the medium's own structure gives: a single excitation as a Korteweg fluid with a compact phase, which is the one-body Schrödinger equation (Madelung 1927) and nothing more. |
| P9 | the zero-point electromagnetic field, Bethe 1947, Welton 1948 | nothing; the field is not a mode of the medium | Removable, with the charge for its cutoff. |
| P10 | the two-electron Schrödinger equation with exchange; Hylleraas, Heisenberg | nothing; a wave in six dimensions is not a flow in space | Removable. |
| P11 | the liquid-drop model of von Weizsäcker, Bethe and Bacher | nothing | Removable. |

## 6. Places where a form was chosen among candidates

| choice | candidates | what chose | what can be done |
|---|---|---|---|
| the response function ν(y) | additive 1 + y^(−1/2), simple, standard, and the Bose form 1/(1 − e^(−√y)) | the dev split of SPARC and the bound at Saturn (derivations/03) | A medium with P(X) ∝ X^(3/2) in its condensed phase and a linear coupling of its phase to matter gives the additive form with no further choice (Berezhiani and Khoury 2015). That law is to be scored, whatever it does. The exponent 3/2 is itself a choice made with data (flat rotation curves). |
| the scale a₀ | fitted; c²√(Λ/3)/2π; cH₀/2π; Verlinde's cH₀/6 | asserted; the four were compared on the dev split | Section 2. |
| the dark component in galaxies | it gravitates as a halo (P5), or it only modifies the pull of visible matter (P6) | the cosmology evals chose the first, the galaxy evals the second | This is Known failure 1. It is a choice made twice in opposite directions, and it is the subject of step (3). |
| the next gradient order (P7) | R² alone; R² with the Weyl term | stability (the Weyl term brings a ghost) | Not a choice made with data. |
| leading-order or full slow roll | 1 − 2/N or the full expression | the module was refined after its first score; both pass | Noted in Known failures; the full expression is the correct one for the stated potential. |
| the upper cutoff of P9 | mc²/ħ within a factor of a few | Bethe | Goes with P9. |
| recoil of the nucleus (P8) | the reduced mass alone, or the invariant-mass rule | the hydrogen levels are closer with the second | Goes with the cut of P8. |
| higher s levels of helium | a constant quantum defect | convenience | Goes with P10. |
| the stated uncertainty of the tilt | ±5 e-folds | the textbook range | Section 1. |
| the lens | a point mass projected with the suite's routine | the eval's definition of the observable | Stays with P6. |
| flat space | curvature zero | assumed with ΛCDM; inflation (P7) is the stated reason | Stays. |

## 7. What the inventory says before any removal

1. Of the 220 knob bits, 120 are `liquid-drop`'s and buy no pass. 17 are a grid size. 13 are a
   neutrino number the model cannot speak about. 23 are the two numbers of ΛCDM. 28 are the galaxy
   law (12 + 3 + 1 charged, 8 for its name, 3 for a property of stars). 10 are the e-folds. 3 are
   Bethe's cutoff. 7 are a coefficient of slow roll.
2. Of the 74,756 bits of description, 35,312 are other rows' files, and of the 39,248 of its own,
   28,776 (the three atomic modules) are the status quo's atomic calculation written again at lower
   order. What is left that only this row has is about 10,000 bits: the galaxy law, the medium's
   constants, the slow roll on the R² potential and one line for the solar system.
3. No line of the model's own code ran for two packs (shared core 0.0), although `medium.py` is
   imported by the galaxy and the dynamics modules: the one function that serves both
   (`critical_acceleration`) is reached in the dynamics pack only through the solar-system cell.
4. The candidates for removal, in order of honesty gained per cell lost: P11 with its borrow (four
   failing cells); the `matter` borrow (two uncounted cells); P9 and P10 (two counted failing
   cells and several uncounted ones); the Dirac form of P8; the typed N; then the question that
   costs passing cells, P5 against P6.

## 8. What became of each knob in version 0.5 (added after the removals)

Sections 1 to 7 are the inventory as taken; nothing in them was edited. The steps are in
[REMOVALS.md](REMOVALS.md).

| knob of 0.4 | fate in 0.5 |
|---|---|
| `Omega_m`, `H0_km_s_mpc` (fitted, 23 bits) | kept; the only numbers left that an eval on this board informed |
| `N_eff` (13 bits) | kept; a Standard-Model number the borrowed background needs; now also used for the count of species in the e-fold calculation |
| `efolds`, `efolds_spread` (10 bits) | removed; N is computed from a measured amplitude (new input, 7 bits) between two bounds on reheating; the answer moved from 0.9650 to 0.9606 and the eval is listed as changed after data |
| `response_law`, `upsilon_scatter_dex`, the three charges of P6 (27 bits) | removed with P6 after the one-medium attempt |
| the eleven numbers of the liquid drop (120 bits) | removed with P11 |
| the charge for Bethe's cutoff (3 bits), the grid literal (17 bits) | removed with P9 and P10 |
| the coefficient 16 of slow roll (7 bits) | kept; joined by the 11 of the neutrino temperature (7 bits) |
| borrowed: `liquid-drop` nuclear, `status-quo` matter | removed |
| borrowed: `status-quo` gravity, dynamics, lorentz, cosmology | kept: the model claims Einstein's equations and flat ΛCDM's background, and these are their calculations |
| new borrow: `local-hidden-variables`' models | added, to answer the Bell evals with what a local medium can say |
| P6 (form chosen with data), P9, P10, P11 (textbook results adopted whole), the Dirac form of P8 | removed |
| P5 against P6 ("a choice made twice in opposite directions") | resolved by removing P6; the cost is in REMOVALS.md, step 3 |
| leading-order or full slow roll; the stated ±5 e-folds | the full expressions are kept; the stated uncertainty is now the computed bracket |

What is left that a person could set differently: the two fitted numbers; the rule that the answer for
N is the middle of its bracket (a uniform weight in the logarithm of the reheating density; the ends of
the bracket give 0.9540 and 0.9654 for the tilt); and the decision to answer the Bell evals with the
local bound instead of presupposing quantum mechanics.
