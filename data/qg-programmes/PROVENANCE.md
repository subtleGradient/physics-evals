# data/qg-programmes

Numbers typed from the papers of the quantum-gravity programmes and unification schemes in the upload folders
`04a_arxiv-quantum-gravity-programs`, `04b_arxiv-quantum-gravity-programs` and `01c_arxiv-outsider-toes`, and
from the Planck 2018 parameters paper in `35_reference-pdfs-3`.

- Typed by Claude (context th-qg) on 2026-12-15 from the text layer of the PDFs (`pdftotext -layout`). All the
  PDFs are born-digital arXiv files; no OCR is involved.
- `python3 data/qg-programmes/check_typed_numbers.py` finds each printed string on its stated page of its PDF
  (pages are pages of the PDF file, not printed page numbers).
- Greek capitals in the Planck table (Ω, Λ) are left out of the printed strings: the text layer uses code points
  that do not survive retyping.
- `dark_energy_density.yaml`: the Planck 2018 values of H0 and Omega_Lambda (targets and input of
  `evals/cosmology/cosmological-constant-magnitude`) and statements from the causal-set papers (quoted in
  READMEs, not targets).
- Files added later in the session are listed in their own header comments.
- `claims.yaml`: statements and numbers quoted in the theory manifests and READMEs of the rows causal-sets,
  causal-dynamical-triangulations, twistor-string, e8-lisi, conformal-cyclic-cosmology, noncommutative-geometry-sm,
  string-theory, loop-quantum-gravity, asymptotic-safety, su5-gut and susy-gut (92 strings from 30 PDFs). None is the
  target of an eval. For the two-column papers (arXiv:1808.01740, arXiv:0912.0208) the printed strings are fragments
  that lie within one column, because `pdftotext -layout` interleaves the columns.
