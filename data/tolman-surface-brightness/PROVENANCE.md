# data/tolman-surface-brightness

Two files, both from PDFs in `~/Uploads/06_arxiv-alt-cosmologies/static-plasma-cosmologies/` (born-digital; no OCR).

- `lerner2014.yaml`: Tables 1 and 5 of Lerner, Falomo and Scarpa, arXiv:1405.0275 (`src__1405.0275.pdf`, pp.21 and 26).
  Not typed: `extract_lerner_tables.py` reads the rows from the text layer with regular expressions, checks that there
  are 16 sample rows and 8 pair rows with matching names and that the chi-squared column sums to the printed total
  (9.04), and writes each number with its row as printed. The plus-minus signs of the PDF are lost in the text layer
  ("0.027  0.033"); the two summary numbers are stored separately for that reason.
- `lubin_sandage2001.yaml`: thirteen numbers typed by Claude (context th-outsider) on 2026-12-15 from the abstract
  (PDF pp.1-2) of Lubin and Sandage, arXiv:astro-ph/0106566 (`crit__astro-ph_0106566.pdf`). The journal reference in the
  cite field is as Lerner et al. give it.
- `python3 data/tolman-surface-brightness/check_typed_numbers.py` finds every printed string on its stated page.
- Used by `evals/cosmology/tolman-surface-brightness` (shown, not counted).
