# NIST Atomic Spectra Database: levels of neutral sodium (upload folder 08)

Nothing is vendored here and nothing is typed. The evals atomic/sodium-valence-levels (counted: 46 levels asked from the
atom alone) and atomic/sodium-series-terms (shown: 33 of the same levels asked with two neighbours given) and atomic/sodium-fine-structure (shown: 13 doublet splittings, differences of the same levels) read

    ~/Uploads/08_nist-atomic-spectra-zeeman-franck-hertz/levels/Na_I_levels_eV_lande-g.csv
    sha256 41fd27448d438c13b20083c204920347f4b5d1cf4065253e8d7194cb0b902030

directly (430 rows, limits included; columns Configuration, Term, J, g, Prefix, Level (eV), Suffix, Uncertainty (eV), Leading
percentages, Reference). The HTML output of the same query is next to it (`Na_I_levels_eV_lande-g.txt`, sha256
1dffacc94c2b50c89775dbb50f6dbac9fc05908b95ff5702ec960918f309090a).

Citation requested by NIST, as printed in that HTML: Kramida, A., Ralchenko, Yu., Reader, J., and NIST ASD Team (2024).
NIST Atomic Spectra Database (ver. 5.12), https://physics.nist.gov/asd, DOI 10.18434/T4W30F; retrieved 2026-12-15 by the
repository owner. The HTML names the primary data source as "Sansonetti 2008" (and "Kramida 2010" for the core-excited
levels 2p5 3s nl, which the eval does not use). Neither paper is on this machine; the references of the limit
(codes L10921, L9648) were not read.

## What the file says and does not say

- The HTML states: "Data on Landé factors are not available for this ion in ASD". The g column of this file is the
  statistical weight 2J + 1, not a Landé factor.
- Every level has an uncertainty in eV. Several values recur (0.0000025, 0.00000025), which looks like a fixed
  number of units in the last decimal of a listing converted from cm-1. They are used as printed.
- Flags. Prefix "[" with suffix "]" marks 84 of the 139 rows 2p6 nl below the first limit; the Na I page prints no
  explanation. The H I page of the same database in the same folder (`H_I_levels_eV_lande-g.txt`) says: "The level
  values in square brackets were obtained by interpolation or extrapolation of experimental fine-structure intervals
  or by fitting the Ritz-type formulas along series of levels." The evals read the brackets of Na I the same way and
  use only unbracketed levels, both as targets and as the energies they give. This matters here more than elsewhere:
  a bracketed level would hand a series formula its own output as a target.
- The first limit is the row "Na II (2p6 1S<0>)", 5.13907696 eV, uncertainty 0.00000025 eV, unbracketed. The file
  does not say how it was determined. If it is the convergence point of a fitted series formula, the binding
  energies the evals form (limit minus level) carry that formula through one common number.
- Rows with J printed as "5/2,7/2" are unresolved doublets (one value for both levels); so are pairs of rows with
  one J each and identical printed values (7d, 8d, 9d, 4f to 9f).

## Not used yet from this folder, and why

- The level lists of H I, He I, Ne I, Cd I and Hg II. Their file names end in "lande-g", but only the Hg I file has a
  column of Landé factors; in the other six (Na I included) the column "g" is the statistical weight 2J + 1. A Zeeman
  eval for "the other spectra" cannot be built from this folder.
- He I: the page says its levels were "determined here by subtracting the theoretical ionization energy listed by
  Drake 2023 from the experimental ionization energy of the ground level"; they are calculations, not measurements of
  singlet-triplet splittings.
- The line lists (`lines/*_lines_50-2000nm_Aki.csv`, wavelengths and transition probabilities of the seven spectra) are
  read by no eval yet. The Hg I level list is used by quantum/zeeman-lande-g.
