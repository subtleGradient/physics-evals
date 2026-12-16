# data/hist2-thomson-gases

**Source.** J. J. Thomson, *Conduction of Electricity through Gases*, 2nd edition (Cambridge, 1906):
`Uploads/21_archive-org-history-of-physics-computing/1906_Thomson_conduction-through-gases.pdf` (scan) and
`..._ocr.txt` (its OCR text).

**What was typed** (`ion_charge.yaml`, by pk-eras2, 2026-12-15): Art. 39, p. 77: Table I (N e × 10⁻¹⁰ for
air, oxygen, carbonic acid and hydrogen from Rutherford's ion velocities and Townsend's coefficients of
diffusion), Table II (the same from Zeleny's velocities: moist and dry gas, positive and negative ions),
the electrolytic value N E = 1.22 × 10¹⁰ and the printed mean of all values, 1.24 × 10¹⁰.

**How it was read.** From the page image: PDF page 87 (book p. 77) was rendered with
`pdftoppm -f 87 -l 87 -r 140` and every number read there. The OCR text is unreliable for these tables: it
writes the raised decimal point as a hyphen, a bullet or a caret, drops it twice ("101" for 1·01, "136" for
1·36) and garbles the powers of ten. The YAML therefore carries the OCR string as `printed` with
`parse: none` and the value as read on the page; the checker proves only that the strings are in the OCR
text, and `build.py` checks that the twenty values average to the mean that Thomson prints (1.247 against
"1.24").

**Second hand.** The values are Thomson's quotients of other people's measurements (Townsend's diffusion
coefficients, Rutherford's and Zeleny's velocities); the measurements themselves are in other tables of the
chapter and were not typed.

**Check.** `python3 data/hist2-thomson-gases/check_typed_numbers.py` (8 of 8 strings found).

**Used by** evals/thermal/hist-ion-diffusion-charge.
