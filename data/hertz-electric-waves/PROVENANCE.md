# Hertz's velocity of electromagnetic action in air (1888)

Source on this machine: `Uploads/21_archive-org-history-of-physics-computing/1893_Hertz_electric-waves_ocr.txt`
(sha256 `6caeacfb2b614b8f83e252ad3ff53f754e502f5ae6c667355316710aae1f142c`), the OCR text of the scan
`1893_Hertz_electric-waves.pdf` (sha256 `9e40326675c8d2e4e46f9f63fb416ea4c88ab0ffef584cffac1b66b0a9eb2d66`) in the same
folder: Heinrich Hertz, *Electric Waves, being researches on the propagation of electric action with finite
velocity through space*, translated by D. E. Jones (Macmillan, 1893). Nothing was typed from memory.

| number | OCR lines | printed page |
|---|---|---|
| half period 1.4 hundred-millionths of a second | 5968-5971 | 109 |
| half wave-length in the wire 2.8 m; 200,000 km/s in wires | 6181-6195 | 113-114 |
| conclusions 1 to 4: reversal every 7.5 m, ratio 75 : 47, 4.5 m, 320,000 km/s, the bounds | 7084-7117 | 120-121 (page 121 is PDF page 145 of the scan) |
| Hertz's judgment of this experiment in 1892 (the period overestimated by sqrt 2; the difference of velocities not correct) | 886-890, 902-904, 944-947 | 9-10 (Introduction) |
| his judgment of the later reflection experiment (paper VIII) | 1009-1012, 1103-1106 | 11-13 (Introduction) |

How to re-read: `sed -n '7084,7117p' <file>`. The OCR prints the square-root sign of the Introduction's "ratio of sqrt(2) : 1" as ">s/2:l" (line 888); it is read here as the square root of two,
which is also what the arithmetic of the passage requires, and has not been compared with the page image. The OCR writes decimal points as hyphens or apostrophes ("7-5 metres",
"4'7 metres", "1-4 hundred-millionths") and doubles every space. The typing was checked against the OCR text by the context that typed it. The independent reviewer (audit-evals-a)
re-read the numbers in the OCR text and, for conclusions 3-4 and the bounds, on the page image (PDF page 145);
the Introduction's quotations have been compared with the OCR text only (`review/typed_numbers_checked_3.md`, rows 40-41).

The table of interference signs that precedes the conclusions (OCR lines 6880-7075) is a grid of +, 0 and - marks that the OCR
has scrambled into one symbol per line; it is not used.
