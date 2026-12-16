# quantum/collapse-spontaneous-radiation

**Question.** Does ordinary matter, left alone, emit radiation that no known radioactivity accounts for?
Asked of one experiment: how many counts between 1000 and 3800 keV does such emission add in a shielded
germanium detector run for 62 days under the Gran Sasso mountain?

**Why it is here.** Models in which the wave function collapses by itself must shake charged particles a
little, and shaken charges radiate. In the model of Diósi and Penrose the collapse is tied to gravity and has
one length, R0, which smears the mass density. Penrose's proposal fixes it: R0 is the size of the wave
function of the nuclei, so the model has no free parameter and predicts a definite rate. Donadi et al.
(arXiv:2111.13490; Diósi is an author) computed the rate (their Eq. 4),

    dΓ/dω = (2/3) G e² N² N_atoms / (π^{3/2} ε₀ c³ R0³ ω),

and looked for it. This is the test paper in `~/Uploads/01b_arxiv-outsider-toes/diosi-penrose-collapse`.

**Data** (typed in `data/collapse-underground/donadi2020.yaml`, pages there, checked by
`data/collapse-underground/check_typed_numbers.py`):

| | |
|---|---|
| measured counts in the window | 576 |
| simulated background (known radioactivity, GEANT4) | 506 (expected value 508 in the authors' bookkeeping) |
| 95% upper limit on the expected total | 617 |
| so: signal counts, 95% upper limit | 109 |
| sensitivity: signal counts = a / R0³ | a ≈ 1.8 × 10⁻²⁹ m³ |
| the paper's result | R0 > 0.54 × 10⁻¹⁰ m at 95% |
| Penrose's R0 for germanium at 77 K, from the Debye–Waller factor B = 0.20 Å² | 0.05 × 10⁻¹⁰ m |

**What the theory sees.** The sensitivity coefficient with its definition, the spread of the nuclei about
their lattice sites (0.0503 × 10⁻¹⁰ m, computed from B), the window, the duration and the material. It returns
the number of signal counts it expects. Three further questions with other sensitivities and spreads are
asked and not scored.

**Error model (fixed before any theory was run; it is ours).** The paper gives a one-sided limit, not a
measurement with an error bar. We score a Gaussian centred on zero whose one-sided 95% point is the paper's
limit: σ = 109/1.645 = 66 counts. PASS for χ² ≤ 2, TENSION to 4, FAIL beyond.

What the numbers mean:

- no spontaneous emission (quantum mechanics): 0 counts, at the centre;
- Diósi–Penrose with Penrose's R0: 1.8 × 10⁻²⁹/(0.0503 × 10⁻¹⁰)³ ≈ 1.4 × 10⁵ counts, 2,000σ. The paper's
  words: "Penrose's proposal for a gravity-related collapse of the wave function, in the present formulation,
  is ruled out" (p.17);
- Diósi–Penrose with R0 left free: the eval turns into the paper's bound, R0 > 0.54 Å, and such a row would
  have to declare R0 as a number fitted to this eval.

**Not counted.** Because the target is a limit turned into a Gaussian centred on the status quo's answer, and
the background simulation has no published error, the eval is shown and not counted (`counts: false`,
reviewer's ruling of 2026-12-15). It still shows what matters: the parameter-free model predicts about
140,000 counts against a limit of 109.

**Who is favoured by this eval existing.** Standard quantum mechanics: zero is the centre of the Gaussian by
our construction, and the eval was added knowing that it passes and that the parameter-free collapse model
fails (`selected_for`). The measured count is in fact 70 above the simulated background (2.8 Poisson σ if the
simulation were exact); the authors ascribe this to what the simulation leaves out and so do we. A theory
predicting an emission of that size would pass here, unnoticed.

**Known weaknesses.**

- One experiment, one number, and a limit turned into a Gaussian.
- The sensitivity holds for one spectral shape (∝ N²/ω per atom). Other collapse models (CSL, with its two
  parameters; dissipative or coloured-noise versions, which the paper discusses on p.17–18 as ways out) have
  other rates and cannot be scored from the printed numbers; they should abstain.
- The background model has no stated uncertainty.
- The test is of the radiation the collapse noise implies, computed to first order and without the
  electrons (the authors call this conservative). It does not test the collapse time of a superposition
  directly; no experiment has.
