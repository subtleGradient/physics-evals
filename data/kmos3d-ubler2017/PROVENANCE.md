# KMOS3D Tully-Fisher sample (Uebler et al. 2017)

| file | content |
|---|---|
| `Ubler2017_KMOS3D_TFR.tsv` | VizieR J/ApJ/842/121 table 3: redshift, log stellar mass, log baryonic mass, maximum modelled circular velocity and intrinsic dispersion of the 135 galaxies of the Tully-Fisher sample |
| `paper_values.yaml` | zero-points and zero-point shifts typed from the paper (arXiv:1703.04321), each with its page |

The table was downloaded from VizieR by the repository owner on 2026-12-15
(`Uploads/31_vizier-catalogs-wd-kross-slacs/Ubler2017_KMOS3D_TFR.tsv`, header kept) and is unmodified;
sha256 8226e9c85de0fa7ce95603d9b1c6eebe97e03b7213ec617f064fa254d2b49485.
Cite: Uebler, H., et al. 2017, ApJ 842, 121.

Added 2026-12-16 for `evals/galaxies/kmos3d-peak-speed`: `peak_speed_values.yaml`, the numbers of the paper's
modelling and error discussion (cosmology, disc thickness, pressure-support formula, the 20 km/s median
velocity error, the mass error, the bulge effect, Table 1 medians), each with its page. Favoured by the
table existing: the authors read it as evidence for baryon-dominated discs inside dark haloes; a law with
a constant acceleration scale and a law whose scale follows the expansion rate give different speeds for
the same galaxies, which is why the eval was asked for.
