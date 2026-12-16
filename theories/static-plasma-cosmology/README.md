# static-plasma-cosmology

The static Euclidean universe (SEU) with a linear Hubble relation, as adopted by Lerner, Falomo and Scarpa,
arXiv:1405.0275 (`~/Uploads/06_arxiv-alt-cosmologies/static-plasma-cosmologies/src__1405.0275.pdf`), the one
source paper of that upload folder. Written by Claude (context th-outsider), 2026-12-15.

## What the paper says

"We adopt the simple hypothesis that the relationship d = cz/H0, well-assessed in the local Universe, holds for
all z" (p.2–3). "The bolometric luminosity L and the flux F from a source are related by the relation
F = L/[4πd²(1+z)], where the factor (1+z) takes into account energy losses due to the redshift" (p.3). "We are
not here proposing any physical model that would produce such a relation — we simply extrapolate the local
properties of the Universe to see whether they are consistent with the surface brightness data" (p.3).

Its own test is Tolman's: in an expanding universe bolometric surface brightness falls as (1 + z)⁻⁴; in a
static one as (1 + z)⁻¹, constant in AB magnitudes. Comparing ultraviolet surface brightnesses of disk
galaxies from GALEX (near) and the Hubble Ultra Deep Field (to z ≈ 5), matched in absolute magnitude *computed
with the SEU distances*, it finds a mean difference of 0.027 ± 0.033 mag/arcsec² (p.5): constant, as the SEU
expects.

## What is computed here

| observable | answer | status |
|---|---|---|
| supernova distance moduli (shape) | d_L = (cz/H0)√(1+z) | derived from the two printed relations; no shape parameter |
| BAO distance ratios (shape) | D_M = cz/H0, D_H = c/H0 | implied: Euclidean geometry; the paper does not discuss BAO |
| time dilation of supernova light curves | 1 (none) | implied: the flux law has one factor of (1+z), for photon energy, and none for arrival rate |
| absolute distances | not answered | the paper states no H0 as a result; the 70 km/s/Mpc of its Fig. 1 caption is a round number for drawing (an answer with it was withdrawn on review the night it was added: it passed the local distance ladder, an eval that tests nothing but H0) |
| surface brightness of identical galaxies | falls as (1 + z)⁻¹ (constant in AB magnitudes) | the paper's own statement and its own test |
| temperature of the microwave background at redshift z, acoustic scale, H(z) | out of scope | the paper has no account of the microwave background and no expansion rate |

Last run (2026-12-15, no probes). Supernova shape, binned ("nodes") evals: Pantheon+ χ²/dof 5.68 (FAIL),
DES Dovekie 5.62 (FAIL), DES-SN5YR 4.54 (FAIL), Union3 1.90 (PASS); flat ΛCDM on the same evals: 1.64, 1.14,
1.86, 1.41. So the paper's "statistically indistinguishable" fit to supernovae does not hold on the
compilations of 2022–2025. BAO distance ratios (implied): χ²/dof 891 on DESI DR2. Time dilation (implied):
a ratio of 1 against (1 + z)^(1.003 ± 0.011), 74σ.

## The critiques in the same folder

- **Time dilation** (White et al., arXiv:2406.05050; Blondin et al., arXiv:0804.3595): supernova light
  curves and spectra age at the rate 1/(1 + z). Scored: `cosmology/supernova-time-dilation`.
- **Tolman test with early-type galaxies** (Lubin and Sandage, arXiv:astro-ph/0106566): surface brightness
  falls as (1 + z)^n with n = 2.59 ± 0.17 in R and 3.37 ± 0.13 in I for three clusters at z = 0.76–0.92,
  consistent with n = 4 after the luminosity evolution of passively ageing stars, and the authors "rule out
  the 'tired light' model at a significance level of better than 10σ". Lerner et al. answer that the
  comparison depends on the size–luminosity relation and on the cosmology used to select the samples, and
  that treated in the SEU the same data show constant surface brightness. **Shown, not counted**, as
  `cosmology/tolman-surface-brightness`, with this paper's Table 5 as one case and Lubin and Sandage's
  exponents as the other: either way the test needs a model of how galaxies evolve, which no cosmology row
  of this repository contains, and each side selected its galaxies with its own distances. With no
  evolution allowed, this row passes its own case (χ² 9.0 for 8 pairs) and fails the other (420 for 2
  numbers); the expanding rows fail both (4,890 and 92).
- **The spectrum of the microwave background** (Fixsen et al., arXiv:astro-ph/9605054): a black body to
  parts in 10⁵. A static cosmology must make that spectrum locally; this paper does not try.

## Who is favoured by this row existing

Expanding models, on the time-dilation eval. The row is owed this: its authors claimed consistency with one
kind of data (surface brightness) and "do not claim that the consistency of the adopted model with SB data
is sufficient by itself"; the supernova-distance cells test a relation they did print, and the time-dilation
cell tests a consequence they did not draw.
