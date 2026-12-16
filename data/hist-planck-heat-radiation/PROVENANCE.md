# data/hist-planck-heat-radiation

**Source.** Max Planck, *The Theory of Heat Radiation*, translated by Morton Masius (Philadelphia, 1914)
from the second German edition (1913); Project Gutenberg ebook 40030:
`Uploads/19_gutenberg-history-of-physics-books/Planck_The-Theory-of-Heat-Radiation_pg40030.pdf`.

**What was typed** (`radiation_constants.yaml`, by pk-eras, 2026-12-15): the measured constants of
black-body radiation that Planck reports (Kurlbaum's total radiation of 1898 and its correction of 1912,
Westphal's of 1912 in its preliminary and final form, the displacement constant of Lummer and Pringsheim
and of Paschen, the Reichsanstalt's c2), the gas constant, Faraday constant and velocity of light that he
uses, and his own results for h, k and e (kept for comparison, never used as inputs or targets).

**How it was read.** The PDF is typeset text produced by Project Gutenberg's proofreaders from LaTeX, not
a scan, so there is no OCR and no page image to compare. `pdftotext -layout` flattens superscripts
("7.24 · 10−15" is 7.24 × 10⁻¹⁵); the checker's `sci` rule reads them that way.

**Check.** `python3 data/hist-planck-heat-radiation/check_typed_numbers.py` (20 of 20 found).

**Used by** evals/thermal/radiation-constants-to-electron-charge.
