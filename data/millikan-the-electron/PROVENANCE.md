# Millikan's test of Bohr's formula for the Rydberg constant (The Electron, second edition 1924, p. 214)

Source on this machine: `Uploads/19_gutenberg-history-of-physics-books/Millikan_The-electron-its-isolation-and-measurement-an_pg73297.htm`
(sha256 `8e4b61968ae458f69b8fd41e0dd6320325919955a9eb46482b97995eaed81e8b`), Project Gutenberg ebook 73297: R. A. Millikan,
*The Electron: its isolation and measurement and the determination of some of its properties* (University of Chicago Press;
"Published August 1917 / Second Edition October 1924" on the title page of the file). The scored numbers are those of
the second edition, and the eval is dated 1924.

All numbers are on printed page 214 (marker `[Pg 214]`), lines 9730-9750 of the .htm file. The formulas are images; the
numbers are in their `data-tex` attributes. To re-read:
`sed -n '9725,9752p' <file> | grep -o 'data-tex="[^"]*"'`.

Two misprints are kept as printed in the `printed` fields and corrected in the `value` fields. The charge appears as
"4,774 x 10^-10": that comma is the book's own misprint, in both editions (4.774 everywhere else). Millikan's computed
constant appears as "N = 3.280 x 10^7": a slip of the second edition or of its transcription; the observed value on the
same page is 3.2888 x 10^15, the text says they agree "within a fourth of 1 per cent", and the first edition prints the
exponent 15.

**The first edition prints different numbers.** Its scan is on this machine, in a folder this helper was not given and the
independent reviewer found: `Uploads/13_archive-org-original-classic-papers/1917_Millikan_The-Electron_book.pdf`
(sha256 `bfbcc6fd4a87ef2e8326b5064845597e3552685399db3c91e3339e0a8ac3c71d`), printed p. 210 = PDF p. 240, OCR text
(`..._ocr.txt`, sha256 `880c86ef2764b6d0ea427141e11b4482527c89a732ea7cf65b594e1a751949a8`) lines 11670-11696. In 1917:
observed N = 3.290 x 10^15; h = 6.545 x 10^-27, the mean of Millikan's 6.56 and Webster's 6.53; computed N = 3.294 x 10^15,
"within a tenth of 1 per cent". In 1924: observed 3.2888, h = 6.555 (Duane), computed 3.280, "within a fourth". The computed
value was 0.12 % above the observed one in 1917 and is 0.27 % below it in 1924. Both sets are in the data file; the
second edition's is scored, because it was typed and committed first and the rows were run on it before the first
edition was found. The scan of the second edition is not on this machine.

Nothing was typed from memory. The typing was checked against the file by the context that typed it;
the independent reviewer re-read the second-edition numbers in the file and the first-edition numbers on the page image.

## brownian_ne.yaml: Fletcher's nine drops (1911)

Table XIV of the second edition (printed pp. 154-155; .htm lines 7950-7997; the numbers of the table are plain text, one
cell per line, and the means are in `data-tex` attributes). The same nine rows are Table XIII of the first edition (printed
pp. 151-152; lines 9041-9104 of `1917_Millikan_The-Electron_book_ocr.txt` in `Uploads/13_archive-org-original-classic-papers/`,
where the OCR is legible for the last five rows and for the weighted mean). The two editions differ in one number used here:
the electrolysis value of N e is 2.896e14 in 1917 and 2.8896e14 in 1924. The eval uses the 1917 value as its input, because
it is the one contemporary with the measurement; the other is recorded. Typed by the context that built the eval; **a second
reader has not yet checked this file**.
