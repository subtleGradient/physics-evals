# devices/hist-cyclotron-resonance

**What is asked.** Ions of given charge-to-mass ratio circle in a magnetic field and are accelerated by an
oscillating voltage only when it keeps step with them. Given the field at which ions reach the collector,
what is the wave length of the oscillator?

**Data.** Lawrence's patent (U.S. 1,948,384, filed 1932): with an oscillator of 37½ m wave length,
collector currents appeared "in two very restricted regions only, that of 5250 and 10,500 gauss", for
protons and for hydrogen molecule ions. Two cases. The charge-to-mass ratios are those the patent lists.
Typed in `data/hist-lawrence-cyclotron-patent/numbers.yaml`, read against the page image.

**Era.** Nuclear (1930 to 1975): the first cyclotron.

## Error model (written before any theory was run)

The patent prints no errors. The wave length is taken as rounded to half a metre and the fields to 50 and
100 gauss; each is given a uniform rounding error. Total 0.5 % on the wave length. **Not counted**: the
error model is ours, and the patent says itself that the fields "are those calculated from the theory".

## What the theories say

- **The status quo:** λ = 2π c² / ((e/m) B), from the Lorentz force; the revolution frequency of a slow
  ion does not depend on its speed.
- Any row with the Lorentz force and Newton's mechanics would say the same; none of the historical rows
  here has ions in a magnetic field except `indivisible-atom`, which was not given this observable.

## Who is favoured by this eval existing

Nobody is disfavoured: it is a consistency check of a patent's three numbers. It is in the pack to show
what a patent can and cannot supply (see the pack README).

## Known weaknesses

- Two numbers, no errors, and the source does not separate what was observed from what was calculated.
