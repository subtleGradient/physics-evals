# PDG 2022 compilations of hadronic cross sections and of R

| file | content | source |
|---|---|---|
| `rpp2022-hadronicrpp_page1001.dat` | R = σ(e⁺e⁻ → hadrons)/σ_point(μ⁺μ⁻) against centre-of-mass energy: 1400 points, 0.3–188.7 GeV, dated 12.08.2019 in the file | Particle Data Group, "Plots of cross sections and related quantities", Review of Particle Physics 2022 (R. L. Workman et al., PTEP 2022, 083C01); compilation by the COMPAS group (IHEP Protvino) and HEPDATA (Durham), described in Ezhela, Lugovsky & Zenin, arXiv:hep-ph/0312114 |
| `rpp2022-pp_total.dat` | total pp cross section against laboratory momentum, 289 points | same review, "Total and elastic cross sections", COMPAS group |
| `rpp2022-pbarp_total.dat` | total p̄p cross section against laboratory momentum, 444 points | same |

Copied unmodified on 2026-12-15 from the owner's upload
`27_pdg-hadronic-cross-sections-rratio/hadronic-xsections/` (a mirror of
<https://pdg.lbl.gov/2022/hadronic-xsections/>). Checksums are recorded in each
eval's `eval.yaml`.

Reading notes (each is a choice made here, not by the PDG):

- `hadronicrpp`: the layout is the Fortran format printed at the end of the file.
  A line with a blank energy adds one more point-to-point systematic source to
  the point above it; 49 points have more than one source.
- `hadronicrpp`: for the publication coded `ANASHIN 18A` (KEDR, Phys. Lett. B 788,
  42) the column headed `sys(ptp,%)` holds the absolute systematic uncertainty of
  R (0.04–0.16), not a percentage. The paper is not on this machine; the reading
  rests on internal evidence (a 0.04% systematic error on a hadronic cross
  section is impossible; 0.04/2.2 = 1.8% is the size KEDR quote) and should be
  checked against the paper's Table 1 by whoever has it.
- `pp_total`, `pbarp_total`: `SY_ER` is a percentage; a trailing `W` in the
  reference column marks points the PDG flags (see the eval README).
