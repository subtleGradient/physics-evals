# Neutron skins of 208Pb and 48Ca from parity-violating electron scattering: numbers typed from two papers

`prex_crex.yaml` was typed by hand on 2026-12-15 from two PDFs supplied by the repository owner, read with
`pdftotext -layout`. Nothing was typed from memory.

| nucleus | paper (sha256 of the PDF) | what is taken, and where it is printed |
|---|---|---|
| 208Pb | PREX Collaboration, arXiv:2102.10767v2, `Uploads/35_reference-pdfs-3/2102.10767_PREX-II-Pb208-neutron-skin.pdf` (`712624888847ed9f0ee561f8917bd8b7dfc7d35405bbfcec3e46c0d1355fbf5e`) | Rn − Rp = 0.283 ± 0.071 fm: abstract (p.1) and Table III (p.5), the combination of PREX-1 and PREX-2. Also typed, not used: PREX-2 alone, 0.278 ± 0.078 (exp.) ± 0.012 (theo.) fm (p.5). |
| 48Ca | CREX Collaboration, arXiv:2205.11593v2, `Uploads/35_reference-pdfs-3/2205.11593_CREX-Ca48-weak-form-factor.pdf` (`297286b238b5be12b3fec962a90e9fffb3f9a5d3cb62d75f75363423fc91c4cc`) | Rn − Rp = 0.121 ± 0.026 (exp) ± 0.024 (model) fm: abstract (p.1) and Table III (p.5). |

Z and N of the two nuclei (82, 126 and 20, 28) are not printed as numbers in the papers; they are what
"208Pb" and "48Ca" mean.

To re-read: `pdftotext -layout <pdf> - | grep -n "Rn − Rp"`. A machine check that the strings are on the stated pages:
`python3 data/neutron-skins/check_typed_numbers.py`. The typing was compared with the extracted
text by the context that typed it and **has not yet been checked by a second person**, as docs/PROCESS.md requires.
