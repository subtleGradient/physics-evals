# galaxies/slacs-light-vs-matter

**Question.** In an elliptical galaxy that is also a strong gravitational lens,
the Einstein radius measures the mass that bends light and the velocity
dispersion of the stars measures the mass that holds them. What is the ratio?

**Why it is in the suite.** It is the galaxy-scale version of the light-bending
test at the Sun, on scales of kiloparsecs instead of solar radii. Dark matter
cannot move the answer: whatever is there bends light and binds stars alike. The
answer depends only on how a theory couples light to gravity compared with slow
matter: 1 in general relativity, ½ for Newtonian corpuscles, (1 + γ)/2 in
general. It is the one eval of this pack that a theory with a separate "optical
metric" must confront.

**Data.** SLACS: 71 early-type lens galaxies with a measured stellar velocity
dispersion (Treu et al. 2009, table 1, which tabulates σ* and σ_SIE "from Paper
V", Bolton et al. 2008). The target is (σ_SIE/σ*)² averaged in five bins of lens
redshift (14–15 lenses each).

| bin mean redshift | 0.105 | 0.152 | 0.182 | 0.226 | 0.303 |
|---|---|---|---|---|---|
| lensing mass / dynamical mass | 0.96 | 0.92 | 1.01 | 0.95 | 1.00 |

Sample mean 0.968, statistical error 2.5%.

**Scoring.** Residuals in log; covariance = statistical error of each bin mean
(measurement errors of σ* plus the lens-to-lens scatter of 0.17 in ln that
exceeds them) plus one systematic mode common to all bins, 0.14 in ln. Verdict
by p-value. The eval declares no jitter probe: the expected answer does not
depend on any input, so a derived constant and a stored constant cannot be told
apart here, and raising a "lookup-like" flag on every theory would be noise.

**The systematic, and why the test is only 14% sharp.** Equating σ* with the
dispersion of an isothermal sphere assumes a total density ∝ r⁻², isotropic
orbits and an aperture correction. Individual ellipticals violate this at the
17% level (that is the excess scatter). How well the *average* elliptical obeys
it cannot be established from the tables on this machine. (Our recollection is
that the SLACS papers constrain it with Jeans models to roughly 5%; those
papers are not here, so that figure is unverified and is not used.) We therefore take the uncertainty of the mean to be as
large as the aperture correction the authors applied (mean 2 ln(σ*/σ_SDSS) =
0.14). A reader with the papers at hand can tighten `systematic` in
`build.py`; nothing else changes.

**A trap we fell into and document.** The first version binned the lenses by
σ*. The bin means then ran from 1.19 to 0.82, a 4σ "trend" that is pure
regression to the mean: the error of σ* is in the denominator of the ratio, so
lenses whose σ* scattered high sit in the high bins with a low ratio. With that
binning general relativity would have failed its own test. Bins must not be
defined by a noisy quantity that enters the target; redshift is safe.

**What the theories score.** General relativity (and any theory that gives light
the relativistic coupling) predicts 1 and passes at 0.2σ. Newtonian corpuscles
(½) are in tension at 3.7σ, not excluded at 5σ: with a 14% systematic the factor
of two is a 4.9σ effect on the mean and a 3.7σ effect on five bins. This is
stated because the eval checklist asks that a famous wrong theory fail; here it
is only disfavoured, for the reason given.

**Known weaknesses.** Besides the systematic: σ_SIE already contains the
relativistic deflection formula and ΛCDM distance ratios (a per cent effect at
these redshifts); strong lenses are selected for being massive and
concentrated; the lens-to-lens scatter is estimated from the same data.
