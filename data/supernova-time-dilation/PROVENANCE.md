# Time dilation of Type Ia supernovae

| file | content | source |
|---|---|---|
| `blondin2008_table3.csv` | 35 aging rates of supernova spectra with 1-sigma errors (22 at z < 0.04, 13 at 0.28 <= z <= 0.62) | Blondin et al. 2008, arXiv:0804.3595v1, Table 3, p.8 of `Uploads/06_arxiv-alt-cosmologies/static-plasma-cosmologies/crit__0804.3595.pdf` |
| `white2024.yaml` | the exponent b of (1 + z)^b for the widths of 1504 DES light curves, with statistical and systematic errors | White et al. (DES) 2024, arXiv:2406.05050v2, abstract p.1 and Sec. 5 / Fig. 8 p.9 of `Uploads/06_arxiv-alt-cosmologies/static-plasma-cosmologies/crit__2406.05050.pdf` |
| `check_typed_numbers.py` | recomputes the six chi-squared values of Blondin's Table 4 (p.9) from the transcribed Table 3 | this repository |

Written on 2026-12-16 (UTC) by the helper pk-decisive.  Table 3 was extracted from `pdftotext -layout` output with a
regular expression, not retyped; the check script reproduces the printed chi-squared values to the rounding of the
table (27.0 and 150.3 for all 35; 3.6 and 123.4 for the 13 distant ones; 23.4 and 26.9 for the 22 nearby ones).
The five numbers of `white2024.yaml` were typed by hand from the pages named in the file and await a second reader.
The journal reference of the first paper in the file headers (ApJ 682, 724) is the one given in the reference
list of the second. Neither paper tabulates more: the per-supernova DES widths exist only as a figure here (Fig. 8), and were not
digitised.
