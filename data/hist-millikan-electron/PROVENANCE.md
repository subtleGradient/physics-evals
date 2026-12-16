# data/hist-millikan-electron

**Source.** R. A. Millikan, *The Electron: its isolation and measurement and the determination of some of
its properties*, 2nd edition (University of Chicago Press, 1924); Project Gutenberg ebook 73297:
`Uploads/19_gutenberg-history-of-physics-books/Millikan_The-electron-its-isolation-and-measurement-an_pg73297.htm`.

**What was typed** (`constants.yaml`, by pk-eras, 2026-12-15): the oil-drop value of the elementary
charge with Millikan's error, the Faraday constant he quotes, and his photoelectric value of h.

**How it was read.** The Gutenberg HTML is a proofread transcription; formulae are images with the TeX in
a `data-tex` attribute, which the checker reads. The first edition (1917) is on this machine as a scan
(`Uploads/13_archive-org-original-classic-papers/1917_Millikan_The-Electron_book.pdf`) and was not used.

**Check.** `python3 data/hist-millikan-electron/check_typed_numbers.py` (4 of 4 found).

**Caution for whoever reuses this.** The table at the end of the book also lists a Stefan-Boltzmann
constant and a Wien constant. Those are computed by Millikan from e and h, not measured on radiation, and
must not be used as inputs of a test that predicts e from radiation.

**Used by** evals/thermal/radiation-constants-to-electron-charge.
