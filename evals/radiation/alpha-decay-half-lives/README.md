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

**Two nuclides on which two evaluated tables disagree (added 2026-12-15, session 3; targets and errors unchanged).**
The engineering row `eng-radioactivedecay` answers 55 of the 100 nuclides by looking up the ICRP-107 table that
ships with the `radioactivedecay` package. On two of them that table and this eval's ENSDF targets differ by far more
than the eval's error (both rows run here at 20:26 PST, no probes; seconds as found in the files, years by
division by 3.15576 × 10⁷ s):

| nuclide | this eval's target (ENSDF, via IAEA LiveChart) | eval error | ICRP-107 (the row's answer) | difference | in the eval's σ (log₁₀) |
|---|---|---|---|---|---|
| samarium-146 | 2.146 × 10¹⁵ s (6.80 × 10⁷ yr) | 10.3 % | 3.250 × 10¹⁵ s (1.030 × 10⁸ yr) | +51.5 % | 4.0 |
| platinum-190 | 1.568 × 10¹⁹ s (4.97 × 10¹¹ yr) | 3.2 % | 2.051 × 10¹⁹ s (6.50 × 10¹¹ yr) | +30.8 % | 8.3 |

Both tables are evaluations of published measurements, and at most one of them can be right on each nuclide. The
half-life of samarium-146 is reported to be disputed in the literature; that is not verified here, because no
source for it is on this machine, and nothing is known here about platinum-190 beyond the two numbers above.
Which table is right is not decided by this eval. What it means for the eval: the stated errors of these two
targets (10.3 % and 3.2 %) are the ENSDF evaluator's and may understate what is known.

No verdict depends on the two nuclides. Both are in the dev split, so no holdout number changes. Scored with and
without them (`docs/session3/alpha_decay_two_nuclides.py`, which rescored the answers in `results/` with the
harness's own scoring function):

| row | all nuclides: χ²/dof, closeness, verdict | without ¹⁴⁶Sm and ¹⁹⁰Pt |
|---|---|---|
| `eng-radioactivedecay` (55 answered, then 53) | 29.07, 59.6 %, FAIL | 28.55, 59.4 %, FAIL |
| `status-quo` | 3.128 × 10⁸, 54.4 %, FAIL | 3.192 × 10⁸, 54.5 %, FAIL |
| `geiger-nuttall-law` | 2.648 × 10⁸, 25.7 %, FAIL | 2.702 × 10⁸, 26.0 %, FAIL |

The engineering row's strict failure does not come from these two either: its largest residual, 28 σ, is on
another nuclide, in the holdout.

**Weaknesses.** Every row fails the strict test, so the eval ranks by closeness only. Q is an input
measured to a precision that matters. The year is nominal. Two targets (samarium-146, platinum-190) differ
from another evaluated table by 4 and 8 of the eval's σ (section above); they are kept as ENSDF gives them.
