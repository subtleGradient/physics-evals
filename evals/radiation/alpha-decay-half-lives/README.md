# radiation/alpha-decay-half-lives

**Asked.** An even-even nucleus (Z, A) can emit an alpha particle with decay energy Q. What is its
half-life against that decay? 100 nuclides from neodymium-144 to fermium-256, half-lives from
3 × 10⁻⁷ s (polonium-212) to 6 × 10²⁵ s (tungsten-180): 32 orders of magnitude. 30 % of the nuclides are held out.

**Data.** The IAEA LiveChart ground-state table already vendored in `data/iaea-livechart/`:
half-lives and alpha branching fractions from ENSDF, Q values from AME2020. These columns are used by
no other eval. Measured (evaluated averages of measurements), with the evaluators' uncertainties.
Nothing is typed.

**Selection, fixed before any theory was run.** Even Z ≥ 50 and even N (no angular momentum to carry
away, no odd-nucleon hindrance); a measured half-life with an uncertainty; an alpha branch with its
percentage (and its uncertainty if below 100 %); Q from measured masses, known to 5 keV or better.

**Error model.** The published uncertainties of half-life and branching, combined in quadrature;
median 4 %. Default verdict (3σ / 5σ), in log10.

**What is theory-laden.** See `eval.yaml`: the steep dependence on an input that is itself
measured; atomic against nuclear Q; decays to excited states counted in; a selection that favours
simple barrier models.

**What it can tell apart.**

- A theory in which a particle cannot cross a region where its kinetic energy would be negative
  (classical mechanics) has no alpha decay at these energies: it is out of scope, or it answers
  "never".
- Gamow's tunnelling formula gets the 32 decades from the constants of nature and one nuclear radius.
- An empirical straight line in Z/√Q for all elements at once (a crude form of the Geiger–Nuttall
  law) needs two fitted numbers and is a calibration row here.
- Nothing here is good to the 4 % of the data. A pass would need the formation of the alpha particle
  inside the nucleus, which no row computes.

**Who answers (first run, 2026-12-16, with probes; the builder expected both strict failures).**

| row | what it is | fitted numbers | rms misfit on the dev split, log₁₀ | closeness, all / holdout | verdict |
|---|---|---|---|---|---|
| `status-quo` | Gamow's WKB tunnelling through the Coulomb barrier | 1 radius (and the scatter it leaves, stated as its ±) | 0.36 (a factor 2.3) | 54 % / 46 % | FAIL |
| `geiger-nuttall-law` | one straight line in Z/√Q, built here | 2 | 2.5 (a factor 300) | 26 % / 25 % | FAIL |

Both are flagged in-sample: their numbers were fitted on the dev split of this eval. The strict χ² of
both is about 3 × 10⁸ per degree of freedom and is set by the few half-lives known to parts in 10⁴;
it does not rank the two rows. The median χ² per nuclide does (250 against 20 000), and so does
closeness. The status quo is worse on the holdout (46 %) than on the dev split (58 %).

**Weaknesses.** Every row fails the strict test, so the eval ranks by closeness only. Q is an input
measured to a precision that matters. The year is nominal.
