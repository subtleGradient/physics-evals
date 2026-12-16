# Numbers typed from Newton's Principia

Source on this machine: `Uploads/19_gutenberg-history-of-physics-books/Newton_Newton-s-Principia_pg76404.htm`
(sha256 `c32125282b5936f624c39912827c421093f5c71e92a10b3444e6b85e5bbe0e69`), Project Gutenberg ebook 76404:
*The Mathematical Principles of Natural Philosophy*, translated by Andrew Motte, the American edition of 1846
(title page, line 309 and 345 of the file). The translation is of the third Latin edition of 1726 (line 2443).
Not vendored (2 MB); the three small YAML files here hold everything the evals use. Nothing was typed from memory.

| file | what | where in the .htm | printed page |
|---|---|---|---|
| phenomena.yaml | periods and distances of Jupiter's four satellites (Borelli, Townly, Cassini twice, Pound) | Book III, Phenomenon I, lines 20154-20243 | 386-387 |
| phenomena.yaml | periods and distances of Saturn's five satellites (Cassini) | Phenomenon II, lines 20260-20289 | 387 |
| phenomena.yaml | periods and mean distances of the six planets (Kepler, Boulliau) | Phenomenon IV, lines 20361-20435 | 388-389 |
| moon_test.yaml | lunar distance according to six astronomers, sidereal month, circumference of the Earth, seconds pendulum at Paris, fall in one second | Book III, Proposition IV, lines 20584-20628 | 391-392 |
| sound.yaml | density ratios, barometer height, seconds pendulum, measured speed of sound | Book II, Scholium to Proposition L, lines 19373-19429 | 368-369 |

How to re-read: the tables are HTML tables, one cell per line; mixed fractions are SVG images whose TeX is in the
`data-tex` attribute (`5\tfrac{2}{3}`). `sed -n '20154,20206p' <file> | sed 's/<[^>]*>//g'` shows the Jupiter table.
Decimal commas of the original ("5,52") are typed as points. `python3 data/principia/check_typed_numbers.py` looks for every
typed number in the stated line range of the source (it needs the upload) and was run by the context that typed them;
they were then re-read in the source by the independent reviewer (audit-evals-a): all match
(`review/typed_numbers_checked_3.md`, rows 17-26).

Known oddities of the source, left as printed: Proposition IV says "the mean distance of 60 diameters" where the sense and the
Latin are semi-diameters; the rows "From the periodic times" are Newton's computed values and are kept in the files but never scored;
Pound's first and second satellites are stated to be computed from the periods and are not data.

Year assigned to the evals built on these numbers: 1726 (the edition whose tables these are; the observations
themselves run from Kepler's (before 1630) to Pound's of 1719, and the measured speed of sound was changed between editions).
