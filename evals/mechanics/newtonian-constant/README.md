# mechanics/newtonian-constant (shown, not counted)

**Status.** `counts: false` (the lead's decision, 2026-12-15): the measurements disagree among themselves
beyond their stated errors, so no theory in which G is one constant can pass, and a FAIL here is a
statement about the experiments and not about a theory. The eval is kept on the board as the record of an
open experimental problem.

**What is asked.** Seventeen experiments between 1980 and 2013 each measured the attraction of laboratory
masses and reported a value of G. The eval gives the date, the duration and the kind of apparatus of each
and asks for the value each one finds. The common level of the seventeen answers is left free, so only
their pattern is scored.

**Why the level is free.** Every theory on the board takes G from measurement, and the recommended value
is an adjustment of these same experiments. Asking for the absolute value would score a theory on how
well it copies a number. Asking for the pattern scores a claim: a theory in which G is one universal
constant says that all seventeen find the same number.

**The data.** Table II of Schlamminger, Gundlach and Newman (arXiv:1505.01774), copied by script from the
text of the owner's PDF (`data/classic-experiments/g_measurements_2015.yaml`). The table has 21 rows; the
two BIPM experiments are listed by method and combined, and the combined rows are used, as in the paper's
own fits. `build.py` recomputes the paper's one-constant fit from the rows and finds a weighted mean of
6.67413 and a chi-squared of 334.6, where the paper prints 6.674 13 and 335 (16 degrees of freedom).

**The error model, and the decision it contains.** The errors are the published ones, taken as
independent. This was fixed before any theory was run, and it was known when the eval was written that a
constant fails under it, because the source prints that result. The alternative would be to enlarge all
errors by a common factor until the set is consistent (the Birge ratio, 4.6 here; CODATA does this in its
adjustments). That treatment is not used for the verdict: it cannot fail a constant, so it would turn the
eval into a formality in favour of the status quo. The ratio is reported in the case meta so that a reader
can apply it: with every error multiplied by 4.6 a constant has chi-squared 16 for 16 by construction.

**What the status quo scores and why.** FAIL, chi-squared 335 for 16. Newton's law and general relativity
say G is one constant; the measurements disagree with each other by up to ten of their combined standard
errors (JILA-10 against BIPM-13sc). The accepted explanation is unrecognised systematic error in some of
the experiments. That is an explanation of the failure and not a prediction, so the cell stays a failure.

**Who is favoured by this eval existing.** Nobody on the board passes it; being uncounted, it moves no
total. A theory with a G that depends on time, place or apparatus could pass it, and would then have to
pass `dynamics/g-dot` and the inverse-square-law tests as well. The source tests one such proposal (a
5.9-year sinusoid) and finds chi-squared 132 for 14: it fails too.

**Known weaknesses.**
- One case of seventeen correlated-by-method numbers, treated as independent. Three fibres in one
  apparatus (UCI-14) and two runs of one apparatus (HUST-09) are not independent experiments.
- The inputs give a theory little to respond to: dates and labels. A constant answer responds to nothing,
  so the jitter probe cannot tell a derivation from a table here, and no probe is declared.
- The table ends in 2014. Later measurements are not in the owner's files.
- The apparatus of each experiment (masses, separations, materials) is not given as an input, so a theory
  with a composition- or distance-dependent force cannot compute its own answer from this eval alone.
