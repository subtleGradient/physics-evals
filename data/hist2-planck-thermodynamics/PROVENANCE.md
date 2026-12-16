# data/hist2-planck-thermodynamics

**Source.** Max Planck, *Treatise on Thermodynamics*, translated by Alexander Ogg (London, 1903);
Project Gutenberg ebook 50880:
`Uploads/19_gutenberg-history-of-physics-books/Planck_Treatise-on-Thermodynamics_pg50880.pdf`.

**What was typed** (`thermodynamics.yaml`, by pk-eras2, 2026-12-15): Joule's mechanical equivalent of heat
as Planck reduces it (§§ 60-61); the gas constant, the row for air of the table of specific heats and the
velocity of sound in air (§§ 84-89); the data of the worked example on the heat of vaporization of water at
100 °C (§ 175: Wüllner's steam volume, Regnault's slope of the vapour pressure and his heat of vaporization);
the data of the worked example on the specific heat of steam (§ 181: Regnault, Hirn); and Planck's own
calculated results in those sections (kept for comparison, never used as inputs or targets).

**How it was read.** The PDF is typeset text produced by Project Gutenberg's proofreaders from LaTeX, not a
scan, so there is no OCR and no page image to compare. `pdftotext -layout` flattens superscripts
("419 × 105" is 419 × 10⁵, "cm.3" is cm³); the checker's `sci` rule reads them that way. The numbers are
Planck's quotations of other people's measurements (Joule, Regnault, Wüllner, Hirn), at second hand: the
original memoirs are not on this machine.

**Check.** `python3 data/hist2-planck-thermodynamics/check_typed_numbers.py` (32 of 32 found).

**Used by** evals/thermal/hist-latent-heat-steam, evals/thermal/hist-steam-specific-heat,
evals/thermal/hist-mechanical-equivalent.
