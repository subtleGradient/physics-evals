# data/hist-principia

**Source.** Isaac Newton, *The Mathematical Principles of Natural Philosophy*, Motte's translation, as
transcribed by Project Gutenberg (ebook 76404):
`Uploads/19_gutenberg-history-of-physics-books/Newton_Newton-s-Principia_pg76404.htm`.

**What was typed** (`book3.yaml`, by pk-eras, 2026-12-15): the tables of Phaenomena I, II and IV of Book
III (periods and distances of the satellites of Jupiter and of Saturn and of the six primary planets) and
the numbers of Proposition IV (the Moon test). Every entry carries the string as printed.

**How it was read.** The Gutenberg file is a proofread transcription, not raw OCR. Its small fractions are
images whose TeX is in a `data-tex` attribute; the checker turns "5 2/3" into "{5+2/3}". The decimal
commas are the book's. The same tables were looked at in the OCR text of the 1848 American printing of the
same translation (`Uploads/21_archive-org-history-of-physics-computing/1848_Newton_Principia_ocr.txt`,
which has no page images on this machine): the decimal numbers agree where the OCR is legible; the
fractions are not legible there.

**Check.** `python3 data/hist-principia/check_typed_numbers.py` (35 of 35 found).

**Known oddities, left as printed.** Proposition IV says "the mean distance of 60 diameters"; semi-diameters
are meant. Tycho's distance is printed as 56 1/2 and corrected by Newton to "about 60 1/2" in the next
sentence; both are typed, the corrected one is used. The rows "from the periodic times" are Newton's own
computation and are typed for the READMEs, never used as targets.

**Used by** evals/mechanics/hist-kepler-third-law and evals/mechanics/hist-moon-test.
