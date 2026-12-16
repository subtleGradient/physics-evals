# The Tolman surface-brightness test (Lubin & Sandage 2001)

| file | content | source |
|---|---|---|
| `lubin_sandage2001.yaml` | the exponent n of the surface-brightness depression in two bands with errors (Eq. 7), the same under three other geometries (Secs. 5-6), the changes of log R between geometries (Table 8), the per-radius values (Tables 5-7), the range of the model evolution (Sec. 4.2) | Lubin & Sandage, arXiv:astro-ph/0106566v1: p.12, p.13, p.18-22, Tables 5-8 p.34-35 of `Uploads/06_arxiv-alt-cosmologies/static-plasma-cosmologies/crit__astro-ph_0106566.pdf` |
| `check_typed_numbers.py` | Table 8 against the two distance formulas; the geometry rule of the eval against the three re-analyses the paper prints; Eq. 7 against Tables 5-7 | this repository |

Typed by hand on 2026-12-16 (UTC) by the helper pk-decisive from `pdftotext -layout` output; pages are in the file.
About fifty numbers; the check script ties most of them to one another, and they await a second reader. The
photometry of the 34 galaxies (Tables 2-4 of the paper) and the local calibration (its Paper I) were not typed:
the eval uses the paper's reduced exponents, not the galaxies.
