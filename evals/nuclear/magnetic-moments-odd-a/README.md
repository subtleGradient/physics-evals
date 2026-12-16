# nuclear/magnetic-moments-odd-a

**Question.** An odd-A nucleus has Z protons, N neutrons, and a ground state of spin J and parity π. What is
its magnetic dipole moment in nuclear magnetons? The theory is given Z, N, J and π.

**Why this eval.** It is the oldest quantitative test of the idea that a nucleus with one unpaired nucleon
carries the spin and the magnetism of that nucleon. If the nucleon were a point particle obeying Dirac's
equation, an odd proton would give moments on one pair of lines and an odd neutron (no charge, no moment)
none at all. Measured moments are of both signs and of similar size for odd protons and odd neutrons. With
the measured moments of the free proton and neutron the single-particle values (the Schmidt lines) bracket
nearly all the data, and nearly every nucleus falls inside the bracket, not on a line: the part that is
missing is nuclear structure (mixing of configurations, currents between nucleons). The eval therefore
separates three kinds of row: one that has nothing to say about nuclei, one that has a nucleon with spin
and an orbit and gets within about a magneton, and one that computes the structure.

**Data.** `data/iaea-livechart/ground_states_all_nuclides_incl_charge_radii.csv` (IAEA LiveChart, all
ground states, extraction of 2023-10-18), columns `jp`, `magnetic_dipole`, `unc_md`. The pack uses
other columns of this file in nuclear/charge-radii (`radius`) and nuclear/alpha-decay-half-lives
(half-life, decay modes, `qa`); the moments are used by no other eval. The 32 single-nuclide files of
the owner's folder 06 carry the same columns for calibration nuclides and add no case.

**Selection, fixed before any theory was run.** Of the 1684 odd-A nuclides in the table (A ≥ 3), 667 have a
magnetic moment. Kept are those whose spin and parity are printed as firm (a half-integer and a sign, no
brackets) and whose moment has an uncertainty: 549 nuclides, 170 of them with a negative moment. The
neutron and the proton are not cases: their moments are what a theory of nuclei may take as given.

**Target and error model, fixed before any theory was run.** The target is the tabulated moment with its
sign; the error is the tabulated uncertainty (median 0.003 μ_N), independent between nuclides. No floor is
added. The correlations along isotopic chains and the unknown provenance of some signs are listed under
`theory_laden` and are not in the error.

**What the verdicts will say.** The strict verdict of the Schmidt values will be FAIL by a very large
chi-squared, because they miss by tenths to two magnetons and the errors are thousandths. That is the
honest outcome: the single-particle picture is a zeroth order. Closeness on the 16-magneton prior says how
near a row is, and the "stated" verdict judges a row that returns its own error. A row that returns the
Schmidt value with an error as large as the distance between the two Schmidt lines will pass the stated
test and learn little; its closeness is what should be read.

**Who is favoured.** Quantum mechanics with spin, and the shell model; the status quo's nuclear part answers
with the textbook single-particle value, which we knew to be roughly right when we built the eval
(`selected_for`). Giving J and π as inputs favours single-particle formulae, which then need no knowledge
of the shell order. A theory of continuous nuclear matter (the liquid drop) has no spin and is expected
to decline, which is an honest outcome.

**Known weaknesses.** Evaluated values, not single measurements; correlated errors in isotopic chains
treated as independent; signs not always measured; some spin assignments rest on the moment itself;
deformed nuclei (rare earths, actinides) are in the sample although a single-particle orbit in a spherical
well is the wrong picture for them and their inclusion lowers every single-particle row's closeness.
