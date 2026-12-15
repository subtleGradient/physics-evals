# cosmology/planck2018-acoustic-scale

**Question.** The acoustic peaks of the cosmic microwave background mark how far sound had travelled in
the primordial plasma when it became transparent, seen today at one angle: θ* = r_s(z*)/D_M(z*). What is it?

**Why it is here.** Planck measures it to 0.03%, which makes it the tightest single number in cosmology. In
the standard model it is not a prediction: θ* is one of the six fitted parameters, and "the Hubble constant
from the CMB" is what comes out when the measured θ* is imposed on flat ΛCDM. The eval puts that step on the
board. For a theory that can compute an early-universe sound horizon from its own physics, it is a
demanding test; for the rest it is a question they cannot answer, which is also information.

**Data.** 100θ* = 1.04110 ± 0.00031 (Planck 2018 results VI, arXiv:1807.06209, Table 2, base ΛCDM,
TT,TE,EE+lowE+lensing), typed into `data/planck-2018/cmb_summary.yaml` with page references.

**What the theory sees.** The redshift of last scattering, z* = 1089.92, and the baryon density
Ω_b h² = 0.02237, both from the same Planck fit. The CMB temperature is a harness constant (`T_cmb`). It
returns `theta_star_100`.

**Scoring.** One number, its published error, nothing profiled.

| theory | verdict | closeness | χ² / dof | Δχ² vs best | σ |
|---|---|---|---|---|---|
| status-quo | PASS | 100.0% | 0.1 / 1 | +0.0 | 0.2 |
| milne | ABSTAIN | | | | |
| asymmetric-tensor | ABSTAIN | | | | |
| eds | PASS | 94.6% | 2.4 / 1 | +2.3 | 1.5 |
| tired-light | ABSTAIN | | | | |
| newton | ABSTAIN | | | | |

(2026-12-15.) status-quo fits H0 to this number, jointly with its other counted evals: 68.85 km/s/Mpc at
Ω_m = 0.295, with r* = 145.1 Mpc and D_M(z*) = 13 934 Mpc. It states an uncertainty of one part in a thousand
on its own calculation (massless neutrinos, inputs taken at face value). As a check of the machinery (`tests/test_pe_cosmology.py`, `AgainstPlanckTable`): at
Planck's own parameters (Ω_m = 0.3153, H0 = 67.36), with one neutrino of 0.06 eV removed from the early matter
density, the same integral gives r* = 144.43 Mpc and r_drag = 147.09 Mpc, Planck's tabulated values, to 3 parts
in 10⁵; with massless neutrinos only, as in the theory, r* is 0.11% and θ* 0.07% lower.

Einstein–de Sitter also passes, with H0 = 46.85: a critical-density universe fits the position of the
acoustic peaks if the Hubble constant is below 50, as was argued until the early 2000s. The eval alone
cannot tell the two apart; the distance ladder and the supernovae do. Milne (no matter, no radiation, so
no finite sound horizon), the Euclidean Hubble law and the asymmetric-tensor manuscripts (no early-universe
statement) abstain.

**Known weaknesses.**

- **A fitted parameter of the standard model is used as if it were an observation.** θ* is determined mainly
  by peak positions, which makes it the most model-independent of the six, but it is still extracted with
  ΛCDM perturbation theory. A theory with different pre-recombination physics should read a PASS as
  "compatible with the ΛCDM reduction".
- **The inputs are uncertain and the eval does not propagate that.** Ω_b h² ± 0.7% moves the standard
  calculation of θ* by 0.065%, twice the quoted error of θ*; z* ± 0.25 by 0.015%. The strict verdict is
  therefore sharper than the data justify for a theory that takes the inputs at face value: 0.1% is the
  honest scale, and a theory should state it as its own sigma.
- A calculation with massless neutrinos differs from Planck's by 0.07% in θ*, twice the quoted error.
- One number. Any theory with one free scale that enters θ* can fit it; the test is in what that value then
  implies elsewhere ([cosmology/shoes-distance-ladder](../shoes-distance-ladder/README.md),
  [cosmology/desi-dr2-bao-absolute](../desi-dr2-bao-absolute/README.md)).
- The compressed "distance priors" of Chen, Huang & Wang (arXiv:1808.05724) were considered and not used:
  their l_A = 301.471 rests on an approximate sound-horizon formula and differs from π/θ* = 301.757 by three
  times its quoted error. They are typed in the data file for reference.
- Typed numbers, read once; they await a second reader.

**Selftest (2026-12-15).** noise: FAIL, closeness −10%, χ²/dof ≈ 4 × 10⁷. oracle: PASS at 100%, flagged
`lookup-like`. Mutation: FAIL, χ²/dof 25.
