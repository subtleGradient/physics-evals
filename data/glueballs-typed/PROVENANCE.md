# Glueball masses: lattice results and experimental candidates (owner: pk-qcd)

`typed.yaml` holds every number, each with the PDF it was read from (path under `~/Uploads` and
sha256), the page of the PDF, where on the page, and the string as `pdftotext -layout` prints it.
The PDFs are born-digital (arXiv and pdg.lbl.gov), not scans; no OCR is involved. Two pages were
also opened as images to check the column assignment: Athenodorou and Teper p. 47 (Table 18: the
columns are P=+,C=+ | P=−,C=+ | P=+,C=− | P=−,C=−; printed page number 46) and the PDG listing of
the η(2370), p. 1.

    python3 data/glueballs-typed/check_typed_numbers.py      # 33 of 33 printed strings found (2026-12-15)

A string match shows that the digits are on the page, not that they were put in the right field;
an independent reader should still compare the YAML with the PDFs.

Used by `evals/particle/glueball-spectrum` (the candidates are targets) and
`theories/lattice-qcd` (the 2020 lattice masses are declared parameters). The 1999 and 2006
lattice results are typed for the comparison table in the eval's README and are used by no code.

One thing found while typing: the PDG review (p. 10) prints the η(2370) mass as "2317±9 MeV";
the listing it summarizes has 2377 ± 9. The listing is used.
