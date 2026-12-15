# DESI baryon acoustic oscillation summaries

| directory | content | source |
|---|---|---|
| `dr2/` | DESI DR2: Gaussian means and covariances of D_M/r_d, D_H/r_d, D_V/r_d, per tracer and combined (`desi_gaussian_bao_ALL_GCcomb_*`: 13 numbers at 7 redshifts) | DESI Collaboration 2025, arXiv:2503.14738, Table IV; files as released for cobaya |
| `dr1/` | DESI DR1 (2024): the same, 12 numbers at 7 redshifts | DESI Collaboration 2024, arXiv:2404.03002, Table 1 |

Copied unmodified from the owner's uploads `16_datasets-cosmology-galaxies/cosmology/desi-bao/dr2/` and
`18_datasets-cosmology-addendum/cosmology-addendum/desi-dr1/` (identical, by sha256, to the copies in
`20_cobaya-bao-data-sdss-eboss-desi/bao_data/`, a copy of <https://github.com/CobayaSampler/bao_data>),
supplied to this project on 2026-12-15. The files call the ruler `rs`; it is the sound horizon at the drag
epoch, r_d. Only the `ALL` files are used by the evals; the per-tracer files are the same numbers split up.
