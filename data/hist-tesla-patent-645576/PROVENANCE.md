# data/hist-tesla-patent-645576

**Source.** N. Tesla, U.S. Patent 645,576, "System of transmission of electrical energy" (1900):
`Uploads/22_google-patents-electricity-radio-computing/US645576_1900_Tesla_transmission-system.pdf`
and `.html` (Google's OCR).

**What was typed** (`numbers.yaml`, by pk-eras, 2026-12-15): the particulars Tesla gives of his "model
plant": the capacity of the condenser, the inductance of the primary loop and of the whole primary
circuit, and the range of frequencies at which the primary circuit vibrated.

**How it was read.** The patent writes numbers in words. The phrases were found in the OCR text and read
on the rendered page images (pages 4 and 5 of the PDF). Because the numbers are words, the checker can
only find the phrases; that each phrase means the typed value is for a reader to confirm
("four one-hundredths of a microfarad" = 0.04 µF; "ten thousand centimeters" = 10⁻⁵ henry;
"two hundred and thirty thousand to two hundred and fifty thousand times per second").

**Check.** `python3 data/hist-tesla-patent-645576/check_typed_numbers.py`.

**Used by** evals/devices/hist-tesla-oscillator-frequency.
