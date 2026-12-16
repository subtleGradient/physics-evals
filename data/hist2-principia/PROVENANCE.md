# data/hist2-principia

**Source.** Isaac Newton, *Mathematical Principles of Natural Philosophy*, Motte's translation, Project
Gutenberg ebook 76404: `Uploads/19_gutenberg-history-of-physics-books/Newton_Newton-s-Principia_pg76404.htm`
(the file the first pass used for `data/hist-principia/`).

**What was typed** (`jupiter_figure.yaml`, by pk-eras2, 2026-12-15): from Book III, Proposition XIX, the
rotation period of Jupiter, Pound's table of 1719 (day, hour, greatest and lesser diameter of Jupiter in parts
of his micrometer, four nights), Cassini's remark of 1691 and Newton's computed ratio for a uniform Jupiter
(the last two kept for comparison, not used as targets or inputs); and, appended after the red commit for the
row `newton` only, the three printed quantities of Newton's proportion for Jupiter (the Earth's rotation, the
densities of the Earth and Jupiter, the Earth's diameters as 230 to 229).

**How it was read.** The HTML is proofread text; decimal commas are as printed, small fractions are images
whose TeX the shared checker reads. The table was also read in the scan-derived OCR text of the 1848 American
printing (`21_archive-org-history-of-physics-computing/1848_Newton_Principia_ocr.txt`) as a second witness
where the OCR is legible; see the note at the end of this file.

**Check.** `python3 data/hist2-principia/check_typed_numbers.py` (11 of 11 found).

**Used by** evals/mechanics/hist-jupiter-oblateness (with the satellite period and distances of
`data/hist-principia/book3.yaml`).

**Second witness.** The OCR text of the 1848 printing (lines 22713-22735 of the file above) gives the same
eight diameters: 13,40 12,28; 13,12 12.20; 13,12 12,08; 12,32 11,48 (one comma read as a point). The ratios
that Newton prints beside them agree with the typed diameters: 13.40/12.28 = 1.0912 against 12/11 = 1.0909;
13.12/12.20 = 1.0754 against 13¾/12¾ = 1.0784; 13.12/12.08 = 1.0861 against 12⅔/11⅔ = 1.0857;
12.32/11.48 = 1.0732 against 14½/13½ = 1.0741. No page image of this book is on the machine (the 1848 file is
OCR text only).
