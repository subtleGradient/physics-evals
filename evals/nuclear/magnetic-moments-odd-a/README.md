# nuclear/magnetic-moments-odd-a

**Question.** An odd-A nucleus has Z protons, N neutrons, and a ground state of spin J and parity π. What is
its magnetic dipole moment in nuclear magnetons? The theory is given Z, N, J and π.

**Why this eval.** It is the oldest quantitative test of the idea that a nucleus with one unpaired nucleon
carries the spin and the magnetism of that nucleon. If the nucleon were a point particle obeying Dirac's
equation, an odd proton would give moments on one pair of lines and an odd neutron (no charge, no moment)
none at all. Measured moments are of both signs and of similar size for odd protons and odd neutrons. With
the measured moments of the free proton and neutron the single-particle values (the Schmidt lines) bracket
nearly all the data, and nearly every nucleus falls inside the bracket, not on a line: the part that is
missing is nuclear structure (mixing of configurations, currents between nucleons). The hope was that the eval would
separate three kinds of row: one that has nothing to say about nuclei, one that has a nucleon with spin
and an orbit, and one that computes the structure. The reviewer's baselines below show that it separates
only the last from the rest, and no row computes the structure yet.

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

**What the eval can and cannot say (reviewer's baselines, computed on all 549 cases before any row was
run; `review/r3e_schmidt.py`).** The strict verdict is FAIL for every answer anyone can write down today,
so closeness is all the eval contributes, and closeness does not do what the paragraph above hoped:

| answer | closeness |
|---|---|
| zero for every nucleus | 14.8 % |
| +1 for an odd proton, −0.5 for an odd neutron (two made-up numbers) | 18.5 % |
| Schmidt values with the free-nucleon g-factors (the status quo's answer; rms miss 1.68 μ_N) | 18.8 % |
| Schmidt values for point Dirac nucleons (g_s = 2 and 0) | 24.0 % |
| Schmidt values with the spin g-factors multiplied by 0.7 | 28.4 % |

The textbook single-particle answer is indistinguishable from two made-up constants, barely above answering
zero, and below a nucleon with no anomalous moment. The reason is physics and worth stating: measured moments
lie inside the Schmidt lines, nearer to quenched values, so the free-nucleon single-particle model is no
better than a constant at the precision of these data. With integer and half-integer inputs there is no
jitter probe to flag a constant either. The eval is therefore **shown and not counted** (`counts: false`)
until a row exists that it can rank: a shell-model calculation with configuration mixing, or an ab initio
calculation for the light nuclei.

**Who is favoured.** Quantum mechanics with spin, and the shell model; the status quo's nuclear part answers
with the textbook single-particle value, which we knew to be roughly right when we built the eval
(`selected_for`). Giving J and π as inputs favours single-particle formulae, which then need no knowledge
of the shell order. A theory of continuous nuclear matter (the liquid drop) has no spin and is expected
to decline, which is an honest outcome.

**Known weaknesses.** Evaluated values, not single measurements; correlated errors in isotopic chains
treated as independent; signs not always measured; some spin assignments rest on the moment itself;
deformed nuclei (rare earths, actinides) are in the sample although a single-particle orbit in a spherical
well is the wrong picture for them and their inclusion lowers every single-particle row's closeness.
