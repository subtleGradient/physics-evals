# thermal/hist-mechanical-equivalent

**What is asked.** Air has a specific heat at constant pressure measured with a calorimeter, a molecular
weight, and a velocity of sound at 0 °C; the gas constant is known in mechanical units. How much work is one
calorie worth? This is Robert Mayer's method of 1842, with the ratio of the specific heats taken from the
sound. The answer is compared with Joule's, who measured the same thing by letting weights fall and stirring
water.

**Data.** Planck's *Treatise on Thermodynamics*: § 61 (Joule: 423.55 m per gram-calorie, reduced to
419 × 10⁵ erg for the laboratory calorie on the gas thermometer), § 84 (gas constant 826 × 10⁵), § 87 (air:
specific heat 0.2375, molecular weight 28.8), § 89 (sound in air at 0 °C: 33280 cm/s; "This method of
evaluating the mechanical equivalent of heat was first proposed by Robert Meyer in 1842"). One case. Typed
numbers in `data/hist2-planck-thermodynamics/`, checked against the source.

**Era.** Electric (1800 to 1895).

## What is input, what is predicted, what is measured

| | quantity | from |
|---|---|---|
| input | specific heat of air at constant pressure, 0.2375 cal/g per degree | Regnault's calorimetry |
| input | molecular weight of air 28.8; gas constant 826 × 10⁵ erg per degree per mol | densities of gases |
| input | velocity of sound in air at 0 °C (273 K), 33280 cm/s | acoustics |
| predicted | erg per calorie | the theory |
| measured | 419 × 10⁵ erg | Joule's friction experiments |

Planck does not print Mayer's number. He prints the ratio of specific heats of air from Joule's equivalent
(1.41) and from the sound (1.41) and says that they agree. This eval asks for the equivalent itself, which is
the same comparison seen through a lever: the answer goes as the velocity of sound to the power 4.9.

## Error model (written before any theory was run)

The book prints no error and no second determination for any number used. Every printed number therefore
carries only the rounding of its last printed digit, uniform over one step (step/√12; 33280 is read as
printed to the ten), carried with the exponents written out in `build.py`: 0.45 % in all, 1.9 × 10⁵ erg.

**Shown, not counted.** That error is a floor. It leaves out the uncertainty of Regnault's calorimetry and of
the velocity of sound, which the book does not give. A verdict under it says whether the printed numbers are
consistent to their last digit, not whether thermodynamics is right. The rule was not loosened to make the
status quo pass; see the results below when they are added.

## Results (2026-12-15)

The status quo (perfect gas, adiabatic sound, first law) gives a ratio of specific heats of 1.4145 from the
sound and 412.1 × 10⁵ erg per calorie, against Joule's 419 × 10⁵ ± 1.9 × 10⁵: 1.7 % low, 3.6 standard
deviations of the rounding-only error, TENSION. The ratio that Joule's equivalent and the calorimetry give
is 1.4045; the two agree to the two decimals Planck prints and differ by 0.7 % beyond them, and the lever
arm of 2.4 turns that into 1.7 %. An error of half a per cent in the velocity of sound, or of one per cent in
the specific heat of air, would account for it; the book gives neither. The verdict is left as it fell and
the eval is not counted.

## Who is favoured by its existing

Nobody clearly. It is the historical argument for the first law, added by someone who knew that Planck calls
the agreement a confirmation; but with a rounding-only error the status quo may well fail it, and that is
left as it falls.

## Known weaknesses

- One case, not counted, with an error model that is known to be too small.
- Which calorie: the laboratory calorie is taken, as Planck does; the zero calorie would move the target by
  0.7 %.
- Air is not a perfect gas and not a single substance; 28.8 is an apparent molecular weight.
