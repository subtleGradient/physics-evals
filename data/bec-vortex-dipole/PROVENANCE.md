# Vortex dipoles in a trapped Bose-Einstein condensate: numbers typed from one paper

`middelkamp2011.yaml` was typed by hand on 2026-12-15 from the text (not the figures) of

S. Middelkamp, P. J. Torres, P. G. Kevrekidis, D. J. Frantzeskakis, R. Carretero-González, P. Schmelcher,
D. V. Freilich and D. S. Hall, "Guiding-center dynamics of vortex dipoles in Bose-Einstein condensates",
arXiv:1104.0092v1; Phys. Rev. A 84, 011605(R) (2011).

The PDF was supplied by the repository owner:
`Uploads/35_reference-pdfs-3/1104.0092_Middelkamp-Freilich-Hall-vortex-dipole-dynamics.pdf`,
sha256 `beee0fdd9ed7078fffaaff81f60be6fb3204e926f3bf535fce8e37285c089255`. It was read with `pdftotext`.

| what | value | page |
|---|---|---|
| species, state | 87Rb, F = 1, mF = −1 | p.1, right column |
| trap frequencies | 2π × 35.8(2) Hz radial, 2π × 101.2(5) Hz axial | p.1, right column |
| Thomas-Fermi radius | ∼ 17 µm (tilde, no error) | p.1, right column |
| atom number | ∼ 6 × 10⁵ (not used) | p.1, right column |
| measured equilibrium separation | 0.432(17) R⊥, quoted from Freilich et al., Science 329, 1182 (2010) | p.2, right column |
| measured oscillation frequency | 1.66(5) Ω̄₀ | p.3, left/right column |
| authors' model: b, separation, frequency | 1.35, 0.436 R⊥, 1.52 Ω₀ (not scored) | p.2 and p.3 |

To re-read: `pdftotext -f 1 -l 3 -raw <pdf> - | grep -n -E "35\.8|17 µm|0\.432|0\.436|1\.35|1\.66|1\.52"`
finds each of them on the stated page. The typing was checked that way by the context that typed it and
**has not yet been checked by a second reader**.

The mass of ⁸⁷Rb is not from the paper: it is the AME2020 atomic mass (`data/ame2020/mass_1.mas20.txt`,
line 975) times the CODATA 2022 atomic mass constant (`data/codata-2022/codata_allascii.txt`, line 22);
both values are repeated in the YAML with those references.

What is **not** in this directory, and why: the measured temperature of the Hawking radiation of an
analogue black hole. arXiv:1809.00913v1 (Muñoz de Nova et al.) prints only the temperature *predicted*
from the measured density profile (0.35 nK, p.6) and shows the comparison with the measured spectrum as a
figure (Fig. 4b); it prints no fitted temperature, no error and no horizon gradients. arXiv:1510.00621
(Steinhauer) prints a measured temperature (k_B T = 0.36 m c_out², p.15; 1.2 nK, p.20) without an error and
without a measured surface gravity. Neither gives an input and a measured output in numbers, and figures
are not digitised here.
