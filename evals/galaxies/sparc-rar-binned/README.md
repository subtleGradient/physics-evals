# galaxies/sparc-rar-binned

**Question.** At a place in a disk galaxy where the visible matter alone would
produce the Newtonian acceleration g_bar, what centripetal acceleration is
observed?

**Why it is in the suite.** It is the smallest possible test of a force law:
14 numbers. A theory that claims the observed acceleration is a function of the
Newtonian one gives that function and is compared with the mean relation of
2,700 points in 149 galaxies. It is cheap, it is sharp about the *shape* of the
function (a law with a kink at a0 fails it at 10σ), and a theory can be tried on
it in a minute.

**Data.** The binned relation published by Lelli, McGaugh, Schombert & Pawlowski
(2017, data behind their Fig. 2): per bin of log g_bar, the mean log g_obs, the
standard deviation of the points and their number.

**Check of the data and of our own reading of SPARC.** Applying the literature
cuts to the vendored rotation curves and binning them ourselves reproduces the
published table: the mean log g_obs agrees to 0.01 dex in all 14 bins and the
number of points per bin to within 7 (2,635 points against 2,630). The recount
is stored in the case's `meta` and asserted in `tests/test_sparc.py`.

**Scoring.** Residuals in log10 g_obs; χ² with

- a statistical error per bin of sd / √(number of *galaxies* in the bin), the
  galaxies counted in the recount (14 to 86 per bin). The published table gives
  the number of points, but points of one galaxy share its distance, inclination
  and mass-to-light ratio;
- one mode common to all bins for the overall stellar-mass scale: 0.088 dex in
  g_bar (half the log range of the population-synthesis values 0.4–0.6 quoted by
  the SPARC paper, read as one σ) times the local slope of the relation.

Verdict band: PASS χ²/dof ≤ 2, TENSION ≤ 4, FAIL beyond. `counts: false`: these
are the points of `galaxies/sparc-rotation-curves`, binned.

**Known weaknesses.**

- A theory is asked for g_obs at the bin centre; bins are 0.21 dex wide and the
  relation is curved, so a perfect law is off by a few thousandths of a dex.
- Binning by g_bar presumes the answer depends on nothing else. The standard
  model has no such law; its theory abstains here rather than average over a
  galaxy population it would have to invent.
- Reading the 0.4–0.6 range as one σ is our choice.
- The lowest bins are dominated by gas-rich dwarfs, the highest by bulges; the
  common mode treats them alike.

Scores: [../README.md](../README.md).
