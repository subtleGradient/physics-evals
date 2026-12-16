# nuclear/alpha-decay-half-lives

**Question.** A nucleus with Z protons and N neutrons decays by emitting an alpha particle and releases the
energy Q. What is its half-life for that decay? The theory is given Z, N and Q (in MeV) and returns
log10 of the partial alpha half-life in seconds.

**Why this eval.** The half-lives of alpha emitters span 32.7 decades in this sample (²¹⁸Th, 0.12 microseconds,
to ¹⁸⁰W, 1.8 × 10¹⁸ years) while the decay energy changes by a factor of six (1.9 to 11.1 MeV). Geiger and
Nuttall found the regularity in 1911. Classical mechanics has no answer: an alpha particle with 4 MeV cannot
cross a Coulomb barrier of 25 MeV at all, and one that could would leave in 10⁻²¹ s. Gamow, and Gurney and
Condon, explained the regularity in 1928 as tunnelling. The eval asks whether a theory has that mechanism and
how well it does with it. The decay energy is an input, so the eval does not test whether a theory knows
nuclear masses (other evals of the pack do).

**Data.** `data/iaea-livechart/ground_states_all_nuclides_incl_charge_radii.csv`, the IAEA LiveChart table
of all ground states (extraction of 2023-10-18): half-life and decay modes are the ENSDF adopted values,
the decay energy `qa` is from AME2020. The nuclear pack already uses the `radius` column of this file
(nuclear/charge-radii); the half-life and decay-mode columns are used by no other eval. The four files
under `data/iaea-ground-states-2026/` are a second extraction (2026-12-16, from the owner's folder 06) of
²²⁶Ra, ²³²Th, ²³⁸U and ²⁵²Cf; `build.py` fails unless they agree with the table within three published
errors. They add no cases.

**Selection, fixed before any theory was run.** Of the 217 even-even nuclides with Z ≥ 52 for which the table
lists alpha decay, 133 are kept. The rules, in the order applied:

1. Z and N even, Z ≥ 52 (the lightest element with a ground-state alpha branch in the table is tellurium; ⁸Be, a
   resonance, is left out by this rule).
2. The half-life is a value, not a limit or an approximate value (5 dropped), and has an uncertainty.
3. The alpha branch has a value above zero (3 dropped) and an uncertainty, or is printed as exactly 100
   percent, in which case its error is taken as zero (43 dropped for a branch without an uncertainty).
4. The mass is experimental, not estimated from systematics (11 dropped).
5. The relative errors of the half-life and of the branch are at most 30 percent each, so that the error of
   the logarithm is meaningful (12 and 10 dropped).

Odd-A and odd-odd nuclei are left out on purpose: their decays are hindered by factors that depend on the
orbit of the odd nucleon, which is a question about nuclear structure and not about the barrier.

**Target and error model, fixed before any theory was run.** The target is
log10(T½ / b), with T½ the half-life in seconds and b the alpha branching fraction. Its error is the
quadrature sum of three terms: σ(T½)/(T½ ln 10); σ(b)/(b ln 10); and the error of the input Q carried into
the target, |∂log10T/∂Q| σ(Q), with the slope ∂log10T/∂Q = −½ a Z_d Q^(−3/2) and a the least-squares
slope of log10 T against Z_d/√Q over the sample itself (Z_d = Z − 2; a comes out as 1.44 MeV^½). That
single straight line describes the sample only to 2.5 dex rms (the intercept depends on Z), so it is used
for this error term and for nothing else. The median total error is 0.024 dex; the median of the Q term
is 0.012 dex and its largest value 0.18 dex. Errors are treated as independent between nuclides.

**What the verdicts will say.** With errors of a few percent of the half-life, no barrier formula passes
the strict test: the textbook calculation is right to a factor of a few, not to six percent. The strict
verdict FAIL is expected for every row, the status quo included, and says that the formation of the alpha
particle and the shape of the nucleus are not computed. What the eval separates is in the closeness and in
the "stated" verdict: a row that tunnels and states an honest error of about half a decade, a row that
has no tunnelling and must decline or answer with no decay, and a row that answers with a table.

**Who is favoured.** Quantum mechanics, and so the status quo: the eval exists because tunnelling explains
these numbers, and we knew that when we built it (`selected_for` names the rows whose answer was known).
The choice of even-even nuclei favours simple barrier formulae over the full problem. A theory without a
barrier-penetration mechanism is not harmed by declining; it is harmed only if it answers.

**Known weaknesses.** Q is an input and carries most of the 32.7 decades, and the prior is 40 decades wide:
closeness will be high for any barrier formula and also for a straight line fitted to the data (the
empirical Geiger–Nuttall law). Closeness therefore does not by itself show that a row has the mechanism; the
size of the residual in decades does, and a row with coefficients fitted on the dev split shows as
in-sample there and is to be read on the holdout (reviewer's note, added before any theory was run). The half-lives and branches are evaluations, not single measurements. The total alpha
half-life includes decays to excited states of the daughter (up to about 30 percent of decays in deformed
actinides), which the question does not separate. Q is an atomic mass difference; electron screening is
left to the theory. Q comes largely from alpha-particle energies, so the input is not independent of the
decay having been seen. The 43 nuclides dropped by rule 3 include well-measured ones whose small competing
branch is printed without an error; the rule is blunt. The same Geiger–Nuttall form that suggested the
error propagation is what a tunnelling theory predicts, but the term is small.

**First run (added after the answers; nothing above was changed by it).** The status quo answers with Gamow's
WKB integral through a Coulomb barrier that ends where two uniformly charged spheres touch, the radii taken
from its own charge-radius formula and the measured radius of ⁴He; no number is fitted to alpha decay.
Its half-lives are too short by 1.1 decades on average (a factor of 13) with a scatter of 0.4 decades about
that offset, the same on the holdout (40 nuclides) as on the dev split; closeness 34 %; strict verdict FAIL;
stated verdict FAIL, because its stated error (0.06 decades) covers the radius formula only and not the
formation probability of the alpha particle, which it takes as 1. The row `geiger-nuttall-1911`, one
straight line in log Q with two numbers fitted on the dev split, has a scatter of 3.7 decades (4.1 on the
holdout) and closeness 24 %; its stated verdict passes only because it states that scatter as its error.
The row `classical-barrier` declines all 133 cases with the reason that it predicts no decay (the barrier
is 3.6 to 14 times the decay energy). What is honest to claim: tunnelling with no fitted number takes the
scatter from 3.7 to 0.4 decades and leaves a factor of 13 that is nuclear structure. What is not: that any
row here passes, or that closeness alone (34 against 24 %) shows the mechanism.
