# matter/water-clausius-clapeyron

**Not counted** (`counts: false`): shown on the board, not summed into any total. The reason is in
"What this eval cannot do" below.

**Question.** A liquid and its vapour coexist at temperature T. Vaporizing one kilogram takes the heat L
and increases the volume by Δv, both measured. By how much does the coexistence pressure rise per kelvin?

    vapour_pressure_slope_pa_k = dp/dT on the coexistence line

**Why it is here.** The Clausius-Clapeyron relation dp/dT = L/(T Δv) follows from the first and second
laws with no constant and no model of the substance. It is the simplest quantitative statement of
thermodynamics about real matter, and nothing else in the suite asks for it.

## Data

The NIST Chemistry WebBook table of water on its saturation line, 273.16 K to 646.16 K in steps of
1 K, five significant figures ([provenance](../../../data/nist-webbook-water/PROVENANCE.md)).

- **Cases:** every tenth row from 278.16 K to 638.16 K, 37 in all. The 12 above 523 K are the holdout.
- **Inputs:** T, L = h(vapour) − h(liquid) and Δv = v(vapour) − v(liquid), from the row at T.
- **Target:** p times the five-point central derivative of ln p over T − 2 K … T + 2 K. The stencils
  of neighbouring cases do not overlap. The slope runs from 61 Pa/K to 237 kPa/K.
- **Off-grid questions** (asked, not scored): four made-up triples, among them one with a negative
  volume change (a solid that contracts on melting), where the slope must be negative.

## Error model (ours; fixed before any theory was run)

Each printed number is taken to be off by a uniform rounding error of one unit of its fifth figure
divided by √12. The error of a case is the quadrature sum of

1. that rounding carried through the stencil (the largest term, 6 × 10⁻⁵ to 1 × 10⁻³ of the slope; it
   jumps where the pressure column gains a digit before the decimal point),
2. a truncation bound: the distance between the five-point and the three-point derivative,
3. the rounding of the inputs L and Δv, because a correct theory inherits the error of what it is given.

The total is 7 × 10⁻⁵ to 2 × 10⁻³ of the slope. Because the errors are ours, the verdict is a band in
χ²/dof (PASS up to 2). The code is in [../_shared.py](../_shared.py).

## What this eval cannot do

The table is computed from one Helmholtz free energy (IAPWS-95) fitted to the measurements of many
laboratories, and its saturation line is found by equating the Gibbs energies of the two phases. The
Clausius-Clapeyron relation therefore holds in the table by construction, to the last printed figure.
The eval can show that a theory lacks this piece of thermodynamics, or has it wrong. It cannot show
thermodynamics wrong. That is why it is not counted.

It would become a real test with raw measurements in place of the table: vapour pressures measured
on one apparatus and latent heats measured calorimetrically on another (for water, the NBS
measurements of Osborne, Stimson and Ginnings from the 1930s are the classic pair), with their
published uncertainties. None of these is on this machine.

## Scores (2026-12-15)

| theory | verdict | why |
|---|---|---|
| status-quo | PASS, χ²/dof 0.94 (holdout included) | L/(T Δv) |
| thermodynamics | the same, borrowed from the status quo | |
| every other theory | out of scope | no thermodynamics |

A χ²/dof near one says the rounding model is about the right size; it is not evidence for
thermodynamics, for the reason above.

## Known weaknesses

- Not a test against nature (above).
- No rival theory in the repository answers it. The ideal-gas shortcut dp/dT = L p/(R T²) cannot be
  asked, because the pressure is deliberately not an input.
- One substance. The identity does not care, but a theory with a wrong answer might be wrong
  differently elsewhere.
