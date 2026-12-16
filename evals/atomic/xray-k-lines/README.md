# atomic/xray-k-lines

## What is asked

Given the charge Z of a nucleus, two numbers about the K-alpha X-ray line of the element:

- the energy of its stronger component, K-alpha-1 (a 2p3/2 electron falls into a vacancy in the 1s shell);
- the splitting of the doublet, K-alpha-1 minus K-alpha-2 (the same fall from 2p1/2).

Seventy-two elements from magnesium to uranium, 146 numbers. The line energy rises roughly as Z²
(1.25 keV to 98 keV), the splitting roughly as Z⁴ (0.25 eV to 3.8 keV).

## Why these data

This is Moseley's experiment. In 1913 the K-alpha frequencies ordered the elements by nuclear charge
and gave Bohr's atom its first quantitative success beyond hydrogen. The line energy tests how a
theory treats an electron deep inside a many-electron atom (the attraction of the nucleus, reduced by
the other electrons); the splitting is a relativistic effect that a theory without spin or relativity
does not have at all. A single formula has to cover four orders of magnitude in the splitting.

## Data

The NIST X-ray Transition Energies database, one page per element, in upload folder 07. `build.py`
reads the pages as uploaded and uses only the column of **direct measurements** (a wave-length
measured by crystal diffraction), never the column of calculated values and never the "combined"
column (differences of other measurements). Nothing is typed. Lines that the table marks as a blend of
the two components (neon, sodium) are left out.

## Error model

The uncertainties printed in the table, as they stand: 0.003 eV to 12 eV. The splitting takes the two
uncertainties in quadrature. Nothing is ours.

At this precision (parts in a million) only a relativistic many-body calculation with radiative
corrections can pass; the table's own "theoretical" column is such a calculation and agrees with the
measurements to about 1 eV. No row here attempts it. So the strict verdict of every row is expected to
be FAIL, and closeness, graded on the logarithm of the energy, carries the ranking.

## Who is favoured

Rows that treat the other electrons. A one-electron formula with the bare nuclear charge is too high;
the historical remedy, Moseley's Z − 1, is a number chosen to fit K-alpha data, and a row that uses it
must declare it as fitted. Nothing here was selected for a known hit.

## Known weaknesses

- The two questions of an element share the K-L3 measurement and are scored as independent.
- Chemical shifts (up to about 1 eV in light elements) and the definition of the peak of an
  asymmetric line are inside the "measured" numbers; they are far below the errors of every row here.
- Uranium is asked twice (two isotopes, 2 eV apart).
- The citation of the compilation is from memory (the pages do not print it); see `eval.yaml`.
