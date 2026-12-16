# data/quantum-hall

One file, `janssen2012.yaml`: the direct comparison of the quantised Hall resistance of an epitaxial-graphene device with
that of GaAs/AlGaAs devices at the National Physical Laboratory and the BIPM.

Source on this machine: `~/Uploads/12_arxiv-tabletop-classic-experiments/quantum-hall/graphene-vs-GaAs-comparison_Janssen_1202.2985.pdf`
(arXiv:1202.2985v1). Read with `pdftotext -layout`. Typed by `pk-cross` on 2026-12-16 (UTC). Nothing is from memory.
Re-read by a second reader (audit-evals-a, 2026-12-15 PST): every number identical to the PDF.

| number | value | where |
|---|---|---|
| the difference, weighted mean | (−4.7 ± 8.6) × 10⁻¹¹ | PDF page 24, Sec. 7 |
| combined standard uncertainty | 8.7 × 10⁻¹¹ | PDF page 24; abstract, page 1; Table 4 (87 pΩ/Ω), page 23 |
| uncertainty budget | 86, 11, 10, 6, <1 pΩ/Ω | Table 4, PDF page 23 |
| device table (mobility, carrier density) | PTB2 40 T⁻¹, 4.6; LEP 50, 5.1; GR9 0.75, 4.6 (10¹¹ cm⁻²) | Table 2, PDF page 13 |
| magnetic fields | graphene 14 T; PTB2 9.5 T; LEP 10.5 T | PDF page 24 |
| temperatures | graphene 0.3 K, GaAs 1.5 K | figure caption, PDF page 12 |
| year of first publication | 2011 (the paper's Ref. [20], New J. Phys. 13, 093026) | reference list, PDF page 27 |

Things a checker should know:

- The individual comparison points are in Fig. 13 only. The eval scores the printed weighted mean, which combines the
  graphene device against PTB2 (most points) and against LEP (one point).
- Table 2's column heads are broken by the text extraction (the unit T⁻¹ of the mobility lands on another line); the
  mobility is not used by the eval's score.
- The graphene carrier density of 4.6 × 10¹¹ cm⁻² is the low-field value; the paper explains (page 6 and after) that in
  graphene on SiC the density rises with the field, which is why the plateau is so wide.
- The other two files of the folder (von Klitzing's review arXiv:1102.5250 and the graphene resistance standard
  arXiv:1504.06511) were not used.
