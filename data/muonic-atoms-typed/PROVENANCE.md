# data/muonic-atoms-typed

Numbers typed by hand on 2026-12-15 (context pk-proton) from six PDFs in the owner's folder
`~/Uploads/11_arxiv-subatomic-data-papers`. No number is from memory. Each entry of
[lamb_shifts_and_radii.yaml](lamb_shifts_and_radii.yaml) carries the file, the PDF page and the printed text.
The text layer was read with `pdftotext -layout`; Eq. 37 to 39 of the review, whose text layer is
garbled, were read from a rendering of the page (`pdftoppm -r 110 -f 17 -l 17`).

| short name | file | sha256 | what was taken |
|---|---|---|---|
| codata2022 | `CODATA-2022_2409.03787.pdf` | f8f6109053b4c8188cbaf96948b75bf251aa26a3976aef9de1901cf1c4391b1f | Table XIV items C1, C3 (p. 21): the measured Lamb shifts of muonic hydrogen and deuterium; Table XV rows p, d (p. 21): theory coefficients; Table XVI column 'No muonic atom data' (p. 22): r_p, r_d from electronic spectroscopy alone |
| antognini | `muonic-hydrogen_proton-structure_review_Antognini_2205.10076.pdf` | 715e3f5f38d4a7d099f657f815d03a46ba0680f832c5f9d16c23994f4fad3908 | Eq. 37 (the same measured Lamb shift), Eq. 38 (theory, term by term), Eq. 39 (p. 17) |
| mainz | `proton-radius_Mainz-A1_PRL2010_1007.5076.pdf` | 3dbb0924422cea2b772b97ea3a32774619e4dbca6f838643c0263fabf09ce12e | the charge radius with four error components (p. 1, p. 4); the CODATA 2006 radius as quoted on p. 4 |
| prad2 | `proton-radius_PRad-II-proposal_with-PRad-results_2009.10510.pdf` | 4b339e5c15ac315ef956e5404cf9ab25734fc0467762368439f562389f9b0c1a | the PRad radius with statistical and systematic error (p. 2, p. 5) |
| pohl2016 | `deuteron-radius_atomic-D-spectroscopy_Pohl_1607.03165.pdf` | 17f7adefb2adc8a4ffc1fb5179b7aa04ebbc3fb479ad55b62105bb27de4dae4a | the CODATA 2010 radius (Eq. 2, p. 1) and the hydrogen-spectroscopy-only radius of the same adjustment (Eq. 6, p. 2) |
| he3 | `muonic-helium3_CREMA_2305.11679.pdf` | b105dc3c9f84e58026bf79428e24f43d6e02c58cfb26d9ef9b2cc4b0640d4bc7 | the measured Lamb shift of the muonic helium-3 ion (Eq. 11, and Eq. 14, p. 5), the theory formula (Eq. 16, p. 5), the helion radius from electron scattering as quoted (p. 5), the convention (Eq. 23, p. 7) |

Secondary printings. Three radii are typed from a paper that quotes them, because the original is not on
this machine: CODATA 2006 (from the Mainz letter), CODATA 2010 and its 'Adjustment 8' (from Pohl et al. 2016),
PRad 2019 (from the collaboration's own PRad-II proposal). They are used only in the eval that is not counted.
A fourth, the helion radius from electron scattering (Sick 2014), is typed from the CREMA paper that quotes it
and is the input of atomic/muonic-helium3-lamb-shift.

Two printed values of the helium-3 Lamb shift. The paper prints 1258.612(86) meV from its three measured
transitions alone (Eq. 11) and 1258.598(48)(3) meV after replacing the measured 2P fine splitting by the
calculated one (Eq. 14, the value of the abstract). The first is the target: it contains less theory. The
choice moves nothing (the eval's error is 5.7 meV, from the input radius).

Which numbers are measurements, which are adjustments of measurements and which are theory is said per
entry (`what:`). The theory coefficients of CODATA's Table XV are read by the evals for one purpose only:
the slope dE/dr = 2 C r that turns the printed uncertainty of an input radius into an uncertainty in meV.

Not typed: the radii of the three later hydrogen measurements that the PRad-II proposal mentions (its
refs. 9-11) are not printed there with numbers; Fig. 1 of CODATA 2022 and Fig. 1 of Pohl et al. 2016 show
earlier values as points only. Nothing was read off a figure.

A misprint in the source, on which the counted verdict rests. CODATA 2022 prints the electron-only proton
radius twice and differently: Table XVI, p. 22, has `0.8529(43) [51 × 10⁻⁴]`; the running text of p. 3 has
`0.8529(13) [51 × 10⁻⁴]`. The table's (43) is used. Two checks: the relative uncertainty printed at both
places is 51 × 10⁻⁴, and 0.8529 × 51 × 10⁻⁴ = 0.0043; and the paper states twice that the electronic value
exceeds the muonic one, 0.840 60(66), by 2.8 σ, which is (0.8529 − 0.8406)/hypot(0.0043, 0.00066) = 2.83,
whereas (13) would give 8.4. With (13) as the input error the status quo would fail the counted eval; with
(43) it passes marginally. Found by the reviewer audit-evals-a while re-reading.

Checked by: audit-evals-a re-read every number of the file against the five PDFs on 2026-12-15 before the
red commit and found them identical; the note above is his. The three helium-3 entries were added after that
reading and are to be re-read.
