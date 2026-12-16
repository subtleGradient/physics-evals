# data/hist2-millikan-electron

**Source.** R. A. Millikan, *The Electron* (University of Chicago Press, 2nd edition, 1924); Project
Gutenberg ebook 73297:
`Uploads/19_gutenberg-history-of-physics-books/Millikan_The-electron-its-isolation-and-measurement-an_pg73297.htm`
(the file the first pass used for `data/hist-millikan-electron/`).

**What was typed** (by pk-eras2, 2026-12-15).
- `charge_ladder.yaml`: chapter IV, Table VII (the thirteen observed charges of one drop beside the multiples
  of 4.917), the sentence that says where 4.917 comes from, and the stated accuracy of a charge measurement;
  and, for the stop-watch drop of Tables IV and V, the speed of fall, the five speeds in the field and the
  speed taken as proportional to one captured ion.
- `brownian.yaml`: chapter VII, Table XIV (Fletcher's nine drops of 1911: √(Ne) × 10⁻⁷ and the number of
  displacements), Millikan's weighted mean and Ne, and the electrolytic value he compares with.

**How it was read.** The HTML is proofread text with formulae as TeX in image attributes; the shared checker
reads those. The scan of the first edition (1917) is also on the machine
(`13_archive-org-original-classic-papers/1917_Millikan_The-Electron_book.pdf`); what was compared with it
is noted at the end of this file.

**Check.** `python3 data/hist2-millikan-electron/check_typed_numbers.py`.

**Used by** evals/thermal/hist-brownian-charge-per-mol and evals/quantum/millikan-charge-quantization.

**Compared with the scan of the first edition (OCR text of the 1917 book, lines 9070-9106).** The legible
rows of the table agree (…84; 1.78S [1.785], 411; 1.65, «5 [85]); "1,735 displacements", "√Ne = 1.698 × 10⁷"
and "Ne = 2.88 × 10¹⁴" agree. **One difference:** the first edition prints the electrolytic value as
"2.896 × 10¹⁴", the second edition (used here) as "2.8896 × 10¹⁴". They differ by 0.2 %, a tenth of the error
of the eval; Millikan's remark that the agreement is "about as good as one-half of 1 per cent" fits the
first edition's number (0.55 %) better than the second's (0.33 %). The second edition's number is the input
because it is the text that was typed and checked; the eval's README says so.

**Table VII on the page image.** The first edition's Table VII is on p. 75 of the book (PDF page 94 of the
scan). It was rendered (`pdftoppm -f 94 -l 94 -r 170`) and read by pk-eras2 on 2026-12-15: the thirteen
observed charges are 19.66, 24.60, 29.62, 34.47, 39.38, 44.42, 49.41, 53.91, 59.12, 63.68, 68.65, 78.34, 83.22,
as typed from the second edition. The OCR text of the scan has "83.23" for the last and "39.50" for the
multiple 29.50; the page image has 83.22 and 29.50.

**Table V and the paragraph after it on the page images.** Pages 69 and 70 of the first edition (PDF pages
89 and 90) were rendered and read: the speeds .04196, .02390, .01505, .006144, .03264, the column of captured
charges (.00903, .00885, .00891, .00891, .00880, .00880, .00891), "proportional to the velocity .00891",
"v₁ = .5222/13.595 = .03842", "v₁ + v₂ = .03842 + .04196 = .08038" and "Dividing this by 9 we obtain .008931"
are as typed. Table V prints .5222/21.5 = .02390 in its second line and .5222/21.85 = .02390 in its last;
21.85 is the one that gives .02390, and the speed is what is used.
