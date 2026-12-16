# thermal/hist-steam-specific-heat

**What is asked.** For water boiling at 100 °C these are measured: the heat of vaporization and its change
with temperature, the specific heat of the liquid, the volumes of steam and water, and their thermal
expansions. What is the specific heat of steam at constant pressure?

**Why it is in the pack.** It is a prediction of the second law that joins five kinds of measurement and was
not known to hold before it was derived: Planck calls it "a test of the second law, since all the quantities
in it may be observed independently of one another" (§ 180).

**Data.** Planck's worked example in the *Treatise on Thermodynamics*, § 181. One case. Typed numbers in
`data/hist2-planck-thermodynamics/`, checked against the source. The numbers are Planck's quotations of
Regnault and Hirn.

**Era.** Electric (1800 to 1895).

## What is input, what is predicted, what is measured

| | quantity | from |
|---|---|---|
| input | temperature, 373 K | Planck's 273 + 100 |
| input | heat of vaporization 536 cal/g, changing by −0.708 cal/g per degree | Regnault |
| input | specific heat of water at 100 °C, 1.03 | calorimetry |
| input | steam volume 1654.2 cm³/g (mean of Wüllner 1658 and Hirn 1650.4), water 1.0 | weighing |
| input | expansion of steam (1740 − 1650.4)/18.5 = 4.843 cm³/g per degree; of water 0.001 | Hirn |
| predicted | specific heat of steam | the theory |
| measured | 0.48 cal/g per degree | Regnault's direct calorimetry of steam |

## Error model (written before any theory was run)

- Steam volume: mean of the two printed determinations, half their difference as its error.
- Every other printed number: rounding of its last printed digit, uniform over one step (step/√12).
  Hirn's "1740" is read as printed to the ten, which is the cautious reading.
- Carried to the specific heat with the coefficients of the relation under test (written out in `build.py`),
  in quadrature with the rounding of the target. Total 0.051 cal/g per degree, of which 0.051 is the one
  number 1740.

**Shown, not counted.** The error is not from replicates or a stated error: it is our reading of how many
digits of one number are significant. Read to the unit it would be 0.008.

## Results (2026-12-15)

The status quo computes Planck's equation (115) from the inputs: 0.455 cal/g per degree against 0.48 ± 0.051,
0.5 standard deviations, PASS. With Hirn's steam volume alone (Planck's choice) it is 0.459. Had "1740" been
read to the unit, the error would be 0.008 and the distance 3 standard deviations: the verdict would hang on
that reading, which is why the eval is not counted.

The row `vapour-as-perfect-gas` (added after the reviewer asked that something other than the status quo
answer these evals) gives Planck's shortcut of § 182, 1.03 − 0.708 = 0.322: TENSION, 3.8 standard deviations
on the logarithmic scale of the prior (3.1 on a linear scale).

## Who is favoured by its existing

Thermodynamics and the status quo. The author knew the outcome (0.47 against 0.48 is printed in the book).
The book also prints what the perfect-gas shortcut gives, 0.32, "a value considerably too small" (§ 182);
that is an approximation inside the same theory, not a rival. It was made a row, `vapour-as-perfect-gas`,
so that the eval is answered by a second number from the same book.

## Known weaknesses

- With one number known to 10 % and a prior of four decades, a blind draw from the prior is within three
  standard deviations about 7 % of the time (ln(0.633/0.327)/ln 10⁴); in the first run of all rows the noise
  row drew such a number (2.3 σ). Another reason the eval is not counted.

- One case. With an error of 10 % it excludes little: the perfect-gas shortcut (0.32) is 3.1 standard
  deviations away.
- Planck's printed arithmetic and his printed inputs differ in the second decimal: he prints −0.56 for the
  difference of the specific heats, his inputs give −0.571. The eval uses the inputs.
- The target is a mean "for temperatures somewhat higher than 100 °C"; the question is asked at 100 °C.
- The expansion of steam is a difference quotient over 18.5 degrees used as a derivative.
