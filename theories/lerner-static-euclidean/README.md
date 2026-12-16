# lerner-static-euclidean

The hypothesis tested by Lerner, Falomo and Scarpa, "UV surface brightness of galaxies from the local Universe
to z ~ 5" (Int. J. Mod. Phys. D, 2014; arXiv:1405.0275, in `~/Uploads/06_arxiv-alt-cosmologies/static-plasma-cosmologies/`).

## What it says (all on p.3 of the paper)

- [H1] Space is Euclidean and does not expand; "the redshift is due to some physical process other than expansion".
- [H2] "d = cz/H0, well-assessed in the local Universe, holds for all z."
- [H3] "F = L/[4 pi d^2 (1 + z)]": inverse-square dimming and one factor (1 + z) for the energy lost.  An object
  of size R subtends R/d.

The authors add: "we are not here proposing any physical model that would produce such a relation", and: "The
fit to the actual supernovae data is statistically indistinguishable between the two formulae" (this one and
the concordance model's).  The second sentence is the claim this row checks.

## What is implemented

Luminosity distance (cz/H0) sqrt(1 + z); transverse distance cz/H0; radial distance per unit redshift c/H0.
One number, H0 = 72.5 km/s/Mpc, fitted under the pack's rule (only the Cepheid ladder constrains it).  The
hypothesis has no expansion rate, no temperature history and no early universe: cosmic chronometers, the CMB
temperature, the sound horizon and the primordial spectrum are out of scope, each with the reason.

## Results of the last run (cosmology pack, no probes)

| eval | verdict | chi2/dof |
|---|---|---|
| pantheonplus-nodes | FAIL (7.7 sigma) | 5.7 |
| des-dovekie-nodes | FAIL (7.6 sigma) | 5.6 |
| des-sn5yr-nodes | FAIL (6.4 sigma) | 4.5 |
| union3-nodes | PASS (2.7 sigma, marginal) | 1.9 |
| pantheonplus, des-sn5yr, des-dovekie (every supernova) | PASS | 0.93 to 0.95 |
| shoes-distance-ladder | PASS (in sample) | |
| desi-dr2-bao, desi-dr1-bao, sdss-eboss-bao | FAIL (50 to 100 sigma), our inference | 230 to 890 |

## What is honest to say

- **The supernova claim does not hold on present data.**  The shape of the Hubble diagram reduced to 20 redshift
  nodes rejects the law at 6 to 8 sigma in three compilations.  The unreduced evals pass because their error
  model carries the intrinsic scatter of single supernovae and their chi-squared per point barely moves; the
  node evals are the sharper test of a shape, for every row.  The authors wrote in 2014, against the data of
  that time, and claimed agreement "within 0.3 magnitude ... up to redshift 7" with the concordance curve;
  0.3 mag is large against today's errors.
- **BAO.**  The source does not mention it.  The cells ask whether a ruler of fixed length would look as this
  geometry says, along and across the line of sight; it would not, by a wide margin.  Flagged `implied`.
- **What the row cannot be tested on here.**  Its own evidence is the constancy of galaxy surface brightness,
  which needs the authors' galaxy samples (figures and tables in the paper, not vendored) and an assumption
  about galaxy evolution.  The two papers filed next to it in ~/Uploads measure the time dilation of supernovae;
  a static universe in which redshift only removes photon energy predicts none.  The source does not say so,
  and no eval of it is on the board yet: when one lands, this row should answer it only if the eval's README
  accepts that reading.
- The existing row `tired-light` is a different distance law, d = (c/H0) ln(1 + z), which the authors set aside
  (pp.3, 9).  The two rows share H1 and differ on every distance.

## Sectors

cosmology (kinematics only).  No gravity, no quantum theory, no matter content.
