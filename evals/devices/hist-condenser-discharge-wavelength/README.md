# devices/hist-condenser-discharge-wavelength

**What is asked.** A condenser discharges across a spark gap through a coil of known inductance; the coil
is changed eight times. What is the wave length of the oscillation each time, up to a common factor?

**Data.** Table XII of G. W. Pierce, *Principles of Wireless Telegraphy* (1910): Leyden jar No. 45,
inductances from 3.10 to 16.1 × 10⁻⁵ henry (bridge), wave lengths from 690 to 1560 m (wave meter).
Typed in `data/hist-pierce-wireless/tables.yaml`, read against the page image.

**Era.** Electric: Kelvin's formula for the oscillating discharge (1853), the basis of tuning.

## Error model (written before any theory was run)

Pierce computes the capacity of the jar from each row by the formula and prints "Mean, .00428 × 10⁻⁶ ± 1
per cent". The capacity goes as the square of the wave length, so each wave length gets 0.5 %. The capacity
is not given to the theories; one common factor is free. Eight numbers, seven degrees of freedom.

**Not counted** (`counts: false`, since the review of session 3; audit-3, batch 2, item 4). The error is the
author's own, but it is the scatter of these eight rows about the formula under test, so the pass could not
have failed: a formula that fitted worse would have been given a larger error by the same procedure. The eval
is shown as history and does not enter the means. The error model, the targets and the verdicts are unchanged.

## What the theories say

- **The status quo (circuit theory, the quasi-static limit of Maxwell's equations):** wave length
  proportional to the square root of the inductance.
- No other row has a theory of a condenser circuit; they are out of scope.

## Who is favoured by this eval existing

Circuit theory. The table was printed as an application of the formula, and the error used is the scatter
about that formula. A law with another exponent would fail (an exponent 0.45 instead of 0.5 would be off
by 8 % across the table), but nobody holds one.

## Known weaknesses

- The absolute formula, λ = 2π c √(LC), is not tested: the capacity was never measured independently.
- The computed capacities fall by 3 % from the first row to the last. The square-root law is good to about
  1.5 % over a factor five in inductance; the residual trend is real (leads, the spark, the coil's own
  capacity) and inside the author's stated error only because that error is generous.
- One jar, one afternoon, eight numbers.
