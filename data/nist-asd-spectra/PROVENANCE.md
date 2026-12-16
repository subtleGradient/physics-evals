# data/nist-asd-spectra — NIST Atomic Spectra Database, levels and lines of Na I and Hg I

Copied unmodified by `pk-atomic2b` on 2026-12-16 (UTC) from the owner's uploads,
`~/Uploads/08_nist-atomic-spectra-zeeman-franck-hertz/` (retrieved from NIST by the owner on 2026-12-15, the date
printed in the HTML outputs beside the CSV files).

| file | content | sha256 |
|---|---|---|
| `levels/Hg_I_levels_eV_lande-g.csv` | 299 rows: levels of neutral mercury in eV with uncertainty, 20 of them with a measured Lande g (column `Lande`), and the three limits | 73007f0abb80f7c512257ec779f0035f2b7121eaf8c541d6f39f97400b7a2546 |
| `levels/Na_I_levels_eV_lande-g.csv` | 430 rows: levels of neutral sodium in eV with uncertainty and the limit | 41fd27448d438c13b20083c204920347f4b5d1cf4065253e8d7194cb0b902030 |
| `lines/Hg_I_lines_50-2000nm_Aki.csv` | 742 lines of neutral mercury, 50 to 2000 nm (one is used: 253.6521 nm, 6s2 1S0 - 6s6p 3P1) | 5a05a2e51a7e72e090c9964bb9d569b065301c63eb9abb351e1a7e78fe2132bb |

Citation requested by NIST: Kramida, A., Ralchenko, Yu., Reader, J., and NIST ASD Team (2024). NIST Atomic Spectra
Database (ver. 5.12), https://physics.nist.gov/asd , DOI 10.18434/T4W30F.

What the HTML outputs beside the CSV files say about the sources (read mechanically, tags removed; not vendored):

- Hg I: "Primary data source: Saloman 2006. The level values were re-optimized, and several new levels were added by
  Kramida 2010." The `Lande` column has no reference code of its own in the table. The year 2006 used by the eval
  `atomic/mercury-lande-g` is the year of that compilation; the individual Zeeman and resonance experiments behind
  the g values are older and are not named in any file on this machine.
- Na I: see the note quoted in `evals/atomic/sodium-term-values/README.md`.

Things to know when reading the files:

- Cells are written as `="value"` (a spreadsheet guard), as in `data/nist-asd`.
- The column `g` of the level tables is the statistical weight 2J+1. The Lande factor is the column `Lande`, which
  only the Hg I table has. No uncertainty is given for it.
- Prefix/suffix flags mean what they mean in `data/nist-asd/PROVENANCE.md`: none = essentially experimental,
  `[ ]` = interpolated or from a series formula, `( )` = theoretical.
- The header of the Hg I line table calls its wavelength column `obs_wl_vac(nm)`. For the line used here the value
  is the wavelength in standard air: the same row gives the level energies 0 and 4.8864946 eV, and h c over that
  difference is 253.7283 nm, 0.030 % longer than the tabulated 253.6521 nm. (Our reading: the table starts at 50 nm, where wavelengths are given in vacuum, and the header is labelled for its
  first rows. The eval that uses the line states the wavelength as an air wavelength and says what the difference costs.)

The other tables of the folder (H I, He I, Ne I, Cd I, Hg II; levels and lines) are not vendored: no eval uses them
(see `docs/session3/pk-atomic2b.md` for why).
