# particle/gauge-coupling-unification

**Question.** If the electromagnetic, weak and strong couplings meet at one high energy, and two of
them are given at the Z mass, what is the third there? The theory is given the MS-bar values of
1/alpha and sin^2(theta_W) at the Z mass, and the Z mass; it answers alpha_s(M_Z).

**Why this eval.** It is the one place where a grand-unified theory makes a number that can be
compared with a measurement to a per cent, and the one place where low-energy supersymmetry made a
quantitative prediction that worked (1991, with the LEP measurements). The same calculation with the
Standard Model's particle content alone misses by a wide margin. The board had no cell for either
statement.

**Data.** PDG: 1/alpha-hat(M_Z) = 127.930 +- 0.008 and s-hat_Z^2 = 0.23129 +- 0.00004 (2024 review,
pp. 186 and 188) as inputs; alpha_s(M_Z) = 0.1180 +- 0.0009 (2025 QCD review, Eq. 9.25) as the target.
Typed into `data/pdg-rpp-typed/gauge_couplings_mz.yaml` with page and sentence, and re-read against the
PDFs by a second reader (audit-2).

**Error model (fixed before any theory was run).** Gaussian with the PDG error of alpha_s; verdict by
p-value (pass above 0.0027). The input errors are worth 0.00015 in the answer and are not added. One
case, one number, no holdout.

**Who is favoured by this eval existing.** Supersymmetric unification (`susy-gut`). The eval was
added on 2026-12-15 by the same hand that wrote the two theories that answer it, knowing the measured
alpha_s and knowing in advance which particle content hits and which misses. The benchmark of the
supersymmetric row (all superpartners at 1 TeV) was fixed for another row (`susy-mssm`) before this eval existed,
but by someone who knew this answer too. A reader should also know what is *not* on the board: the
searches that have not found superpartners, and the proton decay that minimal unified theories
predict and experiments exclude. One hit on an eval chosen because the theory hits it is weak evidence.

**What the status quo scores.** Nothing: the Standard Model assumes no unification, and alpha_s is
one of its inputs.

**Known weaknesses.**

- The inputs are Standard-Model fit results (see `theory_laden` in eval.yaml).
- The answer of a unified theory depends on the masses of the new particles near the unification
  scale (threshold corrections), which a theory has to state or leave as its uncertainty; the eval
  cannot check them.
- An answer here is a consistency check of a hypothesis, not a direct test of unification. The direct
  test is proton decay.
- Historically the prediction was made the other way round (sin^2(theta_W) from alpha and alpha_s);
  predicting alpha_s is equivalent and is the less precisely measured of the two, so it is the
  more forgiving direction.
