# AME2020 — the 2020 Atomic Mass Evaluation

| file | content | source |
|---|---|---|
| `mass_1.mas20.txt` | atomic mass table `mass.mas20` (unrounded): mass excess, binding energy per nucleon, beta-decay energy and atomic mass with uncertainties for 3557 nuclides, of which 2550 are experimental and the rest ('#') estimated from systematics | W.J. Huang, M. Wang, F.G. Kondev, G. Audi and S. Naimi, Chinese Physics C 45, 030002 (2021); M. Wang, W.J. Huang, F.G. Kondev, G. Audi and S. Naimi, Chinese Physics C 45, 030003 (2021) |

Distributed by the Atomic Mass Data Center (<https://www-nds.iaea.org/amdc/>, file `mass_1.mas20.txt`).
Supplied to this project by the repository owner on 2026-12-15 (Uploads/05_particle-physics-datasets/data/nuclear/);
the file is unmodified. sha256 `e8599c6d7f724fac91934e59f1b9de8fb8f63e820f4b39456b790665ed2a3307`.

What the evaluation is: a least-squares adjustment of all measured mass links (Penning-trap and
storage-ring mass ratios, reaction Q-values, decay energies) to one set of atomic masses. The
companion files `rct1.mas20`/`rct2.mas20` (separation energies with their own correlated
uncertainties) and the covariance matrix are not on this machine; evals that take differences of
masses therefore propagate the mass uncertainties as if independent and say so.
