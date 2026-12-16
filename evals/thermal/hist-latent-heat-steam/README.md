# thermal/hist-latent-heat-steam

**What is asked.** Water boils at 100 °C. A gram takes a measured heat to evaporate and its volume grows by a
measured amount. By how much does the pressure of saturated steam rise per degree? The existing observable
`phase.coexistence_slope` is reused as it stands, so every theory that answers
`matter/water-clausius-clapeyron` answers this with no new code.

**Why it is in the pack.** The heat is measured with a calorimeter in calories; the slope is a pressure. The
two meet only through the mechanical equivalent of heat and the second law. A theory in which heat is not a
form of energy has no number to turn 536 calories into a pressure.

**Data.** Planck's worked example in the *Treatise on Thermodynamics*, § 175, with the second steam volume
that he prints in § 181. One case. Typed numbers in `data/hist2-planck-thermodynamics/`, checked against the
source by its `check_typed_numbers.py`. The numbers are Planck's quotations of Regnault, Wüllner, Hirn and
Joule; the memoirs themselves are not on this machine.

**Era.** Electric (1800 to 1895): Clapeyron, Clausius, Regnault, Joule.

## What is input, what is predicted, what is measured

| | quantity | from |
|---|---|---|
| input | temperature, 373 K | Planck's 273 + 100 |
| input | heat of vaporization, 536 cal/g × 419 × 10⁵ erg/cal = 2.2458 × 10⁶ J/kg | Regnault's calorimeter; Joule's friction experiments |
| input | volume change, 1654.2 − 1 cm³/g (mean of Wüllner's 1658 and Hirn's 1650.4) | weighing steam |
| predicted | dp/dT | the theory |
| measured | 27.2 mm of mercury per degree = 3627.8 Pa/K | Regnault's manometer |

Planck computes the other way round: the heat from the slope, 535 against Regnault's 536 calories.

## Error model (written before any theory was run)

- The volume of saturated steam is printed twice, from two experimenters: the mean, with half their difference
  as its error (0.23 %). This is the rule of `thermal/radiation-constants-to-electron-charge`.
- Every other printed number carries the rounding of its last printed digit, uniform over one step
  (step/√12): the slope 0.11 %, the heat 0.05 %, Joule's equivalent 0.07 %, the temperature 0.08 %.
- In quadrature on the slope, each with the first power: 0.28 %, 10 Pa/K.

The eval is counted: the largest term comes from two determinations printed in the source, the rest from the
printed digits, by a rule fixed beforehand.

## Who is favoured by its existing

Thermodynamics, and so the status quo and every row that contains it. The author knew the outcome (535 against
536 is printed in the book): `selected_for: [status-quo]`. Nothing on this board gives another number for this
question; a theory without the equivalence of heat and work is out of scope, which is the historical
position of the caloric theory before Clausius (Clapeyron's form of the relation had an unknown function of
temperature where Clausius has 1/T).

## Known weaknesses

- One case, one substance, one temperature.
- **Which calorie.** Planck converts with 419 × 10⁵ erg (the laboratory calorie on the gas thermometer). The
  book also prints 422 × 10⁵ for the zero calorie and does not say in which Regnault's 536 is given. With
  422 the prediction would rise by 0.7 %, 2.6 times the error used. The choice is the source's, and it is the
  largest uncertainty that the error model leaves out.
- The inputs are second-hand: Planck's round quotations, not the experimenters' tables.
- The error of the steam volume rests on two values; half a difference of two is a rough estimate of a
  standard deviation.
- The input errors are carried with the exponents of the relation under test.
