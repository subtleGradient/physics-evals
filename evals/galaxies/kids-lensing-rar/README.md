# galaxies/kids-lensing-rar

**Question.** How strongly do isolated galaxies bend the light of background
galaxies at projected radii of 36 to 285 kpc, where the Newtonian pull of their
stars and gas is 2 × 10⁻¹⁴ to 4 × 10⁻¹² m/s², a hundred to ten thousand times weaker
than in the outer parts of rotation curves?

**Why it is in the suite.** It extends the galactic force law by two to three
decades in acceleration with a different probe (light instead of gas), different
galaxies and a published covariance. Theories that agree on rotation curves part
ways here: a dark halo has an edge and a profile of its own, a law g = f(g_bar)
continues as √g_bar, and a theory in which light and matter respond to different
potentials must say so.

**Data.** Brouwer et al. 2021 (KiDS-1000): stacked excess surface density ΔΣ
around about 260,000 isolated lens galaxies at 0.1 < z < 0.5, in four
stellar-mass bins and 15 bins of baryonic acceleration each, with the 60 × 60
covariance. We keep the 29 points between 30 kpc (the authors' inner limit,
inside which the baryons are not a point mass) and 0.3 Mpc (the radius within
which they find the isolation criterion reliable; their own χ² tests make the
same outer cut). The cuts are on radius, never on the measured value. Mean galaxy masses per bin are typed from the paper
(`data/kids-brouwer2021/paper_values.yaml`, with pages).

**What is predicted.** `g_lens = 4 G ΔΣ(R)`, nothing more. The paper calls this
g_obs, which is exact only for an isothermal sphere; we do *not* make that
identification. A theory projects its own lens: a point mass gives (4/π) G M/R²,
a profile g ∝ 1/r gives g itself. For the same reason we do not add the paper's
0.1 dex "conversion" error.

**Scoring.** Residuals in log10; χ² with the published covariance plus one mode
common to all points for the stellar-mass scale (the paper's ±0.2 dex, read as
one σ: the abscissa shifts by 0.2 dex, which a relation of the data's own
logarithmic slope 0.46 sees as 0.09 dex in g_lens). Log residuals are essential
here: scored linearly, the same scale mode would excuse a prediction of *no
signal at all* for a total χ² of 1/0.21² = 23, and visible-matter Newton would
pass (we tried it; it did). Verdict by p-value: PASS
p ≥ 0.0027, TENSION to 5σ, FAIL beyond. The errors are large (25–50% per point),
so this eval tests amplitude and slope, not detail.

**What the status quo scores and why.** One NFW halo per lens with the
abundance-matching mass for the bin's stellar mass and a concentration of 9
fails: it puts too much mass inside 100 kpc around the heaviest lenses (+2 to
+3σ per point in the top mass bin) and about the right amount elsewhere.
The paper compares the data with mock lens samples drawn from two ΛCDM
simulations with the same isolation criterion applied, and finds that one of
them (MICE) reproduces the measurement while a one-halo analytic model does
not. That is a modelling effort this theory does not make; its score here is
the score of the textbook recipe (abundance matching for all galaxies, one
concentration, no selection).

**Known weaknesses.**

- ΔΣ is already a general-relativistic reduction of the shear, with
  angular-diameter distances of a flat ΛCDM model (see `theory_laden`).
- The abscissa is not observed: it is G M/R² with masses from photometry and a
  gas scaling relation. Hot gas is not included.
- A theory answers at the mean mass of each bin; the stack averages over a
  distribution of masses and redshifts.
- The lenses are a mix of discs and spheroids. A theory that predicts different
  lensing for the two (the asymmetric-tensor model does) is tested on the mix.
- Only the 29 points the authors trust are used. The 30 points at 0.3–3 Mpc
  carry the information on where the signal ends; they are used, with that
  caveat, in [../prereg/](../prereg/README.md).

Scores: [../README.md](../README.md).
