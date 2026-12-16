# The spectrum of the cosmic microwave background from COBE/FIRAS

| file | content | source |
|---|---|---|
| `fixsen1996_table4.csv` | residual of the monopole spectrum at 43 frequencies (2.27 to 21.33 cm⁻¹), with 1σ uncertainties and the fitted Galactic spectrum at the pole, kJy/sr | Fixsen et al. 1996, arXiv:astro-ph/9605054v1, Table 4, p.29 of `Uploads/06_arxiv-alt-cosmologies/static-plasma-cosmologies/crit__astro-ph_9605054.pdf` |
| `fixsen1996.yaml` | the fitted temperature and its systematic error, the printed χ² and rms of the residuals, the fitted y and μ with their errors (Table 2) | the same PDF: p.14, p.22-25, Table 2 p.27 |
| `check_typed_numbers.py` | 43 evenly spaced rows; Σ(residual/σ)² = 45.0 against the printed 46; weighted rms 47 ppm of 400 MJy/sr against the printed 50 ppm | this repository |

Written on 2026-12-16 (UTC) by the helper pk-decisive. Table 4 was extracted from `pdftotext -layout` output with
a regular expression, not retyped; the numbers of `fixsen1996.yaml` were typed by hand from the pages named in
the file and await a second reader. The paper does not print the measured intensities, only the residuals from
its fit; the eval rebuilds the spectrum as the Planck function at the fitted temperature plus the residual.
