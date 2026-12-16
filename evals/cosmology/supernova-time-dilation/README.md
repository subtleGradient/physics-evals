# cosmology/supernova-time-dilation

Two cases: one number, the published fit of an exponent b in (1 + z)^b to the light-curve widths of 1504
supernovae; and 35 numbers, the rate at which the spectrum of each of 35 supernovae is seen to age.

**Question.** A type Ia supernova takes about seventy days to brighten and fade, measured where it is. Seen at
redshift z, by what factor is that longer on our clocks?

**Why it is here.** It separates two meanings of the redshift. If space expands, every interval between
signals is stretched by the same factor as every wavelength: 1 + z. If the redshift is something that
happens to each photon on its way through a static space (tired light), nothing stretches the interval
between photons, and a distant supernova lasts as long as a near one. At z = 1 the two answers differ by a
factor of two. The upload folder `06_arxiv-alt-cosmologies/static-plasma-cosmologies` holds this measurement
as a critique of the static models.

**Data.** White et al. 2024 (DES Collaboration, arXiv:2406.05050): the widths w of the light curves of 1504
type Ia supernovae at 0.1 ≲ z ≲ 1.2, each measured against a reference light curve built from the other
supernovae at the same rest-frame wavelength, fitted as w = (1 + z)^b:

    b = 1.003 ± 0.005 (stat) ± 0.010 (sys)

The numbers are typed in `data/des-time-dilation/white2024.yaml` with pages and checked by
`data/des-time-dilation/check_typed_numbers.py`. The individual widths are not tabulated in the paper.

A second, independent measurement was added on 2026-12-15, after the first case had been run (the answers of
the theories to the first case did not change, and the second case's targets and errors are the published
table): Blondin et al. 2008 (arXiv:0804.3595, in the same upload folder), Table 3. For 22 nearby supernovae
(z < 0.04) and 13 distant ones (0.28 < z < 0.62), observed by other surveys than DES, the spectra of each
were dated against a library of nearby supernovae, and the slope of spectral age against observed time is
the ageing rate: 1/(1 + z) if clocks at the source are seen dilated, 1 if not. The table is read from the
PDF's text by `data/des-time-dilation/extract_blondin_table3.py` into `blondin2008.yaml`; the build
reproduces the paper's own χ² (27.0 for 1/(1 + z), 150.3 for no dilation, 35 numbers; ours 26.95 and 150.6).

**What the theory sees.** One redshift, z = 0.5 (over half of the sample lies above it). It returns the ratio
of observed to emitted duration. Three more redshifts (0.1, 1.2, 3) are asked and not scored. In the second
case it sees the 35 redshifts and returns the ageing rate (the reciprocal of that ratio) at each.

**Error model (fixed before any theory was run).** Target 1.5^1.003 = 1.5018. The statistical and the
systematic error of b are added in quadrature, σ_b = 0.0112, and propagated: σ = 1.5018 × ln 1.5 × 0.0112 =
0.0068. The authors give the systematic error as a likely upper bound and quote 0.015 for the linear sum.
The second case uses the 35 published rates and errors as they are, independent. PASS if the two-sided
p-value of the total χ² (36 numbers) exceeds 0.0027.

What the numbers mean: an answer (1 + z)^b′ with b′ near 1 is |b′ − 1.003|/0.0112 standard deviations away,
whatever redshift is asked. Expansion (b′ = 1) is 0.3σ away. No time dilation (a ratio of 1) is
(1.5018 − 1)/0.0068 = 74σ away on this eval's linear scale, 90σ in b; the authors say "200σ" with the
statistical error alone and add "if σ values were still meaningful at that extreme".

**Who is favoured by this eval existing.** Every expanding model, equally and without a parameter; it cannot
tell ΛCDM from Milne's empty universe or from any other Robertson–Walker history. It was added knowing that
`tired-light` fails it and that the status quo passes it (`selected_for`), so neither outcome counts as a
prediction that could have failed. What a static *metric* cosmology says is for its owner to derive: a static
metric with a gravitational or conformal redshift stretches intervals by 1 + z just as expansion does, and
would pass; a static space with an energy-loss redshift does not.

**Known weaknesses.**

- The DES case is one published number: a theory with a stretch that is not a power law is tested there at
  one redshift. The spectral case tests it object by object, but only to z = 0.62 and with errors of 10–50%.
- The reference light curves are built after dividing by (1 + z); the authors test this circularity and we
  rely on their test.
- The same supernovae (DES-SN5YR) are counted once already, as distances, in `cosmology/des-dovekie-nodes`
  (and shown uncounted in `des-sn5yr`, `des-sn5yr-nodes` and `des-dovekie`). This eval is counted as well,
  for this reason: the width of a light curve in time is a different observable from its peak brightness,
  with different systematics (cadence and rest-frame wavelength matching, not photometric calibration and
  dust), and no theory's answer to one follows from its answer to the other. A reader who holds that one
  survey is one vote should discount it.
- Two further measurements quoted in the DES paper's introduction (Goldhaber et al. 2001, b ∼ 1.07 ± 0.06
  from 35 light curves; Lewis and Brewer 2023, b = 1.28 +0.28/−0.29 from quasar variability to z ∼ 4) are
  typed in the data file and not scored: the originals are not on this machine.
