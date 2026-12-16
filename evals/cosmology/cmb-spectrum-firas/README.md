# cosmology/cmb-spectrum-firas

**Question.** Away from the Milky Way the sky glows uniformly at millimetre wavelengths. The Planck curve that
fits the glow best has a temperature of 2.728 K. How bright is the sky at each of 43 frequencies between 2 and
21 cm⁻¹?

**Why it is here.** It is the most exact black body ever measured, and the one question on the board whose
answer needs three things in one calculation: the statistics of radiation in equilibrium (thermal), the
quantum of the field (without it the answer is Rayleigh's), and a statement about what the universe has done
to that radiation since (cosmology). A theory in which the redshift stretches every wavelength alike keeps a
Planck curve a Planck curve. A theory in which the background is light from many distances, reddened by
different amounts and never re-thermalised, does not.

**Data.** Table 4 of Fixsen et al. 1996 (arXiv:astro-ph/9605054, p.29): the residual of the monopole from the
fitted Planck curve at 43 frequencies, with a 1σ uncertainty per channel (10 to 30 kJy/sr over most of the band,
where the peak is about 400,000). Extracted by a script into `data/firas-monopole/fixsen1996_table4.csv`;
`check_typed_numbers.py` there reproduces the χ² and the rms the paper prints.

**What the theory sees.** The 43 frequencies and the temperature 2.728 K. It returns the brightness in kJy/sr.
One unscored question asks at 1, 30 and 60 cm⁻¹.

**Scoring.** One case of 43 numbers: Planck(2.728 K) + residual, the published errors on the diagonal, and two
fully correlated modes for what the source's fit left free (the temperature, ±0.010 K; the amplitude of the
Galactic spectrum). A pure Planck curve has χ² = 45 for 43 numbers. The limits this paper is known for,
|y| < 15 × 10⁻⁶ and |μ| < 9 × 10⁻⁵, are fits of two distortion shapes to these same residuals
(y = (−1 ± 7) × 10⁻⁶, μ = (−1 ± 4) × 10⁻⁵ in its Table 2); they are not scored a second time.

**What is theory-laden** (full list in `eval.yaml`, written before any theory was run). The paper prints
residuals, not intensities, so the spectrum is rebuilt; a deviation shaped like a temperature change or like the
Galactic dust spectrum was fitted away and cannot be tested; the calibrator is taken to be black; channel errors
are treated as independent.

**Who is favoured.** Planck's law and every expanding cosmology, equally. Wien's law, Rayleigh's law and tired
light were known to fail before the eval was written (`selected_for`).

**Known weaknesses.** One spectrum, no holdout. The eval cannot see a uniform component with a dust-like
spectrum (the paper says its Galactic term could be one). The standard model's own predicted distortions
(hot electrons along the line of sight, damped sound waves) are below the errors, so the eval cannot
distinguish a row that computes them from one that does not.

RESULTS_PLACEHOLDER
