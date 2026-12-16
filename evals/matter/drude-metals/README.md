# matter/drude-metals

**A preview: shown, not counted** (compiled tables without published errors).

## What is asked

For ten metals (Al, Au, Cu, Fe, Mo, Ni, Pb, Ta, Ti, W) the eval gives the tabulated n and k at every
wavelength from 20 µm outwards, the far infrared, and asks for n and k at the shorter tabulated
wavelengths, in three bands scored as separate cases: 5 to 20 µm, 1.5 to 5 µm, and 0.5 to 1.5 µm.

The far infrared is where a metal responds to light much as it does to a battery: the given points fix
how well it conducts and how quickly its current decays.  The question is how far towards the visible
that knowledge carries.

## Design and error model, fixed before any theory was run

- Given: all tabulated points with λ ≥ 20 µm (13 to 17 per metal).  Targets: the rest, in three bands.
- Error: 5 % of the modulus √(n² + k²) for n and for k, uncorrelated.  Ours; the database has none.
- Verdict: χ² per degree of freedom, PASS to 2, TENSION to 4, FAIL beyond.

The eval first planned by the lead gave the electron density and the steady-current conductivity of each
metal instead of far-infrared points.  Those are handbook numbers, no handbook is on this machine, and
nothing is typed from memory here; the far-infrared n and k carry the same two pieces of information.

## Who is favoured by this eval existing

The free-electron model where it is known to work and nobody where it is known to fail.  The author knew
the textbook outcome when writing the eval, so the row `drude-free-electron` is named under
`selected_for`.  No live rival is separated from another.

## Results (2026-12-15)

The eval and its error model were committed before any theory existed (commit `9f067c7`).

| theory | verdict | χ²/dof (harness, in log) | closeness |
|---|---|---|---|
| drude-free-electron (historical) | FAIL | 338 | 60 % |
| status-quo | out of scope | | | 
| every other theory in the repository | out of scope | | |

The status quo abstains because the answer needs the band structure of each metal, which it could compute
and this repository does not.

Where the free-electron model works (harness χ² per number, case by case; 2 or less is a pass):

| metal | 5 to 20 µm | 1.5 to 5 µm | 0.5 to 1.5 µm | median predicted/tabulated n, k in the near infrared |
|---|---|---|---|---|
| Au | 0.9 | 0.8 | 0.8 | 0.70, 0.94 |
| Pb | 0.2 | 1.0 | 54 | 0.76, 0.99 |
| Mo | 0.1 | 5.5 | 790 | 0.54, 1.06 |
| Al | 1.5 | 3.7 | 52 | 0.41, 0.92 |
| Cu | 5.2 | 7.5 | 150 | 0.15, 0.87 |
| Ta | 4.5 | 10 | 87 | 1.33, 1.25 |
| W | 5.1 | 44 | 1800 | 0.21, 0.94 |
| Ti | 6.1 | 1100 | 2200 | 0.04, 1.21 |
| Ni | 22 | 290 | 940 | 0.05, 0.83 |
| Fe | 30 | 480 | 1800 | 0.04, 0.87 |

What this says:

- **The extinction coefficient carries over; the refractive index does not.**  In the near infrared the
  predicted k is within 25 % of the table for all ten metals (it is fixed by the plasma frequency, which
  the far infrared determines well).  The predicted n is too small for nine of the ten (tantalum's is 1.3 times
  too large), by a factor of 1.4 for gold and of 20 to 25 for iron, nickel and titanium.  n measures the absorption, and a real metal absorbs more towards the
  visible than free electrons with one collision rate do: the collision rate rises with frequency and
  interband transitions set in.
- **Gold passes in all three bands** down to 0.67 µm, where its table ends, just short of the interband
  edge that gives it its colour.  Lead, molybdenum and aluminium pass in the mid infrared, lead also in the near infrared.
- **The iron-group metals fail everywhere**, already between 5 and 20 µm.
- Under half the error (2.5 % of the modulus) and twice it (10 %) the overall verdict is the same, FAIL
  (`diagnostics.py`, linear χ²: 12, 80 and 224 per number in the three bands at 2.5 %; 0.8, 5 and 14 at
  10 %).  At 10 % the mid-infrared band as a whole would pass.  The case-by-case picture above moves by
  about one row.

What is honest to claim: the far-infrared response of a metal predicts its mid-infrared k, and for the
best free-electron metals its n; it does not predict the approach to the visible.  What is not: that this
tests Drude's theory as Drude meant it.  His programme predicts the two numbers from the electron density
and the resistivity; here they are read off the optical data themselves.

## Known weaknesses

- Compiled tables, not one experiment per metal; no published errors; part of each table may come from a
  Kramers-Kronig analysis of reflectance (which does not help or hurt a free-electron extrapolation).
- The given points and the targets come from one table, so a common calibration error cancels and the
  test is of shape only.
- The harness scores n in log; n is far smaller than k for a good conductor and worst determined.

## Data wish list

- Resistivities and electron densities of these metals from a handbook, so that the free-electron model
  predicts instead of being calibrated on the far infrared.
- One laboratory's infrared ellipsometry of single-crystal or template-stripped films with stated errors
  (the database has Olmon et al. 2012 for gold and Yang et al. 2015 for silver, without the errors).
- A band-structure calculation of the interband part, so that the status quo can answer.
