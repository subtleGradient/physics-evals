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

## Standings (2026-12-15)

Every row fails the strict verdict by many orders of magnitude. The data are good to parts in a million
and nobody here computes a many-electron atom to that order: the status quo's module is a statistical
potential, not the self-consistent relativistic calculation of the consensus, and is flagged
`approximate` on the board. The failure is of the implementations at the data's precision, not a
measured contradiction of quantum electrodynamics. The table gives what each row gets wrong, in per
cent of the measured value.

| row | closeness | K-alpha-1: Mg, Fe, Mo, W, U | splitting: Mg, Fe, Mo, W, U | what it is |
|---|---|---|---|---|
| status-quo | 52 % | −7.1, −3.7, −2.0, −0.3, +0.6 | +18, −9, −1.6, +1.1, +2.6 | Dirac orbitals in a Thomas-Fermi potential; no fitted number; flagged approximate |
| dirac | 28 % | +17, +9, +6, +4.4, +4.3 | +276, +63, +43, +25, +21 | one electron and the bare nucleus: no screening |
| moseley | 21 % (answers the line only) | −1.5, −0.4, −1.9, −8.3, −14 | declines | (3/4) Ry (Z − 1)²; the 1 is a declared fitted number, and the cell is in-sample |
| bohr | 11 % | +17, +8, +3, −6, −12 | answers 0 | (3/4) Ry Z²: no screening, no relativity, no doublet |

What the table shows:

- **Screening and relativity pull in opposite directions**, and Bohr's bare formula crosses the
  measured line near barium (Z = 56) for that reason alone.
- **Moseley's fitted 1 is better than the status quo's calculation below krypton** (1 % against 3 to 7 %).
  The statistical model of the atom screens the inner shells of a light atom too strongly; it has no
  shells. Above molybdenum the order reverses, and in tungsten and lead the parameter-free calculation is
  within 0.3 %, where Moseley's law is 8 to 11 % low.
- **The doublet needs relativity and screening together.** Bohr has none, Dirac with the bare nucleus
  is high by 20 to 280 %, and the screened Dirac orbitals are within 3 % from krypton up.
- The status quo's stated uncertainty (the change when the self-interaction correction is dropped) is
  three to fourteen times smaller than its actual error, except near lead where both are small. It covers one ambiguity of the model and was fixed
  before the comparison; it is not a fair error bar and does not rescue the verdict.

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
