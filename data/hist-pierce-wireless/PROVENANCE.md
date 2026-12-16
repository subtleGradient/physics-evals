# data/hist-pierce-wireless

**Source.** G. W. Pierce, *Principles of Wireless Telegraphy* (McGraw-Hill, 1910):
`Uploads/21_archive-org-history-of-physics-computing/1910_Pierce_wireless-telegraphy.pdf` (scan) and
`1910_Pierce_wireless-telegraphy_ocr.txt`.

**What was typed** (`tables.yaml`, by pk-eras, 2026-12-15): Table XII (p. 224: one Leyden jar discharged
through eight inductances; inductance, wave length by the wave meter, capacity computed) and Table XIII
(p. 237: two condenser circuits coupled by mutual inductance; for eleven settings the primary inductance,
the mutual inductance, the coupling, the wave length of the primary alone, and the two wave lengths of
the coupled system as calculated by Pierce and as observed).

**How it was read.** The numbers were typed from the OCR text and read against the page images (pages 242
and 255 of the PDF, rendered with pdftoppm). All digits agree. The OCR garbles only the powers of ten in
the first row of each table (10⁻⁵ henry, 10⁻⁶ farad), which were read on the images.

**A misprint in the book.** Table XIII, 40 turns, observed λ₂′ is printed 465. Its neighbours in the column
are 685 and 660 and Pierce's calculated value is 686, so 665 was almost certainly meant. The value is typed
as printed, and the eval that uses the table drops that one number (it does not correct it).

**Check.** `python3 data/hist-pierce-wireless/check_typed_numbers.py` (36 of 36).

**Used by** evals/devices/hist-condenser-discharge-wavelength and hist-coupled-circuit-wavelengths.
