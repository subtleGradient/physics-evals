# thermal/hist-ion-diffusion-charge

**What is asked.** Ions in a gas drift in a field and diffuse. Drift velocity per unit field, times the gas
pressure, over the coefficient of diffusion, is a charge per unit volume. Given the corresponding charge in
electrolysis, what is it?

**Why it is in the pack.** It is the kinetic theory of gases applied to a dilute gas of ions: if the ions
press like a gas at the temperature of their surroundings, the combination is the number of molecules per
cubic centimetre times the charge of an ion. Townsend's result of 1899-1900 was that this is the
electrolytic number: gaseous ions carry the charge of the hydrogen ion.

**Data.** J. J. Thomson, *Conduction of Electricity through Gases* (2nd edition, 1906), Art. 39, p. 77:
Table I (air 1.35, oxygen 1.25, carbonic acid 1.30, hydrogen 1.00, all × 10¹⁰ electrostatic units per cubic
centimetre; Rutherford's velocities) and Table II (Zeleny's velocities; positive and negative ions in moist
and dry gas, sixteen values from 0.87 to 1.63), with the electrolytic N E = 1.22 × 10¹⁰ printed below them.
One case. Read on the page image of the scan (the OCR text of these tables is not to be trusted); see
`data/hist2-thomson-gases/PROVENANCE.md`.

**Era.** Einstein's (1895 to 1930).

## What is input, what is predicted, what is measured

| | quantity | from |
|---|---|---|
| input | N E = 1.22 × 10¹⁰ esu per cm³ | electrolysis of acidulated water (1.23 cm³ of hydrogen per electromagnetic unit) |
| predicted | u P / D for gaseous ions | the theory |
| measured | 1.247 × 10¹⁰ (gas means: air 1.338, oxygen 1.370, carbonic acid 1.020, hydrogen 1.260) | drift and diffusion of ions made by Röntgen rays |

## Error model (written before any theory was run)

The five values of one gas share Townsend's diffusion measurements, so the four gases are taken as the
independent replicates. Target: the mean of the four gas means. Error: their standard deviation divided by
√4, 6.3 %. (If all twenty values were independent it would be 3.7 %.) The electrolytic value is exact.

**Shown, not counted.** The error comes from the replicates printed in the source, and the first commit
called the eval counted. The independent reviewer pointed out what that did to the pack: it was the third
counted thermal eval, two of the three asked one relation (this and `hist-brownian-charge-per-mol`), and in
both the status quo's answer is its single input returned unchanged. Ruling: one relation is counted once;
the Brownian eval, the sharper of the two, stays counted, and this one is shown.

## Results (2026-12-15, first run)

The status quo answers with the input, 1.22 × 10¹⁰, against 1.247 × 10¹⁰ ± 0.079 × 10¹⁰: 0.3 standard
deviations below, PASS (0.5 if the twenty values were taken as independent). Every other row is out of scope.

## Who is favoured by its existing

The kinetic theory with atoms of charge, and so the status quo. The author knew the outcome (Thomson prints
"the mean of all the values ... is 1.24 × 10¹⁰" beside 1.22): `selected_for: [status-quo]`. No row gives
another number.

## Known weaknesses

- One case, and the status quo's answer **is** the input: a theory that returns the input unchanged passes,
  and the eval cannot tell a derivation from the assertion.
- **It is the same relation as `thermal/hist-brownian-charge-per-mol`** (drift over diffusion equals charge
  over kT), tested on other objects (molecular ions, not drops) by other people with other apparatus. That is
  why this eval is not counted. The two are kept as separate evals because the measurements share nothing;
  the board should not be read as two independent confirmations of two laws.
- The spread is large and not understood: carbonic acid gives 1.30 in Table I and 0.87 to 1.01 in Table II.
  Thomson says the variations are larger than the accuracy of the experiments would suggest. Treating the
  spread between gases as random error is a choice; a real dependence on the gas would be hidden by it.
- One number known to 6.3 % against a prior of four decades: a blind draw lands within three errors about
  4 % of the time and within five about 7 % (in one run of all rows the noise row drew a TENSION at 4.2 σ).
- Second-hand quotients; the diffusion coefficients and velocities themselves were not typed.
- The assumption that ions press like a perfect gas is on the side of the data.
