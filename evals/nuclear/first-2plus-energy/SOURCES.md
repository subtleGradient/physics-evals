# Sources: first-2plus-energy

## Data

`data/e2plus.csv`: 619 even-even nuclides, columns Z, N, symbol, E_keV, unc_keV,
flag, pdf_line, half.

- **File**: `~/Uploads/35_reference-pdfs-3/1312.5975_Pritychenko-BE2-evaluation.pdf`
  (B. Pritychenko, M. Birch, B. Singh, M. Horoi, "Tables of E2 transition
  probabilities from the first 2+ states in even-even nuclei", arXiv:1312.5975;
  At. Data Nucl. Data Tables 107 (2016) 1).
- **Where in the file**: Table 3, "Adopted (recommended) B(E2), tau and beta_2 values
  for Z = 2-104 nuclei", second column, "E(2+_1) (keV)": "Energy of the first
  excited 2+ state in keV either from a compilation or from current literature".
- **Extraction**: `python3 evals/nuclear/_tools/extract.py` (function `read_e2plus`).
  The PDF is converted with `pdftotext -layout`; between the lines "Table 3" and
  "Table 4" each nuclide is a line starting with "A El", and its energy is the
  first entry of the second text column, on the same line or a later one.
  `pdf_line` records the line of the pdftotext output each value was read from,
  so any row can be checked by eye.  The element symbol is turned into Z with the
  symbol column of the IAEA ground-state file.  Nothing is typed by hand.
- **Parsed**: 636 nuclides with an energy.  Skipped: nuclides listed with no
  energy, and the 11 entries the table itself marks as uncertain or not measured
  (a question mark, a tilde, or "(SY)" for a value from systematics; for example
  "72(?)" for 170Dy and "46.7(SY)" for 246Pu).  **Selection**: Z >= 8 and N >= 8, 619 nuclides.
- `unc_keV`: the bracketed uncertainty, in units of the last printed digit;
  empty for the 35 entries printed without one.  `flag`: an asterisk printed
  after the value in the table (18 entries).

## Checks, and one replaced value

The parse was compared with the first 2+ level in each of the 17 IAEA level
files for even-even nuclides in `~/Uploads/29_iaea-livechart-levels-gammas-radii/levels/`
(function `check_e2plus`).  Sixteen agree within 0.03 per cent (12C differs by
0.9 keV: the table prints the gamma-ray energy, the level file the level energy).

**64Ge does not agree**: Table 3 prints 1128.2(4) keV, the IAEA (ENSDF) level file
has the first 2+ state at 901.7 keV.  The table entry is taken to be a misprint;
the data file carries the IAEA value, flag `iaea`.  The script asserts that this
is the only disagreement.  One known error in 17 checked entries suggests a few
more among the other 600; at the 0.1 dex floor an error of that size (0.1 dex)
would not change any verdict, but the table should not be used for precision
work without a second source.

## What the number is

The excitation energy of the lowest 2+ state, from gamma-ray spectroscopy; for
most nuclides measured to better than 1 keV.  No model enters, except in the
spin-parity assignment of the level, which for a few exotic nuclides is
tentative.

## Units and scoring

The capability `nucleus.first_2plus_energy` answers in joules; the eval divides
by 1.602176634e-16 J/keV.  Scoring is on log10(E / keV), because the energies
span more than two decades (35 keV in 238Cm to 6917 keV in 16O) and theories
of collective motion err by factors, not by keV.  A non-positive or non-finite
prediction counts as no prediction (chi^2 infinite).

## Uncertainty

sigma = sqrt(0.1^2 + (unc / (E ln 10))^2) in dex, no correlations.

**Floor: 0.1 dex** (a factor 1.26).  A declared number and a judgement call.
Global beyond-mean-field calculations of 2+ energies across the chart scatter
around experiment by roughly 0.1 to 0.2 dex (stated from memory of
G. F. Bertsch et al., Phys. Rev. Lett. 99 (2007) 032502 and J.-P. Delaroche et
al., Phys. Rev. C 81 (2010) 014303); the floor is set at the lower end, so that
passing means matching the best that exists.

## Fit mask

`half` is the hash split used throughout this domain (first byte of
sha256("Z,N") even or odd).  A theory may fit parameters on the even half (303
nuclides); the score is on the odd half (316).  Neighbouring nuclides fall on
both sides, so this holds out against memorising, not against smooth fits.

## Judgement calls

- **reference: null.**  The only answer implemented in 'standard' is the
  quadrupole surface vibration of a charged liquid drop, which is known to be
  too high by a factor of about five and is hardly better than noise here.  The
  shell model and collective Hamiltonians built on energy functionals do far
  better and are not implemented.  The eval is declared open.
- Z, N >= 8, as in the other global evals of this domain.
- Scoring in the logarithm, and the 0.1 dex floor.
- Replacing the 64Ge entry.
