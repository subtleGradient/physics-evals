# quantum/photon-attenuation (a preview: not counted)

## What is asked

How strongly do the electrons of an atom scatter X-rays and gamma rays out of a beam, with a loss of
energy (incoherent, or Compton, scattering)? The answer is asked per electron, in barn, for fourteen
elements from hydrogen to uranium at thirty-four energies from 10 keV to 100 MeV.

Three answers from history are on the board. Thomson's classical electron scatters the same at every
energy (0.665 barn). Compton's theory of 1923 has the right kinematics and an improvised rate,
Thomson's value over 1 + 2E/mc². The Klein-Nishina formula of 1929 is the lowest order of quantum
electrodynamics. At 1 MeV they give 0.665, 0.135 and 0.211 barn.

## Why it is not counted

The targets are the incoherent column of the NIST XCOM tables, and XCOM is a calculation. Its own
documentation (in the same upload) says the column was "obtained from numerical integration of the
Klein-Nishina (1929) differential formula weighted by the incoherent scattering function S(q, Z)",
with calculated atomic wave functions. A row that contains the Klein-Nishina formula is therefore
being compared with a table built on that formula. The eval cannot fail quantum electrodynamics. The
pages also print no uncertainty, so the error model (1 % of the value) is ours.

It is kept for the two things it does show, as the water evals of the matter pack are: whether a theory
contains this piece of physics at all, and how far an approximate answer is from a consistent account.

I looked for measured attenuation coefficients in the uploads and found none with numbers. Compton's
1923 paper compares his formula with Hewlett's measurements on carbon, but only in a figure; the
numbers it quotes from Ishino (1917) for the gamma rays of radium C come without errors and for an
unknown mixture of energies.

## What it would take to count

Narrow-beam transmission measurements of the total attenuation coefficient with published errors, for
light elements between 0.3 and 3 MeV where scattering by electrons is nearly all of it (carbon,
aluminium, water). The classic sets are those collected in Hubbell's NSRDS-NBS 29 (1969) and its
bibliography of measured data (Hubbell 1994, cited in the upload's documentation). None is on this
machine.

## Error model (fixed before any theory was run)

One per cent of the tabulated value at every point. The pages print four digits and no uncertainty.
The 34 points of an element lie on one smooth curve and are counted as independent, so χ² is inflated
for any row that is off by a smooth factor; closeness carries the ranking.

## What the table says about binding

`python3 build.py` prints the ratio of the table to the free-electron Klein-Nishina value:

| MeV | 0.01 | 0.05 | 0.1 | 0.5 | 1 | 10 | 100 |
|---|---|---|---|---|---|---|---|
| H | 0.936 | 0.997 | 0.999 | 1.000 | 1.001 | 1.004 | 1.010 |
| C | 0.702 | 0.965 | 0.989 | 1.000 | 1.001 | 1.003 | 1.010 |
| Fe | 0.476 | 0.861 | 0.938 | 0.995 | 0.999 | 1.003 | 1.010 |
| Pb | 0.297 | 0.708 | 0.843 | 0.977 | 0.992 | 1.003 | 1.009 |

Below the energies at which the recoil is large compared with the binding of the electrons, an atom
scatters less than its electrons would if free. Above 5 MeV the table is higher than Klein-Nishina by
0.2 to 1 % (radiative corrections and double Compton scattering, per the documentation).

## Standings (2026-12-15)

| row | verdict | closeness | what happens |
|---|---|---|---|
| status-quo | FAIL, χ²/dof 455 | 84 % | Klein-Nishina for free electrons, and the exact binding factor for hydrogen only. Within 1 % of the table above 1 MeV for every element and for hydrogen everywhere; the binding of the other atoms is not computed, and below 100 keV that is 1 % in carbon and 16 % in lead. The failure is the module's, declared as an approximation. |
| compton-1923 | FAIL, χ²/dof 7400 | 29 % | right at low energy, 3 % low at 100 keV, 23 % low at 511 keV, a factor 3 low at 10 MeV |
| thomson-scattering | FAIL, χ²/dof 45000 | 8 % | constant; a factor 3 high at 1 MeV and 80 at 100 MeV. Flagged insensitive: it does not respond to the energy, which is its content. |

The hydrogen case is a small check of the table itself: the status quo's calculation from the 1s wave
function reproduces the tabulated suppression (0.938 of the free value at 10.2 keV, against 0.936 at
10 keV in the table).

## What else is in the table that no row here computes

- **Photoelectric absorption.** The textbook formula for the K shell in the Born approximation
  (cross-section proportional to Z⁵ E^−3.5) is between 0.005 and 80 times the tabulated value over
  these elements and energies; the table's own values come from Dirac-Hartree-Slater wave functions of
  every shell. No row was built on a formula that poor.
- **Pair creation.** The columns are zero below 1.022 MeV (nuclear field) and 2.044 MeV (electron
  field), which is a definition inside the table, not a measurement. The measured spectra of
  `nuclear/gamma-spectrum-features` do show pair creation at 1.461 MeV (a double-escape peak) and its
  energy balance. The high-energy Bethe-Heitler formula without screening is 60 % off at 5 MeV.
- **Coherent scattering**, which needs atomic form factors.

## Who is favoured

The status quo, by construction: the table is its calculation. That is why the eval is not counted.

## Known weaknesses

- Everything above.
- Z/A is taken from a second NIST table (natural isotopic composition); XCOM's own atomic weights may
  differ in the fourth digit.
