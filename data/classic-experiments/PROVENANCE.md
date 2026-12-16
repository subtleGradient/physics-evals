# Classic experiments of mechanics and electromagnetism — numbers typed or copied from the sources

Every file here was made on 2026-12-15 from a file supplied by the repository owner under
`Uploads/12_arxiv-tabletop-classic-experiments/`, `Uploads/13_archive-org-original-classic-papers/` or
`Uploads/20_wikisource-original-papers/`. Each number is kept as the string its source prints, with the
page, table or section. Nothing here was typed from memory.

The typing is checked by machine: `python3 data/classic-experiments/check_typed_numbers.py` finds every
`printed:` string in the text of its source (pdftotext, the supplied OCR text, or the HTML with its tags
removed) and checks that each `value:` is the number its string spells. The YAML and the strings were
written by the same context; the files **have not yet been checked by a second reader**, as
docs/PROCESS.md requires.

| file | source | what is taken | how |
|---|---|---|---|
| `g_measurements_2015.yaml` | arXiv:1505.01774v2, Table II and Table III (p.5) | 21 rows of measurements of G with dates and methods; three lines of the paper's fits | copied by script from `pdftotext -layout` |
| `fizeau_michelson_morley_1886.yaml` | Michelson and Morley, Am. J. Sci. 31, 377 (1886), Wikisource HTML, pp. 385-386 | constants of the formula, three series (length, speed, mean displacement), final displacement, published x and its possible error | typed; the page images of the journal are not on this machine, only the transcription |
| `barnett_1915.yaml` | Barnett, Phys. Rev. 6, 239 (1915): §5 (p.242), §29 (p.261), eq. (13) (p.268), summary (pp.269-270) | deflection per unit speed, calibration, field per unit speed, classical value, scatter of a single set | typed from the OCR text; **each entry read on the page image** (PDF pages 5, 23, 30, 31 of the scan of the issue), because the OCR drops exponent signs |
| `gyromagnetic_2022.yaml` | arXiv:2211.02241, text below Fig. 17 | g′ of Gd, Tb, Dy, FeCo nanogranules with errors; bulk FeCo without | typed from `pdftotext -layout` |
| `cavendish_1798.yaml` | Cavendish, Phil. Trans. 88, 469 (1798): pp.509-511 (apparatus, reduction), p.520 (table of results), pp.521-522 | apparatus numbers; 29 rows of the table of results; the printed mean and bound | apparatus from the OCR text; **the table typed from the page image** (PDF page 52, read at 110 and 200 dpi), because its OCR is garbled; 15 of 29 densities are legible in the OCR and machine-checked |
| `kaufmann_planck_1906.yaml` | Planck, Phys. Z. 7, 753 (1906), Wikisource translation (HTML), sections 1, 2, 6 | apparatus constants; the table of nine observed deflections with two theory columns; the remark β = 1,034 | typed; cells of a column run together in the HTML and are split into nine rows |
| `gingerino_2020.yaml` | arXiv:2003.11819v2, pp.2-3 and Fig. 2 (p.4) | scale factor, latitude, the fitted latitude, the 1 mrad statement; four mean frequencies | text typed from `pdftotext -layout`; **the mean frequencies read on the page image of Fig. 2** (they are in the figure legends only) and not machine-checked |
| `neutrality_2011.yaml` | arXiv:1102.2766, p.2 (definitions, Table I) and p.13 (result) | q = (−0.1 ± 1.1)e-21; the SF₆ row of Table I; four other limits (not scored) | typed from `pdftotext -layout` |
| `boys_1895.yaml` | Boys, Phil. Trans. A 186, 1 (1895), pp.62 and 69 | G·Δ = 36.7970e-8, the adopted Δ = 5.5270 and G = 6.6576e-8, his statement of error | typed from the OCR text; **each entry read on the page image** (PDF pages 62, 69), because the OCR garbles Δ, decimal points and exponents |
| `ether_drift_interferometers.yaml` | Michelson and Morley, Am. J. Sci. 34, 333 (1887), pp.340-341; Morley and Miller, Science 25, 525 (1907); Michelson 1881 (conclusion only) — Wikisource HTML | expected displacements (0.4 and 1.53 fringes), the authors' bounds (1/20, 1/40; 1/80), (v/V)² = 1e-8 | typed |
| `verdet_constants.yaml` | arXiv:1502.06151 Table I (SF57); arXiv:1908.08120 Table B1 (fused-quartz cuvette) | Verdet constants with errors at 4 and 7 wavelengths | typed from `pdftotext -layout` |
| `refractiveindex/schott_SF57.yml`, `refractiveindex/SiO2_Malitson.yml` | refractiveindex.info database (CC0), `database/data/specs/schott/optical/SF57.yml` and `database/data/main/SiO2/nk/Malitson.yml` in the owner's `Uploads/02_refractiveindex-info-optical-constants` | Sellmeier coefficients | copied unchanged (sha256 in the eval); read by `build.py`, not retyped |
| (not made into data) | Hall, Am. J. Math. 2, 287 (1879), p.291 | five rows of strip current, field and galvanometer current | read on the page image; not typed, because no eval could be built from them (see the electromagnetism pack README) |

Known oddities in the sources, kept as printed and flagged in the files:

- Michelson and Morley 1886: the wavelength is printed ".00057 cm"; the paper's own result requires millimetres. One observation of the third series is printed ".026" where the printed series mean requires ".626".
