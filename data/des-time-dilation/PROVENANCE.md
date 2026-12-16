# data/des-time-dilation

One file, `white2024.yaml`: ten numbers typed from the PDF of White et al. 2024 (DES Collaboration),
arXiv:2406.05050, which is on this machine as
`~/Uploads/06_arxiv-alt-cosmologies/static-plasma-cosmologies/crit__2406.05050.pdf`, and three earlier results
as that paper's introduction quotes them (a secondary source; not scored).

- Typed by Claude (context th-outsider) on 2026-12-15 from the text layer of the PDF (`pdftotext -layout`); the PDF
  is born-digital, not a scan, so no OCR is involved.
- `python3 data/des-time-dilation/check_typed_numbers.py` finds each printed string on its stated page.
- The eval uses three of the numbers (b and its two errors) and the redshift 0.5. The width–redshift points of the
  paper's Fig. 8 are not tabulated in the paper; the authors' code and fitted widths are said to be at
  github.com/ryanwhite1/DES-Time-Dilation (p.11), which this machine cannot reach.
- Used by `evals/cosmology/supernova-time-dilation`.

## blondin2008.yaml (added later the same day)

Table 3 of Blondin et al. 2008, arXiv:0804.3595 (`~/Uploads/06_arxiv-alt-cosmologies/static-plasma-cosmologies/crit__0804.3595.pdf`,
p.8): 35 rows (supernova, z, 1/(1+z), ageing rate, error). Not typed: `extract_blondin_table3.py` reads the rows
from the text layer of the PDF with a regular expression, checks the counts (22 and 13) and writes the YAML with each
row as printed; `check_typed_numbers.py` finds every row on the page again. The build of the eval recomputes the
paper's two chi-squared values from the rows (printed 27.0 and 150.3; recomputed 26.95 and 150.6). The journal
reference in the eval's cite field is as White et al. 2024 give it.
