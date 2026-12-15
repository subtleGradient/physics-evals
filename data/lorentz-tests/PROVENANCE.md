# Lorentz-invariance and free-fall tests — numbers typed from papers

Every file here was typed by hand on 2026-12-15 from a PDF supplied by the repository owner
(`Uploads/35_reference-pdfs-3/` and `Uploads/38_reference-pdfs-4-invalidation-suite/`), read with
`pdftotext -layout`. Each number carries the page, table or equation it came from as a comment or
a `where:` field. Nothing here was typed from memory. The typing is checked by machine: `python3 evals/lorentz/check_typed_numbers.py` rebuilds each
table row as the paper prints it from the YAML values and finds it in the text extracted from the
PDF (96 of 96 entries). The YAML and the patterns were written by the same context; the files
**have not yet been checked by a second reader**, as docs/PROCESS.md requires.

| file | paper | what is taken |
|---|---|---|
| `herrmann2009.yaml` | arXiv:1002.1284v1 (Phys. Rev. D 80, 105011) | Robertson–Mansouri–Sexl fit (Sec. II B), the ten sidereal modulation amplitudes (Fig. 4 caption), SME Table I, geometry of Table III |
| `nagel2015.yaml` | arXiv:1412.6954v2 | Table 1: κ̃e−, κ̃o+, κ̃tr; geometry from the caption of Supplementary Table 3 |
| `botermann2014.yaml` | arXiv:1409.7951v1 | Table I: two rest frequencies, two laser frequencies, error budget; Eq. (4) |
| `pruttivarasin2015.yaml` | arXiv:1412.2194v2 | Table I: four uncorrelated combinations of the electron tensor; date and place of the run |
| `sanner2019.yaml` | arXiv:1809.10742v1 | Table 2: four uncorrelated combinations (and the correlated components, unused) |
| `vasileiou2013.yaml` | arXiv:1305.3463v1 | Table I (redshifts, κ1, κ2), Table V (limits on E_QG with intrinsic effects), Table III (total dispersion, unused in scoring) |
| `free_fall.yaml` | arXiv:0712.0607v1, arXiv:2209.15487v1 | Eötvös parameters of Be–Ti towards the Earth (abstract) and towards galactic dark matter (p.4), and of Ti–Pt alloys (Eq. 5); test-body materials |

Checks that the typed numbers are self-consistent (run `python3 evals/lorentz/check_reductions.py`):

- Botermann: ε recomputed from the four frequencies is 1.5e-9 ± 2.3e-9, as published.
- Vasileiou: κ1 and κ2 recomputed from the redshifts with Ω_M = 0.272 agree with Table I to the printed digits.
- Schlamminger: baryon number per atomic mass unit of Be and Ti recomputed from the IAEA table gives 0.99865 and 1.001077 (printed: 0.99868 and 1.001077).
- Herrmann: a fit of the ten amplitudes to the constant CMB-velocity pattern gives (3 ± 7)e-12 for the published (4 ± 8)e-12.

Known oddities in the sources, kept as printed and flagged in the files:

- 1002.1284 prints the right ascension of the CMB apex as 100°; the declination (−7°) is right, the
  right ascension is not (the apex is near 11 h). No file on this machine gives the dipole direction.
- The printed Table III of 1002.1284 has the opposite sign to the geometry (and to the paper's own
  Table II) in the four amplitudes that are odd in declination.
- The κ̃e− errors of 1002.1284 Table I are about 1.6 times smaller than the amplitude table of the
  same paper implies; they are not used for scoring.
