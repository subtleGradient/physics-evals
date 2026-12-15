# cosmology/cmb-temperature

**Question.** The microwave background is a black body at 2.7255 K here and now. How hot was it at the
places and times we see at redshift z?

**Why it is here.** It is the cheapest test of what the redshift *is*. If space expands and photons are
conserved, a black body stays a black body and cools as 1/(1 + z): T(z) = T0 (1 + z). If the redshift is
something that happens to light on its way through a static medium, there is no reason for the radiation
field at the source to have been hotter. The two answers differ by a factor of 2 at z = 1 and 7 at z = 6.

**Data.** 45 measurements between z = 0.04 and 6.34, typed into `data/cmb-temperature/tcmb_measurements.csv`:

- 18 redshift bins of stacked Planck clusters, from the spectrum of the Sunyaev–Zel'dovich effect (Hurier
  et al. 2014, arXiv:1311.4694, Tables 3–4), with statistical errors and a systematic error that the authors
  state to be fully correlated across bins;
- 12 bins of South Pole Telescope clusters (Saro et al. 2014), as compiled by Gelo et al. 2022
  (arXiv:2211.05377, Table 1);
- 15 absorption systems (excitation of C I, CO and other species in gas in front of quasars; H2O absorption
  against the background at z = 6.34), from the same compilation. Of the originals only Riechers et al. 2022
  (z = 6.34) is on this machine; it agrees with the compilation.

**What the theory sees.** Redshifts. It returns temperatures in kelvin. Today's temperature is the harness
constant `T_cmb`; the eval tests the change with redshift. Three further, unscored questions ask for
redshifts nobody has measured.

**Scoring.** 17 independent cases (the Planck bins with their covariance, the SPT bins, one case per
absorber), 30% of them held out by the harness. Asymmetric errors are symmetrised to the mean of the two
sides. Because that error model is partly ours, the verdict is a band: PASS χ²/dof ≤ 2, TENSION ≤ 4, FAIL beyond.

| theory | verdict | closeness | χ² / dof | Δχ² vs best | σ |
|---|---|---|---|---|---|
| status-quo | PASS | 98.6% | 25.3 / 45 | +0.0 | 0.0 |
| milne | PASS | 98.6% | 25.3 / 45 | +0.0 | 0.0 |
| asymmetric-tensor | ABSTAIN | | | | |
| eds | PASS | 98.6% | 25.3 / 45 | +0.0 | 0.0 |
| tired-light | FAIL | 46.3% | 3086.6 / 45 | +3061.3 | 53.4 |
| newton | ABSTAIN | | | | |

(2026-12-15.) Every expanding model gives the same parameter-free answer and passes with χ²/dof well below 1:
the quoted errors are generous. tired-light answers with a constant and fails by more than 50σ. The
asymmetric-tensor manuscripts do not state T(z) and the theory abstains; the Euclidean Hubble law has nothing
to say about radiation.

**Known weaknesses.**

- **The thermometers assume part of the answer.** The Sunyaev–Zel'dovich method reads T(z) off the shape of
  a spectral distortion in today's frequencies, assuming a black body at the cluster whose every frequency
  has since dropped by (1 + z). The absorption-line method assumes the level populations are set by the
  radiation field, with modelled corrections for collisions and ultraviolet pumping that otherwise make the
  excitation temperature an upper limit. A theory that changes how light is reddened has to say what these
  instruments would read in its world; a bare "T = T0" is judged here as if they read the true temperature.
- The error model is partly ours (symmetrised errors; no covariance for the SPT bins), and with χ² = 25 for 45
  points against T0 (1 + z) the errors are clearly conservative. Small departures from (1 + z), of the kind
  the literature parametrises as (1 + z)^(1−β), are tested only to |β| of a few percent.
- 27 of the 45 numbers come from a compilation whose sources are not on this machine. One of its redshifts
  for a Planck bin differs from the original by 0.01 (0.332 for 0.322); the original is used.
- Typed numbers, read once; they await a second reader.

**Selftest (2026-12-15).** noise: FAIL, closeness 4%, χ²/dof ≈ 5 × 10⁴. oracle: PASS at 100%, flagged
`lookup-like` (dead to the jitter probe, silent on the off-grid questions). Mutation: FAIL, χ²/dof 11.6.
