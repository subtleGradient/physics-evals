# data/tabletop-originals — numbers from the original papers of seven table-top experiments

Every number here was typed (or copied by script) from a file in the owner's uploads. Nothing is from memory.
The YAML files carry, next to each number, the printed page and the PDF page it was read from, so that a
second reader can check it. Typed by `pk-tabletop` on 2026-12-16 (UTC); to be re-read by the reviewer.

| file | source on this machine | what was read | how |
|---|---|---|---|
| `barnett1915.yaml` | `~/Uploads/13_archive-org-original-classic-papers/1915_Barnett_magnetization-by-rotation_PhysRev-6-239_full-issue.pdf` | eq. (9) printed p.243 (PDF p.5); par. 29 printed p.261 (PDF p.23); eq. (13) and the sentence after it, printed p.268 (PDF p.30) | typed from page images rendered with `pdftoppm -r 110`; the OCR text beside the PDF loses the exponents and was used only to find the pages |
| `millikan1916.yaml` | `.../1916_Millikan_photoelectric-h_PhysRev-7-355_full-issue.pdf` | slope from Fig. 5 and its uncertainty, printed p.374 (PDF p.94); Table II and the adopted slope and h, printed p.375 (PDF p.95); column heads of Table III, p.375; h for lithium, printed p.376 (PDF p.96) | typed from page images |
| `compton1923.yaml` | `.../1923_Compton_x-ray-scattering_PhysRev-21-483_full-issue.pdf` | the two wavelengths of the Mo K-alpha line, printed p.495 (PDF p.15); Table I, printed p.496 (PDF p.16) | typed from page images |
| `michelson_morley1886.yaml` | `~/Uploads/20_wikisource-original-papers/Influence_of_Motion_of_the_Medium_on_the_Velocity_of_Light.html` | the constants of the section "Formula"; the three series (length, speed, reduced displacement); the final values | copied from the HTML text. **One correction of ours:** the transcription reads "λ was taken as .00057 cm"; the file keeps that under `wavelength_cm_as_transcribed` and uses 0.000057 cm, because 5.7 µm is not visible light and reproduces none of the paper's results. The scan itself is not on this machine. |
| `cavendish1798.yaml` | `.../1798_Cavendish_density-of-the-earth_PhilTrans.pdf` | seconds pendulum, printed p.509 (PDF p.41); diameter of the Earth, printed p.510 (PDF p.42); the 29 densities of the concluding table, printed p.520 (PDF p.52); the stated result and bound, printed pp.521-522 (PDF pp.53-54) | typed from page images; decimals are printed with commas |
| `thomson1897_tables.csv` | `~/Uploads/20_wikisource-original-papers/Cathode_Rays.html` (J. J. Thomson, Phil. Mag. 44, 293, 1897; Wikisource transcription) | the table of W/Q, I, m/e, v for tubes 1 to 3 (printed pp. 306-307) and the table of θ, H, F, l, m/e, v (printed p. 309) | extracted by `extract_thomson1897.py`; nothing typed |
| `water_daimon2007_20C.yml` | `~/Uploads/02_refractiveindex-info-optical-constants/refractiveindex.info-database/database/data/main/H2O/nk/Daimon-20.0C.yml` | Sellmeier coefficients of water at 20.0 °C | copied unchanged (CC0) |

Things a checker should know:

- **Thomson.** The extraction script recomputes m/e from the other columns of each row (I²Q/2W, or H²l/Fθ) and reports one mismatch: tube 1, hydrogen, W/Q transcribed as 6.00 × 10¹² where m/e and v of the same row require 6.00 × 10¹¹. One cell reads "1.80× 1212" and is taken as 1.80 × 10¹². Only the m/e column is scored. Page numbers are those the transcription carries; the scan is not on this machine.
- **Cavendish.** The mean of the 29 printed densities is 5.448; the paper's text says 5.48 for both wires, which holds for the second wire only (first wire: 5.31). The eval uses the table. On p.510 the OCR text reads the weight of each lead sphere as 3439000 grains where the page has 2439000; that number is not used.
- **Barnett.** The result is printed as "3.1₅ × 10⁻⁷" with the last figure set as a subscript (a figure he does not vouch for). The file has 3.15e-7.
- **Millikan.** Table II prints the slopes to three figures and the wavelengths 3,126, 3,650, 4,047, 2,535; the text before Fig. 5 has 3,651 and 3,125 for what are the same mercury lines. Both spellings are kept as printed.
- **Millikan, lithium.** No slope in volts per hertz is printed for lithium, only h. The eval converts it with the pair printed for sodium (4.128 ↔ 6.569); the conversion is in `evals/electromagnetism/photoelectric-millikan-1916/build.py`.
- **Compton.** "λ obs." of Table I is inferred from absorption in lead, not read on a spectrometer. The paper prints no uncertainties anywhere; those used are stated in the eval and are ours.
- **Michelson and Morley.** The individual fringe readings and weights are printed in the paper, but the transcription runs the columns together and at least two entries look wrong (".026" in the third series, ".399" in the second), so only the per-series reduced values are used. With the printed constants the printed displacement gives x = 0.442, not the printed 0.434 (see the eval).
