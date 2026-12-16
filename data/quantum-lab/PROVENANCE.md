# data/quantum-lab

Numbers typed from papers for the single-particle evals of the quantum pack (`evals/quantum/`: compton-shift, photoelectric-h, franck-hertz, stern-gerlach, quantum-hall, quantum-hall-universality, and the interference evals). Typed by the helper context `pk-interference` on 2026-12-15 from the owner's upload; nothing here is from memory.

Every typed value is a mapping `{value, printed}`, where `printed` is the string as it stands in the text of the source. `python3 data/quantum-lab/check_typed_numbers.py` finds every such string in the source (the OCR text supplied with the scans, or `pdftotext` of an arXiv PDF) and compares its digits with the value. A second reader is still needed: the same context wrote the values and the quotations.

| file | source in the upload | what was typed | how it was checked beyond the script |
|---|---|---|---|
| compton1923.yaml | 13_archive-org-original-classic-papers/1923_Compton_x-ray-scattering_PhysRev-21-483_full-issue (OCR text and PDF) | Mo K-alpha primary and scattered wave-length at 90 degrees (journal p. 495); Table I, gamma rays at 0, 45, 90, 135 degrees (p. 496) | PDF pages 15 and 16 rendered with pdftoppm and read. The OCR lost the angle column of Table I; the angles are from the image. |
| millikan1916.yaml | 13_…/1916_Millikan_photoelectric-h_PhysRev-7-355_full-issue (OCR text and PDF) | slope of the volt-frequency line for sodium and its uncertainty (journal p. 374); Table II, nine slopes (p. 375) | PDF page 95 rendered and read. The OCR dropped the decimal point in four rows of Table II ("414" for 4.14) and the exponent 10^-15; the values are those of the image, and the entries are marked `ocr_garbled`. Page 94 was read in the OCR text only. |
| loparco2016.yaml | 12_arxiv-tabletop-classic-experiments/compton-photoelectric/photoelectric-h-over-e-lab_1611.04310.pdf | Table I (LED frequencies), the fitted slope and its error from Fig. 4 | pdftotext with and without -layout. The text of the paper gives 405 nm for the violet LED where Table I gives 403(6); the eval uses the frequencies of Table I. |
| franck_hertz1914.yaml | 13_…/1914_Franck-Hertz_VerhDPG-vol16_full-volume (OCR text and PDF) | the range 4.8 to 5.0 V and the adopted 4.9 V (journal p. 463); the resonance line 253.6 (p. 467) | PDF page 477 rendered and read. |
| gerlach_stern1922.yaml | 13_…/1922_Gerlach-Stern_ZPhys-vol9_full-volume (OCR text and PDF); 12_…/stern-gerlach/SG-history_Pakvasa_1805.09412.pdf | "two discrete beams", "no undeflected atoms" (journal p. 351); the table of observed and calculated deflections and the 10 per cent (pp. 354-355); the ground level of silver (Pakvasa p. 4) | PDF pages 361 and 362 rendered and read. The table prints the third figure of each deflection as a subscript (0,10₃; 0,11₁; 0,14₅), which the OCR lost or garbled; row II is garbled altogether in the OCR ("0.21 O15 0,14, ,") and was typed from the image. |
| quantum_hall.yaml | 12_…/quantum-hall/QHE-thirty-years_von-Klitzing_1102.5250.pdf; 12_…/quantum-hall/graphene-vs-GaAs-comparison_Janssen_1202.2985.pdf | Table 1, nine values with errors; the graphene-GaAs difference and its uncertainty | pdftotext. The caption of von Klitzing's Table 1 prints 25818.807 where the table's last row has 25 812.80700; the caption is a misprint and is not used. |

Not used, and why: the two modern Franck-Hertz papers in the upload (physics/0106029, physics/0402012) print no spacing with an error; the two Compton laboratory papers (arXiv:1801.07786, 1711.06510) measure polarisation asymmetries, not the shift of wave-length.

## Figure readings

Two evals have targets that no paper prints. They are read off figures by scripts kept here, so that anyone can rerun the reading; the YAML values are typed from the scripts' output.

| file | source | what was typed from the text | what was read off a figure, and how |
|---|---|---|---|
| bach2013.yaml | 18_arxiv-quantum-foundations-papers/matter-wave-double-slit/Bach-2013_controlled-double-slit-electrons_1210.6243.pdf | electron energy, slit width and separation, mask distance (p. 3) | `digitise_bach_fig2.py`: the spacing of the maxima of panel P12 and the half-maximum width of panels P1 and P2 of Fig. 2 (bitmaps on p. 7), in pixels. The images are false-colour and saturated; the script uses unsaturated rows, and the YAML records how far other choices move the width. |
| juffmann2012.yaml | 18_…/matter-wave-double-slit/Juffmann-2012_single-molecule-buildup_1402.1867.pdf | masses (p. 8), grating period and distance to the screen (p. 13), width of the velocity band (p. 11) | `digitise_juffmann_fig4.py`: positions of the first-order maxima in Fig. 4c and 4d against the axis ticks. The velocity band (160 to 140 m/s) was read by eye from the axis labels of Fig. 4a,b level with the dashed box. |

Both evals are `counts: false` for this reason.
