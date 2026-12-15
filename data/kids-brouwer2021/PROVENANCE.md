# KiDS-1000 weak-lensing radial acceleration relation (Brouwer et al. 2021)

Excess-surface-density profiles around isolated galaxies from 1000 deg² of the Kilo-Degree
Survey, released by the authors with *"The Weak Lensing Radial Acceleration Relation:
Constraining Modified Gravity and Cold Dark Matter theories with KiDS-1000"*
(Brouwer et al. 2021, A&A 650, A113, arXiv:2106.11677).

Origin: `brouwer2021_rar.tar` supplied by the repository owner in
`Uploads/32_kids-lensing-rar-brouwer2021/` (sha256 b7b95c35ef07c29dd835c990c4b46bb5bcd3e4a02c408e6f7f8d1d3355f48ad8,
originally from http://kids.strw.leidenuniv.nl/sciencedata.php). The files below were
extracted from it unmodified on 2026-12-15; 17 other files of the archive (GAMA, colour
and Sérsic bins, hot-gas variant, non-isolated lenses, dwarfs) are not vendored.

| file | content |
|---|---|
| `Fig-9_RAR-KiDS-isolated_Massbin-{1..4}.txt` | ESD in 15 bins of baryonic acceleration, isolated KiDS-bright lenses in four stellar-mass bins |
| `Fig-9_RAR-KiDS-isolated_Massbins_covmatrix.txt` | their 60 × 60 covariance |
| `Fig-4-5-C1_RAR-KiDS-isolated_Nobins.txt`, `..._covmatrix.txt` | the same lenses, not binned by mass |
| `Fig-3_Lensing-rotation-curves_Massbin-{1..4}.txt`, `..._Massbins_covmatrix.txt` | ESD in 15 bins of projected radius (0.035–2.6 Mpc) for the four mass bins |
| `README.txt` | the authors' description of columns and conversions |
| `paper_values.yaml` | numbers typed from the paper (mean masses, bin limits, isolation limit, mean redshift, gas-fraction relation), each with its page |

Checksums are recorded in the `eval.yaml` of each eval that reads a file.
