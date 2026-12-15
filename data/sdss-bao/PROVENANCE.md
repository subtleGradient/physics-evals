# SDSS / BOSS / eBOSS baryon acoustic oscillation summaries

| file | content | source |
|---|---|---|
| `sdss_DR12_LRG_BAO_DMDH.dat`, `..._covtot.txt` | BOSS DR12 galaxies, z = 0.38 and 0.51: D_M/r_d, D_H/r_d and 4x4 covariance (BAO only, as re-released with DR16) | eBOSS Collaboration 2021, arXiv:2007.08991; files as distributed with CosmoMC/cobaya |
| `sdss_DR16_LRG_BAO_DMDH.dat`, `..._covtot.txt` | eBOSS DR16 luminous red galaxies, z = 0.698 | same |
| `sdss_DR16_QSO_BAO_DMDH.txt`, `..._covtot.txt` | eBOSS DR16 quasars, z = 1.48 | same |
| `sdss_DR16_LYAUTO_BAO_DMDHgrid.txt`, `sdss_DR16_LYxQSO_BAO_DMDHgrid.txt` | eBOSS DR16 Lyman-alpha auto- and cross-correlation: likelihood on a 50x50 grid of (D_M/r_d, D_H/r_d) | same; used here only for the D_M-D_H correlation coefficient |
| `sdss_DR16_ELG_BAO_DVtable.txt` | eBOSS DR16 emission-line galaxies, z = 0.85: likelihood of D_V/r_d (not Gaussian; not used) | same |
| `sdss_MGS_prob.txt` | SDSS DR7 Main Galaxy Sample, z = 0.15: tabulated likelihood (not used; the scaling of its axis is not recorded in the file) | same |
| `eboss_dr16_table3.yaml` | numbers typed from Table III of arXiv:2007.08991 (MGS, Lyman-alpha), with page | typed 2026-12-15 |

Copied unmodified from the owner's upload `20_cobaya-bao-data-sdss-eboss-desi/bao_data/` (a copy of
<https://github.com/CobayaSampler/bao_data>), supplied to this project on 2026-12-15. The files call the
ruler `rs`; it is the sound horizon at the drag epoch, r_d. Checksums are in the evals' `eval.yaml`.
