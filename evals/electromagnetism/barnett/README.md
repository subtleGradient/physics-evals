# electromagnetism/barnett

**What is asked.** Spin a piece of magnetic material and it becomes magnetized; reverse the magnetization
of a suspended rod and it turns. Both effects measure one number, the ratio of magnetic moment to angular
momentum in the material, written g′ in units of e/(2mₑ). The eval asks for g′ of five materials.

**Why it matters.** In 1915 magnetism was thought to be Ampère's molecular currents: electrons circling
in atoms. A circling charge has g′ = 1 exactly. Barnett's first measurement on steel gave half the expected
field, that is g′ near 2, and he said so; Einstein and de Haas, measuring the converse effect in the same
year, reported agreement with 1. Later work settled on values just below 2 for iron. The factor 2 is the
electron's spin, which the theory of 1915 did not contain.

**The data.**

| case | source | g′ | error | whose error |
|---|---|---|---|---|
| steel rod, 1915 | Barnett, Phys. Rev. 6, 239, eq. (13) and §29 | 2.27 (computed here from his printed field per unit speed) | 0.27 | ours: his printed 12 % scatter of a single set |
| Gd metal | arXiv:2211.02241, below Fig. 17 | 2.00 | 0.08 | the review's |
| Tb metal | the same | 1.53 | 0.17 | the review's |
| Dy metal | the same | 1.15 | 0.32 | the review's |
| FeCo nanogranules | the same | 1.76 | 0.11 | the review's |

Barnett's numbers were typed from the OCR text and read on the page images, because the OCR drops the
signs of exponents (it prints "3.1 X 107" for 3.1 × 10⁻⁷).

**What is not here.** The Einstein-de Haas experiment itself. The owner's files hold three modern papers
on it (a review without numbers, an ultrafast X-ray experiment that measures a lattice displacement, and a
levitated Nd-Pr-Fe-Co-B magnet with four values of g between 1.10 and 1.19). The levitated magnet is not
used: its expected value depends on the composition and the moments of two kinds of ion in an alloy, which
the paper takes from the literature, and the eval would be testing that input. Einstein and de Haas's own
paper and Barnett's later precise values are not in the files.

**What is scored by whom.**

| theory | answer | expected |
|---|---|---|
| status-quo | Landé g of the Hund's-rule ground state for rare earths; 2 for the iron group (orbital moment quenched) | pass; FeCo granules 2.2 standard errors low |
| classical-orbital-magnetism | 1 for every material | fail (Gd by 12 standard errors) |
| classical-electrodynamics | does not answer: the status quo's answer needs spin, which that theory lacks; its own answer is the row above | out of scope |

**Who is favoured by this eval existing.** Quantum mechanics with spin, so the status quo. The eval was
chosen because the classical answer is famous and wrong. The status quo's answer for the iron group is a
rule of thumb (complete quenching) and not a calculation; it is declared `postulated` and would fail a
precise measurement of iron (about 1.9), which is not in the files. The one precise iron-group number
that is printed, bulk FeCo at 1.916 without an error, is not scored.

**Does a verdict depend on the error that is ours?** No. Only the 1915 case carries an error chosen here
(12 %). With it halved the status quo's chi-squared rises from 6.1 to 9.0 for 5 cases (still a pass,
p = 0.11), with it doubled it falls to 5.4; the classical row fails in every variant, because gadolinium
alone is 12 standard errors from 1 with the review's own error. The eval is counted.

**Known weaknesses.**
- Five numbers, errors of 4 % to 28 %. Dysprosium cannot tell 1 from 4/3.
- The error of the 1915 case is ours (stated in `eval.yaml`, fixed before any theory was run).
- The four modern values are quoted from a review; the original papers were not seen.
- The inputs are labels and an atomic number. A table keyed on the atomic number is caught only by the
  five unscored materials.
