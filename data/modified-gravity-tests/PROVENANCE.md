# data/modified-gravity-tests

Numbers typed from the test and critique papers of the upload folders
`02a_, 02b_, 02c_arxiv-modified-gravity-dark-sector` and `03a_, 03b_arxiv-gravity-tests-lorentz-extra-dims`.
Nothing was typed from memory. Every entry carries the string as the PDF's text has it and the page of the PDF
file; `python3 data/modified-gravity-tests/check_typed_numbers.py` finds each string on its page (two-column
papers are extracted both with and without `pdftotext -layout`). The PDFs are born-digital arXiv files, not
scans; no OCR was involved.

| file | papers | used by |
|---|---|---|
| short_range.yaml | Lee et al., arXiv:2002.11761v1; Kapner et al., arXiv:hep-ph/0611184v1 | gravity/inverse-square-short-range |
| graviton_mass.yaml | LIGO–Virgo–KAGRA, arXiv:2112.06861 | dynamics/graviton-mass-bound |
| wide_binaries.yaml | Chae, arXiv:2305.04613; Banik et al., arXiv:2311.03436v4 | galaxies/wide-binaries |
| solar_system_quadrupole.yaml | Hees, Famaey, Angus and Gentile, arXiv:1510.01369v1 (quoting the Cassini measurement of Hees et al. 2014, which is not on this machine) | dynamics/solar-system-quadrupole |
| lhaaso_grb221009a.yaml | LHAASO Collaboration, arXiv:2402.06009v3 (Table I read from the page image as well as from the text) | lorentz/vacuum-dispersion-lhaaso |
| perihelion_residuals.yaml | Hees, Famaey and Bertone, arXiv:1702.04358v2, Table II (quoting the INPOP analysis; page image read as well) | dynamics/solar-system-perihelion-residuals |
| theory_coefficients.yaml | the source papers of seven theory rows (ADD, Randall–Sundrum, de Rham's review, Moffat, Skordis–Złośnik, Sakstein–Jain, Gümrükçüoğlu et al.) and Table 4 of Banik et al. | the manifests of those rows quote these numbers; `theories/mond/derivations/check_external_field.py` reads the table. No eval target comes from this file. |

What was typed by the same context that wrote the evals; an independent reviewer re-reads it.

`python3 -m unittest discover -s data/modified-gravity-tests -p "test_*.py"` runs the typed-number check, the
comparison of `theories/mond/modules/external_field.py` with the published tables, the targets of the five evals
against what their READMEs state, and the rankings the evals exist to produce (12 tests, about half a minute).
