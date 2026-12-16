# data/muonic-atoms

Numbers typed on 2026-12-15 from seven PDFs in `~/Uploads/11_arxiv-subatomic-data-papers/`, read with
`pdftotext -layout` (born-digital PDFs, no OCR):

| file | what was taken |
|---|---|
| `CODATA-2022_2409.03787.pdf` | measured Lamb shifts of μH, μD, μ⁴He⁺ (Table XIV, p.21); the theory coefficients E_QED, C, E_NS (Table XV, p.21); radii with and without muonic data (Table XVI and text, p.22); r_d² − r_p² (Eq. 69) |
| `muonic-helium3_CREMA_2305.11679.pdf` | measured Lamb shift of μ³He⁺ (Eq. 14), its theory (Eq. 16), the electron-scattering helion radius (p.5), the muonic helion radius (Eq. 17) |
| `proton-radius_Mainz-A1_PRL2010_1007.5076.pdf` | the proton radius from e–p scattering (p.4) and the Q² range (p.1) |
| `proton-radius_PRad-II-proposal_with-PRad-results_2009.10510.pdf` | the PRad radius (p.5) and Q² range (p.3), as quoted by the PRad-II proposal; the PRad paper itself is not on this machine |
| `deuteron-radius_atomic-D-spectroscopy_Pohl_1607.03165.pdf` | H-spectroscopy proton radius as of 2011 (Eq. 19, p.5), CODATA-2010 value (Eq. 2, p.1), D-spectroscopy deuteron radius (Eq. 20, p.6), the isotope shift (Eq. 5, p.1), the muonic deuteron radius of 2016 (Eq. 3, p.1) |
| `muonic-deuterium_n2-levels_theory_Krauth_1506.01298.pdf` | the e–d scattering deuteron radius (Eq. 3, p.1) |
| `muonic-hydrogen_proton-structure_review_Antognini_2205.10076.pdf` | second reading of the μH Lamb shift and the review's muonic proton radius (p.17) |

Each entry of `typed.yaml` holds the value, the page and the exact printed string.
`python3 data/muonic-atoms/check_typed_numbers.py` finds each string on its page (29 of 29 on 2026-12-15).

Things a second reader should check, because a string match cannot:

- Table XV of CODATA 2022 is matched as one string per row ("206.034 4(3) −5.2259 0.0289(25)"), so the
  order of the three columns (E_QED, C, E_NS) is what is relied on; the column heads are on the same page.
- The e–d scattering radius 2.130(10) fm and the electron-scattering helion radius 1.973(14) fm are
  quoted by the muonic papers from Sick's analyses; the original analyses are not on this machine.
- "0.8529(43)" and "2.1326(17)" are in the column headed "No muonic atom data" of Table XVI, and
  "2.1362(63)" is in the running text below it ("without the isotope shift data, the electronic-only
  value for the deuteron radius is rd = 2.1362(63)").
- Eq. (38) of the Antognini review (the theory of the μH Lamb shift) is set as a braced display that
  pdftotext garbles; it was not used. The theory coefficients are CODATA's.

Masses of the muon and the nuclei are read by `evals/atomic/_muonic.py` from
`data/codata-2022/codata_allascii.txt`, not typed.
