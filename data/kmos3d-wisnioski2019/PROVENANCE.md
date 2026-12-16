# KMOS3D galaxy catalogue (Wisnioski et al. 2019)

| file | content |
|---|---|
| `Wisnioski2019_KMOS3D.tsv` | VizieR J/ApJ/886/124, tables 5 (galaxy catalogue: redshift, stellar mass, CANDELS H-band major-axis effective radius and its error, axis ratio, source of the H-band fit) and 6 (H-alpha fluxes), all columns |

The file was downloaded from VizieR by the repository owner on 2026-12-15
(`Uploads/31_vizier-catalogs-wd-kross-slacs/Wisnioski2019_KMOS3D.tsv`, header kept) and is an unmodified copy;
sha256 739dd04fc35e461c14047c79dfdcf941127209bdeb18854f9c30c9f3d2142121.
Cite: Wisnioski, E., et al. 2019, ApJ 886, 124 (arXiv:1909.11096).

Used by `evals/galaxies/kmos3d-peak-speed`: columns `z`, `M*` (to find each galaxy of the Tully-Fisher
table of Uebler et al. 2017, which carries no identifiers), `ReffH`, `e_ReffH`, `Q`, `HFlag`.
No number of this source is typed by hand.

Favoured by this source existing: nobody in particular. The sizes are single-component fits to the H-band
light (van der Wel et al. 2012, or Lang et al. 2014 where HFlag = 2); a theory whose answer depends on
where the mass is, and not only on how much there is, needs them.
