# data/muon-g2

Numbers typed on 2026-12-15 from three PDFs in `~/Uploads/11_arxiv-subatomic-data-papers/`, read with
`pdftotext -layout` (born-digital PDFs, no OCR):

| file | what was taken |
|---|---|
| `muon_g-2_Fermilab_127ppb_PRL2025_2506.03069.pdf` | the experimental world average and the Fermilab combination (abstract, p.2 of the PDF) |
| `muon_g-2_Fermilab_final-report_2026_2606.17323.pdf` | the same world average with its statistical, systematic and external parts (p.51) |
| `muon_g-2_Theory-Initiative_white-paper_2025_2505.21476.pdf` | the pieces of the Standard Model value (Table 1, p.8), the 2020 values (Table 33, p.170), the two-pion contributions by experiment (Table 5, p.59) |

Each entry of `typed.yaml` holds the value, the page and the exact printed string.
`python3 data/muon-g2/check_typed_numbers.py` finds each string on its page (17 of 17 on 2026-12-15). A
string match shows that the digits are on the page, not that they were put in the right field; an
independent reader should compare the `where` lines with the tables.

The white paper's numbers are calculations, not measurements. They are in this directory because the
README of `particle/muon-anomaly` quotes them and because the theories' parameter files must agree with
them; no theory reads this directory (the sandbox does not show it).

The HEPData records of the Brookhaven measurements (`~/Uploads/05_hepdata-muons-leptons/ins500172`,
`ins533384`, `ins552899`) are superseded by the world average above, which includes them; they are not
used.
