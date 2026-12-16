# thermal/radiation-constants-to-electron-charge

**What is asked.** Two numbers are measured on the radiation of a black cavity: the total power per unit
area over the fourth power of the temperature, and the wavelength of the peak of the spectrum times the
temperature. The gas constant and the Faraday constant are known. What is the charge of the electron?

This is a question that needs two sectors in one calculation: the theory of heat radiation and the atomic
theory of matter and electricity. It is Planck's own argument of 1900 that his constants were real.

**Data.** Inputs as printed in Planck's *Theory of Heat Radiation* (2nd edition, 1913): the total
radiation by Kurlbaum (as corrected in 1912) and by Westphal (1912), the displacement constant by Lummer
and Pringsheim (0.294 cm K) and by Paschen (0.292), the gas constant and the Faraday constant as Planck
uses them. Target as printed in Millikan's *The Electron* (1924): e = (4.774 ± 0.005) × 10⁻¹⁰
electrostatic units, from the oil drops. One case. Typed numbers in `data/hist-planck-heat-radiation/`
and `data/hist-millikan-electron/`, each checked against its source.

**Era.** Einstein's (1895 to 1930): the measurement is of 1898 to 1913, the physics it decides is the
quantum theory of radiation of 1900.

## What is input, what is predicted, what is measured

| | quantity | from |
|---|---|---|
| input | Stefan-Boltzmann constant, 5.485 × 10⁻⁵ erg cm⁻² s⁻¹ K⁻⁴ (mean of 5.43 and 5.54) | bolometers in front of black cavities |
| input | displacement constant, 0.293 cm K (mean of 0.294 and 0.292) | spectrobolometers |
| input | gas constant, 831 × 10⁵ erg K⁻¹ mol⁻¹ | gases |
| input | Faraday constant, 9654 electromagnetic units per gram-equivalent | electrolysis |
| predicted | the elementary charge | the theory's radiation law |
| measured | 4.774 × 10⁻¹⁰ esu | charged oil drops in air |

Nothing on the input side counts or isolates a charge, and the oil drops use none of the inputs.

## Error model (written before any theory was run)

- Each radiation constant is the mean of the two experiments that Planck prints, and its error is half
  their difference: 1.0 % for the total radiation, 0.34 % for the displacement constant.
- The charge goes as the first power of the first and the cube of the second (by dimensions, for any
  radiation law with two constants like Planck's), so the inputs contribute 1.0 % and 1.0 %.
- Millikan's own error, 0.1 %, is added in quadrature. Total 1.4 %.

The eval is counted: every error comes from replicates or errors printed in the sources.

## What the theories say

- **Planck's law** (the status quo): k = 15 σ' (β b)³ / (8 π⁵) with σ' = 4σ/c and β = 4.9651, then
  e = F k / R. The speed of light cancels when the charge is asked for in electrostatic units.
- **Wien's law read as a gas of independent quanta** (row `wien-radiation-law`, Einstein's reading of
  1905): the same two measurements give a Boltzmann constant 10.5 % larger, because the spectrum has a
  different area and a different peak for the same constants.
- **Equipartition** (row `rayleigh-jeans`): the total radiation is infinite and the spectrum has no
  maximum; neither input exists in the theory. Out of scope, with that reason.
- Theories with no thermal radiation or no atoms are out of scope.

## Verdicts, under the error model above and under a wider error for the total radiation

The error model above is the one that is scored. The second and third columns are not scored; they show how
much of the verdict on Wien's law hangs on the 1.0 % given to the Stefan-Boltzmann constant (see Known
weaknesses), computed with the same scoring code and the same rule (PASS to 3 standard deviations, TENSION
to 5, FAIL beyond).

| error given to the Stefan-Boltzmann constant | 1.0 % (scored: half the difference of the two printed experiments) | 3 % | 5 % |
|---|---|---|---|
| total error of the comparison | 1.4 % | 3.2 % | 5.1 % |
| status-quo (Planck's law), 0.7 % above Millikan | PASS, 0.5 σ | PASS, 0.2 σ | PASS, 0.1 σ |
| wien-radiation-law, 11.3 % above Millikan (10.5 % above Planck's) | **FAIL, 7.5 σ** | TENSION, 3.4 σ | PASS, 2.1 σ |

Wien's law fails for any error of the Stefan-Boltzmann constant up to 1.9 %, is in tension from 1.9 % to
3.4 %, and is not told from Planck's law by this eval above that.

## Who is favoured by this eval existing

Quantum theory. The eval was added by someone who knew that Planck's number comes out right and Wien's
does not (cells marked `selected`). In 1900 it could have failed, and for some years it looked as if it
had: Planck's preface recalls that his 4.69 × 10⁻¹⁰ stood against J. J. Thomson's 6.5 × 10⁻¹⁰, "quite
generally regarded as the most reliable value", 38 % higher.

## Known weaknesses

- One case.
- The error of the Stefan-Boltzmann constant is understated. Planck says that six other measurements of
  the time were "in some cases very divergent" and prints none of them. If its error were 3 % instead of
  1 %, Wien's law would be in tension (3.4 σ) instead of failing (7.5 σ); at 5 % the total would be 5.1 %
  and Wien's law, 11.3 % above the oil drops, would be 2.1 σ off, which the rule of this eval passes (the
  table under "Verdicts" above; an earlier version of this paragraph said "5.2 %" and "in tension" for the
  5 % case, which was loose). The verdict on Wien's law therefore rests on the two Berlin experiments
  being as good as they agree.
- Millikan's value is itself low by about 0.6 % by today's knowledge (from memory, unchecked), inside the
  error used.
- The target and the question are in the CGS units of the sources.
- **A blind draw from the prior is not a FAIL about one time in 63.** In detail: one number with an error of
  1.4 per cent on a logarithmic prior four decades wide, so 1.6 per cent of the prior is PASS or TENSION and
  0.9 per cent is PASS (computed from the window and checked with 20 000 draws through the scoring code; the
  independent reviewer's Monte Carlo gave 1.9 per cent for not-FAIL). The prior was not widened to hide
  this. A PASS on this eval alone is weak evidence.
