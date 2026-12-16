# refractiveindex.info: optical constants of gases and of the condensed rare gases

Source: the refractiveindex.info database (M. N. Polyanskiy, *Scientific Data* 11, 94 (2024),
doi:10.1038/s41597-023-02898-2), public domain (CC0 1.0; `LICENSE` here is the database's), as the owner placed it
under `~/Uploads/02_refractiveindex-info-optical-constants/refractiveindex.info-database/` (4198 files, 61 MB; no git
metadata in the copy; sha256 of its `database/catalog-nk.yml` is `d4df827a…221d6b0f`). The 47 YAML files here are
copied **unchanged** from `database/data/main/<material>/nk/`, keeping the path. Nothing was typed by hand.

What a file is. Each YAML file carries REFERENCES, COMMENTS, a DATA block and sometimes CONDITIONS. A DATA block of
type `tabulated n` is a list of (wavelength in micrometres, refractive index) that the database's maintainers
transcribed from the cited paper; a block of type `formula N` is a dispersion formula fitted by the paper's authors
(or by the maintainers). **The evals use only `tabulated n` blocks as measurements.** The database is a secondary
source: a transcription can contain errors, and none of the papers is on this machine to check against.
**No file prints an uncertainty.**

| files | paper | what | used by |
|---|---|---|---|
| `He/nk/Smith.yml`, `Kr/nk/Smith.yml`, `H2/nk/Smith.yml` | P. L. Smith, M. C. E. Huber, W. H. Parkinson, Phys. Rev. A 13, 1422 (1976) (the database file prints the pages of another paper, "199-203"; the DOI it gives is 10.1103/PhysRevA.13.1422) | tabulated n of the gas at 0 °C, 760 torr, 0.164 to 0.298 µm | helium-refractivity-1976 (He: targets; Kr: error model), gas-dispersion-vacuum-uv-1976 (Kr, H2: targets) |
| `Kr/nk/Koch.yml`, `Xe/nk/Koch.yml` | J. Koch, Kungl. Fysiogr. Sällsk. Lund Förh. 19, 173 (1949), as cited in P. J. Leonard, At. Data Nucl. Data Tables 14, 21 (1974) | tabulated n of the gas, 0.23 to 0.62 µm; wavelengths in air at 15 °C; the conditions of the gas are not stated in the file | gas tables of the three noble-gas evals; the known table of krypton |
| `H2/nk/Koch.yml` | J. Koch, Ark. Mat. Astron. Fys. 8, 20 (1913) | tabulated n of hydrogen, 0.23 to 0.55 µm; the file says "14 °C" and no pressure | the known table of hydrogen (rescaled; see the eval) |
| `Ar/nk/Larsen.yml` | T. Larsén, Z. Physik 88, 389 (1934) | tabulated n of argon gas at 0 °C, 760 torr, 0.23 to 0.57 µm | gas table of argon |
| `{Ar,Kr,Xe}/nk/Sinnock-{liquid,solid}-<T>K.yml` (36 files) | A. C. Sinnock and B. L. Smith, Phys. Rev. 181, 1297 (1969) | tabulated n of the liquid and the solid at 8 to 10 wavelengths, 0.36 to 0.64 µm, four decimals | noble-liquids-clausius-mossotti-1969 (13 liquid files), noble-condensed-dispersion-1969 (all 36) |
| `He/nk/Mansfield.yml` | C. R. Mansfield and E. R. Peck, J. Opt. Soc. Am. 59, 199 (1969) | a one-term formula fitted at 0.48 to 2.06 µm | error model of the helium eval only (extrapolated; not a target) |
| `He/nk/Cuthbertson.yml`, `H2/nk/Peck.yml`, `Ar/nk/Peck-0C.yml` | as in the files | formulas | not used by any eval; kept for comparison by hand |

Things noticed in the files (none corrected):

- `Ar/nk/Sinnock-liquid-90K.yml`: the first value, 1.2326 at 0.3612 µm, is below the second, 1.2331 at 0.3650 µm,
  while the three other liquid-argon rows step by −0.0003 there. Probably a misprint (1.2334 would fit the pattern).
  The evals leave the value out by a rule (`evals/matter/_optics_rows.py`); they do not replace it.
- Within one phase of one substance the rows at different temperatures differ by nearly constant steps, which
  suggests that the printed tables were smoothed by their authors.
- `H2/nk/Koch.yml` says "14 °C" and no pressure. Its values agree with Smith et al. (0 °C, 760 torr) to 0.3 per cent
  if they are taken as already reduced to 0 °C, and are 5 per cent off if scaled from 14 °C. The eval does not
  decide: it links the two tables through their overlap.

What was not found in this database (looked for, for the evals the owner suggested): a measured normal-incidence
reflectance next to n and k of the same sample; a DC conductivity next to the infrared constants of a metal; n and k
of one sample measured independently of each other (most n,k tables are one measured spectrum and its
Kramers-Kronig transform). See docs/session3/pk-optics2.md.
