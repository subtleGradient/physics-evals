# diosi-penrose-collapse

The gravity-related collapse model of Diósi and Penrose in its parameter-free form, from the test paper
arXiv:2111.13490 (`~/Uploads/01b_arxiv-outsider-toes/diosi-penrose-collapse/test__2111.13490.pdf`; Diósi is
one of its authors). Written by Claude (context th-outsider), 2026-12-15.

## What the model says

- A superposition of two positions of a mass is a superposition of two space-times, which is unstable. It
  decays in τ = ħ/ΔE, where ΔE is the gravitational self-energy of the difference of the two mass
  distributions (Eqs. 1–2, p.5).
- For point masses ΔE diverges, so the mass density must be smeared over a length R0. "Diósi suggests to
  introduce a new phenomenological parameter ...; Penrose instead suggests that the mass density of a
  particle is given by μ(r) = m|ψ(r, t)|²" (p.5). With Penrose's choice R0 is the size of the nuclear wave
  function, which is known for a crystal, and the model has **no free parameter**.
- The master equation (Eq. 3) that produces this decay also makes every particle diffuse, and charged
  particles radiate: Eq. (4), a rate proportional to G e² N²/(R0³ ω).

## What is computed here

One number: the counts this radiation adds in the Gran Sasso germanium detector,
sensitivity/R0³ = 1.8 × 10⁻²⁹ m³/(0.0503 × 10⁻¹⁰ m)³ ≈ 1.4 × 10⁵, where the data allow fewer than 109 at 95%
(`quantum/collapse-spontaneous-radiation`; shown, not counted, because the target is a limit). The row
fails by three orders of magnitude in counts, that is one order in R0: the paper's bound is R0 > 0.54 Å and
Penrose's value is 0.05 Å. "This rules out the natural parameter-free version of the Diósi–Penrose model"
(abstract).

Everything else is out of scope. The model is designed to leave atoms, molecules and photons as quantum
mechanics has them, and it surely agrees with the Bell tests and interference evals of `evals/quantum` to
far better than their errors; but that agreement would be quantum mechanics' calculation plus an
uncomputed correction, and the row does not borrow it.

## What is honest to say

- The row is owed this: the failure is of *Penrose's length*, not of the idea. With R0 free (Diósi) the
  model survives for R0 > 0.54 Å, "at the price of having a parameter whose value is unjustified" (p.17).
  A row with a fitted R0 would pass this eval by construction and predict nothing else here.
- The emission rate was derived by the authors of the test "to the first perturbative order", neglecting
  the electrons. A defender of the model can contest Eq. (4) (coloured noise, dissipation: the paper's
  refs. 46–48 for other collapse models); none of that is in the source, and none is implemented.
- The direct prediction, the decay time of a massive superposition, has not been tested by anyone.

## Who is favoured by this row existing

Quantum mechanics without collapse. The eval and the row were added together, knowing the outcome.
