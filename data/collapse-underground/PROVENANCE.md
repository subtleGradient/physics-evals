# data/collapse-underground

One file, `donadi2020.yaml`: twelve numbers typed from the PDF of Donadi et al., arXiv:2111.13490, which is on
this machine as `~/Uploads/01b_arxiv-outsider-toes/diosi-penrose-collapse/test__2111.13490.pdf` (article and
Supplementary Information in one file, 40 pages).

- Typed by Claude (context th-outsider) on 2026-12-15 from the text layer of the PDF (`pdftotext -layout`); the PDF
  is born-digital, so no OCR is involved.
- `python3 data/collapse-underground/check_typed_numbers.py` finds each printed string on its stated page.
- The build of the eval recomputes two printed results from the typed inputs as a check: the 95% lower limit on
  R0 (printed 0.54e-10 m; from a = 1.8e-29 m^3 and 617 - 508 = 109 counts it is 0.549e-10 m) and Penrose's R0 for
  germanium (printed 0.05e-10 m; from B = 0.20 A^2 it is 0.0503e-10 m).
- The journal reference in the cite field is from memory and unchecked.
- Used by `evals/quantum/collapse-spontaneous-radiation`.
