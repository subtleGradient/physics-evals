# evals/thermal — heat, gases and radiation as thermodynamics

Heat and radiation asked of every theory, from the measurements printed in the original literature: the
constants of black-body radiation, and (as they are added) gas laws, the mechanical equivalent of heat and
specific heats. The working theory is thermodynamics with statistical mechanics and, for radiation, the
quantum; the status quo contains it. A theory of everything is asked the same questions and is drawn as
out of scope where it has no answer.

A pack enters the means only when it has at least three counted evals; until then all of it is a preview.

| eval | observable | data | cases | counted |
|---|---|---|---|---|
| [radiation-constants-to-electron-charge](radiation-constants-to-electron-charge/README.md) | `radiation.elementary_charge_from_constants` | the Stefan-Boltzmann and displacement constants as printed by Planck (1913), against Millikan's oil-drop charge (1924) | 1 | yes; errors from the printed replicates (1.4 %); the answer was known (cells `selected`) |
| [hist-brownian-charge-per-mol](hist-brownian-charge-per-mol/README.md) | `brownian.charge_per_mol` | Fletcher's nine oil drops of 1911 (Millikan, *The Electron*, Table XIV): the charge per mol from Brownian displacements and speeds in a field, against electrolysis | 1 (nine replicates) | yes; error from the scatter of the nine drops (2.3 %); the answer was known (cells `selected`) |
| [hist-ion-diffusion-charge](hist-ion-diffusion-charge/README.md) | `ions.drift_pressure_over_diffusion` | J. J. Thomson 1906, Art. 39: N e for gaseous ions from drift over diffusion in four gases (Townsend, Rutherford, Zeleny; twenty printed values), against electrolysis | 1 (four gases as replicates) | no: it asks the relation that the Brownian eval above counts, on other objects, and one relation is counted once (error from the scatter of the four gases, 6.3 %) |
| [hist-latent-heat-steam](hist-latent-heat-steam/README.md) | `phase.coexistence_slope` (shared with `matter/water-clausius-clapeyron`) | steam at 100 °C: Regnault's slope of the vapour pressure against his heat of vaporization, Joule's equivalent and the steam volumes of Wüllner and Hirn, as printed in Planck's *Treatise on Thermodynamics* §§ 175, 181 | 1 | no: the verdict turns on which calorie Regnault's heat is in, which the book does not say (1.4 σ with Planck's choice, 4.0 σ with the other printed equivalent) |
| [hist-steam-specific-heat](hist-steam-specific-heat/README.md) | `phase.vapour_specific_heat` | the specific heat of steam from the second law and measurements on the boiling curve against Regnault's direct value, § 181 | 1 | no: the error (10 %) is our reading of the significant digits of one printed number |
| [hist-mechanical-equivalent](hist-mechanical-equivalent/README.md) | `heat.mechanical_equivalent_from_gas` | Mayer's method on air (specific heat, velocity of sound) against Joule's friction experiments, §§ 61, 84-89 | 1 | no: no printed error or replicate; the error is the rounding of the printed digits only, a floor |

The observables and their fields are in [OBSERVABLES.md](OBSERVABLES.md). Numbers typed from books are in
`data/hist-*/`, each with the string as printed, and each directory has a `check_typed_numbers.py`.

## Standings (2026-12-15)

| | radiation constants → electron charge |
|---|---|
| status-quo (Planck's law) | PASS, 0.5 σ (predicts 4.81 × 10⁻¹⁰ against 4.774 × 10⁻¹⁰ ± 1.4 %) |
| wien-radiation-law (historical) | FAIL, 7.5 σ (10.5 % above Planck's answer, 11.3 % above the oil drops) with the scored error, 1.0 % on the Stefan-Boltzmann constant from the two printed experiments; TENSION, 3.4 σ, if that error were 3 %; PASS, 2.1 σ, if it were 5 % (not scored; see the eval's README, "Verdicts") |
| rayleigh-jeans (historical) | out of scope, with the reason: no finite total radiation and no maximum |
| every other theory in the repository | out of scope |

### Standings of the evals added in the second pass (2026-12-15, status quo; every other row out of scope unless named)

| eval | counted | status-quo | other rows |
|---|---|---|---|
| hist-brownian-charge-per-mol | yes | PASS, 0.03 σ (the input returned: 2.8896 × 10¹⁴ against 2.8875 × 10¹⁴ ± 2.3 %) | none answers |
| hist-ion-diffusion-charge | no (same relation as the line above) | PASS, 0.3 σ (the input returned: 1.22 × 10¹⁰ against 1.247 × 10¹⁰ ± 6.3 %) | none answers |
| hist-latent-heat-steam | no | PASS, 1.4 σ with Planck's calorie; 4.0 σ with the other printed one | `thermodynamics`, `_patchwork`: the same borrowed number; `lib-coolprop`, `lib-iapws`: PASS, 2.4 σ from their own equation of state |
| hist-steam-specific-heat | no | PASS, 0.5 σ (0.455 against 0.48 ± 0.051) | `vapour-as-perfect-gas` (Planck's shortcut of § 182: 0.322): TENSION, 3.8 σ |
| hist-mechanical-equivalent | no | TENSION, 3.6 σ (412 × 10⁵ erg against Joule's 419 × 10⁵; the error is the rounding of the printed digits only) | none answers |

## Who is favoured by this pack existing

Thermodynamics and the quantum theory of radiation, and so the status quo. The evals are the historical
arguments for them, added by someone who knew how they come out. The rows that fail are the theories that
history dropped for these reasons (Wien's law as a complete law, the caloric); they were chosen because
they give another number, not because they are weak.

## What is not here, and why

- **The black-body curve itself.** Neither the measurements of Lummer and Pringsheim or Rubens and
  Kurlbaum nor the COBE spectrum is on this machine as numbers. Planck's book prints the constants, not
  the curves. With a measured spectrum, the Rayleigh-Jeans row and the Wien row would each fail on their
  own side of the peak; here Rayleigh-Jeans is out of scope.
- **Joule's mechanical equivalent of heat, Boyle's table, Regnault's gases.** None of the uploaded books
  prints the tables.
- **Three worked comparisons in Planck's *Treatise on Thermodynamics*** (on this machine, typeset) were
  found in the first pass and built in the second (the three `hist-*` evals above, none of them counted);
  the first pass described them so: Mayer's mechanical equivalent of heat from the specific heat of air and
  the velocity of sound (§§ 87-89) against Joule's (§ 61); the latent heat of steam at 100 °C from
  Regnault's vapour-pressure slope and Wüllner's volume (§ 175: 535 against 536 cal, which the existing
  observable `phase.coexistence_slope` could take as it stands); the specific heat of steam from the
  second law (§ 181: 0.47 against 0.48).

## Known weaknesses of the pack

- See each eval's README. Entries below are added by the eval's author.
- Two counted evals (radiation constants, Brownian movement), each with one case; four more are shown and
  not counted. The pack is a preview until it has three counted evals that ask three different things. The
  ion-diffusion eval has printed replicates but asks the relation the Brownian eval counts (drift over
  diffusion is charge over kT), and in both the status quo returns the electrolytic input unchanged; it was
  built as counted and set to shown on the reviewer's finding. The second pass looked for a third different
  question with the source's own error (a Clapeyron slope with a stated calorie, a specific heat with a
  stated error, a Stefan-Boltzmann measurement beyond the two that the radiation eval already uses) in
  `~/Uploads/19_*`, `13_*` and `21_*` and found none: Planck's *Treatise* quotes single rounded numbers,
  no table of Joule's, Regnault's or Rowland's runs is on this machine, and Planck's *Heat Radiation* prints
  only the constants already used.
- Both counted evals are `selected` for the status quo. The radiation eval is failed by `wien-radiation-law`;
  no row with another number answers the Brownian eval (the one rival formula of its day, Smoluchowski's, is
  not printed in any book on this machine, and a thermodynamics without molecules has no number to give).
  Of the shown evals, the steam evals are answered by the status quo's thermodynamics (the part
  `thermodynamics` takes them when the lead runs its sync), by the two steam-table libraries (latent heat)
  and by `vapour-as-perfect-gas` (specific heat). The second pass looked for a third in
  the uploaded books and found none: Planck's *Treatise on Thermodynamics* quotes single rounded numbers
  without errors, and no table of Joule's, Regnault's or Rowland's runs is on this machine.
