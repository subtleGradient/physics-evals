# cosmology/tolman-uv-surface-brightness (not counted)

**This eval is not a refutation of expansion and must not be cited as one**, for the mirror image of the
reason that [tolman-surface-brightness](../tolman-surface-brightness/README.md) is not a refutation of a static
universe. It is the static side's own reduction of its own samples; an expanding row cannot be asked in it.
It is here because a board that typed only the expanding side's reduction of the Tolman test would not be
theory-agnostic (the lead's decision).

**Question.** Disc galaxies of the same ultraviolet luminosity are selected at z = 1 to 5 (Hubble Ultra Deep
Field) and nearby (GALEX), with luminosities and sizes computed for a static Euclidean space with distance
c z/H0. How much does the mean surface brightness (AB) of the distant sample differ from the nearby one's?

**Data.** Lerner, Falomo & Scarpa 2014 (arXiv:1405.0275), Table 5 (p.26): eight pairs, differences between
−0.18 and +0.31 mag/arcsec², with the χ² of each. Typed into `data/tolman-surface-brightness/lerner2014.yaml`
with Table 1 (redshifts and numbers of galaxies); `check_lerner.py` there checks the table against itself.

**What the theory sees.** The mean redshifts of the two samples of each pair, the distance law the reduction
used, and the two sensitivities the paper prints (surface brightness per magnitude of luminosity, 1.0; per dex
of resolution limit, 2.2), offered to a theory with other distances for restating its prediction.

**Scoring.** Eight numbers; error of each = |difference|/√χ² (0.13 to 0.24 mag; reconstructed, the paper prints
χ² only); one common systematic of 0.07 mag for the ratio of the telescopes' resolution limits (38 ± 3).

**Why it is not counted.** The samples are selected and matched with the distances of the model being tested,
and the reduction assumes that galaxies do not evolve. In that reduction the model's answer, zero, is a
restatement of how the data were reduced. In an expanding geometry the same pairs are not matched samples (the
physical resolution of the distant sample at z = 5 would be finer than the nearby one's by a factor of about
fifteen), and the prediction is a dimming of 2.2 to 5.5 mag minus a shrinking of galaxies with redshift that
the model implies and no row computes; the paper itself says an expanding model fits if radii go as
(1 + z)^−1.5 and leaves open whether that is plausible (p.8).

## Expected before any run, by hand

Written down before any theory was run against this eval.

- `lerner-static-euclidean`: zero for all eight. χ² about 9 for 8 numbers (the paper's own 9.04, slightly
  lowered by the common systematic). A pass by construction of the reduction.
- `tired-light`: constant surface brightness in AB units and no evolution too, but its distance is
  (c/H0) ln(1 + z), not c z/H0. Samples selected with c z/H0 are then intrinsically fainter at high redshift
  (by 5 log₁₀[z/ln(1 + z)], 0.8 to 2.3 mag) and reach smaller radii; with the paper's two sensitivities that
  is about +0.4 mag for the pair at z = 1 and +1.2 mag at z = 5, against measured −0.06 ± 0.24 and
  +0.26 ± 0.22. Expected: a clear failure, χ² of order 100. The conversion extrapolates sensitivities measured
  over a few tenths of a magnitude to more than two magnitudes; the sign of the resolution term is our reading.
- `status-quo`, `milne`, `rh-ct`: out of scope, with the reason above as the cell's note.

## The run (2026-12-16 UTC, with probes), beside the expectations

| row | answer (mag/arcsec², eight pairs) | verdict as scored | as expected? |
|---|---|---|---|
| lerner-static-euclidean | 0 for every pair | PASS, χ² = 9.03 for 8 (flag `insensitive`: a constant) | yes: the paper's 9.04; a pass by construction of the reduction |
| tired-light | +0.43 to +1.19 | FAIL, χ² = 107.7, 9.1σ (flag `implied`); its stated uncertainty of half the correction is not part of the strict verdict | yes |
| status-quo, milne, rh-ct | none | OUT OF SCOPE: needs the size evolution of disc galaxies at fixed ultraviolet luminosity, and the pairs are not matched samples in an expanding geometry | yes |

What this says, and no more:

- The static Euclidean hypothesis with d = c z/H0 reproduces its authors' reduction of their own samples.
  That was known when the eval was written and could not have come out otherwise in this reduction.
- Tired light with d = (c/H0) ln(1 + z) does not, if the paper's sensitivities can be stretched as far as the
  conversion needs. The two static rows are told apart here by their distance laws, which is the one thing
  this eval adds to the board.
- Nothing is said about expansion. The measured differences are 2 to 5 mag smaller than the (1 + z)³ dimming;
  an expanding model needs galaxies of a given ultraviolet luminosity to have been smaller by about
  (1 + z)^1.5 in radius. Whether they were is a measurement and a calculation that are not on this machine.

Together with [tolman-surface-brightness](../tolman-surface-brightness/README.md): each side's reduction of the
Tolman test is passed by that side and says little about the other. What would make one counted eval of the
two: per-galaxy photometry (magnitude, angular radius, redshift, band) for both samples, so that one selection
can be made in each geometry, and a size-luminosity evolution taken from a source that does not assume the answer.
