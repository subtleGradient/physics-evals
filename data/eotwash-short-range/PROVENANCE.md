# Eot-Wash short-range tests of the inverse-square law: numbers typed from two papers

Typed by hand on 2026-12-16 (context pk-gravity2b) from two PDFs supplied by the repository owner
under `Uploads/03b_arxiv-gravity-tests-lorentz-extra-dims/extra-dimensions/`, read with `pdftotext`.
Every number carries its page and the sentence it comes from as a comment or a `where:` field.
Nothing was typed from memory. **Nothing was read off a figure**: both papers publish their
exclusion curves |alpha|(lambda) only as figures (Kapner et al. Fig. 6; Lee et al. Fig. 5, bottom;
Lee et al. refer to Supplemental Material for numerical values, which is not on this machine). Only
the points of the curves that the text states in words are used.

| file | paper | what is taken |
|---|---|---|
| `limits.yaml` | arXiv:hep-ph/0611184v1 (Phys. Rev. Lett. 98, 021101), `crit__hep-ph_0611184.pdf`, sha256 `101b2fd58292ea2d6e840cadf13bda6170e8ad3301a1f3e828704e09260a52b4` | p.1: range of separations; p.4: chi2 of the Newtonian fit, the best Yukawa fit, the 95% limits lambda <= 56 um at abs(alpha) = 1 and R <= 44 um at alpha = 8/3, M* >= 3.2 TeV |
| `limits.yaml` | arXiv:2002.11761v1, `crit__2002.11761.pdf`, sha256 `b40d1ac6a6813f7a3183d817f46f0a8966463aec374b8760455393fff52b9e12` | p.1: range of separations; p.4: chi2 of the Newtonian fit, the scan; p.5: the 95% limit lambda < 38.6 um at abs(alpha) = 1, the best-fit range, the quoted consequences |

Machine check: `python3 evals/gravity/short-range-inverse-square/check_typed_numbers.py` finds each typed
number, as the paper prints it, in the text extracted from the PDF. The YAML and the patterns were written by the
same context; **not yet checked by a second reader**.

Who is favoured by this file existing: the inverse-square law (both papers report null results). The
eval built on it names under `selected_for` the rival rows written together with it.
