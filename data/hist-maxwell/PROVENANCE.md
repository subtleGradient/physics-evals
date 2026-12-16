# data/hist-maxwell

**Sources.**
1. J. Clerk Maxwell, *A Treatise on Electricity and Magnetism*, 2nd edition (Oxford, 1881), vol. II,
   art. 787, p. 397: `Uploads/21_archive-org-history-of-physics-computing/1881_Maxwell_treatise-vol2.pdf`,
   page 425 of the PDF.
2. J. Clerk Maxwell, "A Dynamical Theory of the Electromagnetic Field", Phil. Trans. 155 (1865), Part VI,
   arts. 96-97: `Uploads/20_wikisource-original-papers/A_Dynamical_Theory_of_the_Electromagnetic_Field_Part_VI.html`
   (a proofread Wikisource transcription).

**What was typed** (`units_and_light.yaml`, by pk-eras, 2026-12-15): the six numbers of the table of
art. 787 (three velocities of light, three ratios of the electric units) and the four numbers of arts. 96-97
of the 1865 paper.

**How it was read.** The Treatise is a scan with an OCR text layer. The page image of p. 397 was rendered
(pdftoppm) and read by eye; the six numbers agree with the text layer and with the separate OCR file
(`1881_Maxwell_treatise-vol2_ocr.txt`), in which the layout of the table is scrambled but the digits are
the same. An editor's footnote to the table (2nd edition) says that the unit of resistance was later found
about one per cent too small and that Maxwell's and Thomson's ratios would drop by one per cent; the numbers
are typed as printed, uncorrected.

**Check.** `python3 data/hist-maxwell/check_typed_numbers.py` (10 of 10 found).

**Used by** evals/electromagnetism/hist-light-speed-from-units.
