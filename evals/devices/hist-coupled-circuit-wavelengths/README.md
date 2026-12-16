# devices/hist-coupled-circuit-wavelengths

**What is asked.** Two condenser circuits, each with its own wave length, are coupled through the mutual
inductance of their coils. The inductances are known from a bridge. What two wave lengths does the pair emit?

**Data.** Table XIII of G. W. Pierce, *Principles of Wireless Telegraphy* (1910): eleven settings of the
primary coil (50 down to 3 turns), the secondary fixed. For each: L₁ and M on a Rayleigh bridge, the wave
length of the primary alone, and the two observed wave lengths of the coupled system; L₂ and the wave
length of the secondary alone (1060 m) are common. 21 scored numbers. Pierce's own calculated values are
typed for comparison and not used. Typed in `data/hist-pierce-wireless/tables.yaml`, read against the
page image.

**Era.** Electric: coupled tuned circuits, the heart of the transmitters of Braun and Marconi.

## Error model (written before any theory was run)

- A reading of the wave meter is taken as good to 0.5 %: Pierce states ± 1 % for a capacity found with the
  same meter (Table XII), and a capacity goes as the square of a wave length.
- Each target is one reading. The theory is also given two readings (the uncoupled wave lengths), and its
  answer is homogeneous of degree one in them, so they add at most 0.5 % in quadrature. Each target gets
  0.71 %.
- The errors of the three bridge inductances are not printed and are **not included**.
- The observed shorter wave at 40 turns (printed 465 between 685 and 660) is dropped as a misprint.

**Not counted**, because the error model lacks the bridge term and the verdict turns on it.

## What the theories say

- **The status quo (ideal lumped circuits):** the two normal modes of two LC circuits with mutual
  inductance. No resistance, no spark, no capacity between the coils.
- No other row has a theory of circuits; out of scope.

## What to expect, and what it means

Pierce prints his calculated values next to the observed ones and calls the agreement "satisfactory". By
the error model above it is not: the observed shorter wave is below the formula by 1 to 5 % in most rows,
and by 9 % the other way at the weakest coupling. An error of 2 to 3 % in the measured mutual inductance,
or a few per cent of stray inductance in the leads, would account for it; neither is documented. The eval
is shown as what it is: the textbook formula against a real pair of coils of 1907, agreeing to a few per
cent and failing at the precision of the wave meter.

## Who is favoured by this eval existing

Nobody in particular. It was added knowing that the ideal formula is a few per cent off (cell `selected`).

## Known weaknesses

- The error model is incomplete (above). With 3 % on every number the formula would pass.
- All settings share one secondary circuit; a single error there moves every row.
- One laboratory, one pair of coils.
