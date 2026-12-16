# matter/kramers-kronig

**A preview: shown, not counted** (no published errors on this machine; see "Why it is not counted").

## What is asked

A material absorbs light and bends it.  Both are described by one complex refractive index n + ik: k, the
extinction coefficient, says how fast a wave dies away inside the material, and n says how fast its phase
travels.  For nineteen materials the eval gives k at every measured wavelength (about fifty, from the near
infrared or the red to the ultraviolet) and n at four of them, and asks for n at the other wavelengths
between the outer two anchors: 35 numbers per metal, 33 per semiconductor, 649 in all.

Nothing about the material is given except its symbol.  The question can be answered without a model of
the material by any theory in which a medium responds linearly to the field and not before the field
arrives: then n and k are tied by the Kramers-Kronig relation, and the measured k predicts the shape of n.

## The data

| family | materials | method (from memory, unchecked) | band | points |
|---|---|---|---|---|
| Johnson and Christy 1972, 1974 | Ag, Au, Cu, Ti, V, Cr, Mn, Fe, Co, Ni, Pd | reflectance and transmittance of evaporated films, inverted at each photon energy | 0.188 to 1.94 µm | 49 each |
| Aspnes and Studna 1983; Aspnes et al. 1986 (GaAs) | Si, Ge, GaP, GaAs, GaSb, InP, InAs, InSb | rotating-analyser ellipsometry of bulk crystals, inverted at each photon energy | 0.207 to 0.827 µm | 46 each |

The tables are read from the [refractiveindex.info database](../../../data/refractiveindex-info/PROVENANCE.md)
(CC0), copied unchanged.  These two families were chosen out of some nine hundred tables of n and k in the
database for one reason: the author of the eval remembers that their n and k were obtained separately at
each wavelength, with no Kramers-Kronig step.  The database does not say how a table was reduced, and many
of its wide-band tables (Hagemann, Querry, Hale and Querry's water, Rakić) are Kramers-Kronig transforms or
fitted oscillator models, for which this eval would be an identity.  **That memory is unchecked**: the
papers are not on this machine.

## Design, fixed before any theory was run

- **Anchors.** The measured points are sorted by photon energy; the anchors are the points at 10 %, 36.7 %,
  63.3 % and 90 % of the way through the list.  Four numbers let a theory fix what the absorption outside
  the band contributes inside it, which is smooth.
- **Targets.** Every other point between the outer anchors.  The tenth of the points at each end of the
  band are inputs only: the index there is dominated by absorption just outside the band.
- **Error model.** Per target, uncorrelated: 2 % of the modulus √(n² + k²), and the rounding of the printed
  n.  An inversion of photometric or polarimetric data fixes the complex index as a whole, so a relative
  error d of the instrument moves n by about d times the modulus, however small n is (the n of silver in
  the red is 0.05 with k = 4).  d is taken as 1 %; the same error sits in the target, in the k that a
  theory must use, and in the anchors; three such terms in quadrature are 1.7 %, rounded to 2 %.
- **Verdict.** χ² per degree of freedom: PASS to 2, TENSION to 4, FAIL beyond, as for every eval whose
  errors are not published.

A theory may add its own uncertainty for what its postulates leave uncomputed: here the absorption outside
the band, which causality alone cannot supply.  It may not use that to cover a disagreement inside the band.

## Why it is not counted

The targets are measurements, but their errors are not on this machine and the independence of n and k is
remembered, not read.  Under the rules of the third session an eval counts only with published errors.
What would make it count is listed at the end.

## Who is favoured by this eval existing

Every theory in which matter responds linearly and causally to light gives the same answer, so the eval
does not separate the field theories on the board from each other; most of them are out of scope only
because they have no module for the optics of media.  It separates them from a rule that ignores
absorption (Cauchy's formula of 1836, which the discovery of anomalous dispersion refuted) and from a table.
The four anchors favour any smooth interpolator on the materials whose index has no structure in the band;
the Cauchy row measures how much.

## Known weaknesses

- The error model is ours, and the verdict depends on it (sensitivity table below).
- Two laboratories, two methods; an error common to a family is not reduced by the number of materials.
- The bands are narrow (a factor of ten in wavelength for the metals, four for the semiconductors), so much
  of the index inside the band comes from absorption outside it, and the anchors carry that part.  A test
  with k measured from the far infrared to the x-rays would need no anchors; the tables of that kind in the
  database were made with the relation being tested.
- If a source did use a Kramers-Kronig step, its cases pass by construction.  A χ² far below the number of
  points for one family and not the other would be the sign; the results section reports it per family.

## Results (2026-12-15)

The eval and its error model were committed before any theory existed (commit `be21cc8`); nothing in them
was changed afterwards.

| theory | verdict | χ²/dof (harness, in log n) | closeness | notes |
|---|---|---|---|---|
| status-quo, linear-response-causality (the same code) | PASS | 0.80 | 97.9 % | states its own truncation uncertainty; with it, χ²/dof 0.41, vagueness 5 % |
| cauchy-dispersion (four-term series through the anchors, absorption ignored) | FAIL | 73 | 71 % | |
| every other theory in the repository | out of scope | | | no module for the optics of media |

`diagnostics.py` recomputes the comparison in linear n, by family, and varies the one number of the error
model.  χ² per point:

| | points | f = 1 % | **f = 2 % (the eval)** | f = 4 % | the same series with k set to zero, f = 2 % | rms residual / modulus |
|---|---|---|---|---|---|---|
| metals (Johnson and Christy) | 385 | 5.2 | **1.33** | 0.33 | 17.6 | 2.3 % |
| semiconductors (Aspnes and Studna) | 264 | 0.61 | **0.15** | 0.04 | 54.8 | 0.78 % |
| all | 649 | 3.4 | **0.85** | 0.21 | 32.7 | 1.9 % |

What this says, and what it does not:

- **The verdict hangs on our 2 %.**  At 1 % the metals would be a FAIL (5.2) and the whole a TENSION; at 4 %
  everything passes with room.  Nobody should read "PASS" here as more than: the measured n and k of these
  nineteen materials agree with causality to about 2 % of the modulus for the metal films and under 1 % for
  the crystals.
- **The absorption does the work for the semiconductors and the noble metals, not for most transition
  metals.**  With k set to zero (a smooth three-term curve through the anchors) χ² per point is 55 for the
  semiconductors, 114 for Ag and 45 for Au, against 0.15, 3.2 and 1.2 with the measured k.  For Ti, Mn, Co,
  Pd and Fe the blind curve does about as well as the relation (0.7 to 2.0 against 0.1 to 1.4): their index
  has no structure in the band, the four anchors carry the answer, and those five cases test nothing.
- **The two families differ by a factor of nine in χ².**  Either ellipsometry on crystals is that much more
  accurate than photometry on films (believable: the tables print three decimals against two), and our one
  error model is too generous for it; or the semiconductor tables were made consistent with the relation by
  their authors.  The residuals of the semiconductors (0.2 to 1.1 % of the modulus) are no larger than the
  theory's own truncation estimate (about 1 %), so this eval cannot tell the two apart.  The papers would.
- **Worst cases.**  Vanadium (χ² per point 5.0) and silver (3.2).  In silver n is 0.05 to 0.2 across the
  visible with k up to 14, so n is a small difference of large numbers for the measurement and for the
  integral alike; the harness scores n in log, which is harsh there.
- Cauchy's four-term series is worse than the blind three-term curve (73 against 33) because an exact
  polynomial through four points overshoots between them.  The fair measure of what absorption adds is
  the blind column, not the Cauchy row.

## Data wish list

- Johnson and Christy, Phys. Rev. B 6, 4370 (1972) and 9, 5056 (1974): the tables with their stated errors
  of n and k, and the section on the inversion.
- Aspnes and Studna, Phys. Rev. B 27, 985 (1983): the stated accuracy of the pseudodielectric functions.
- Any measurement of n by refraction or interferometry (a prism, a Michelson arm) together with k from
  transmission of the same sample through an absorption band, with errors: two instruments, one relation.
