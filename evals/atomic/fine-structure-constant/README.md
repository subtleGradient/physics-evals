# atomic/fine-structure-constant

**Question.** What is the fine-structure constant? No input is given.

**Why this eval.** Every working theory takes α from experiment. A theory that claims to derive
it makes the boldest prediction available in physics: one dimensionless number known to
1.6 × 10⁻¹⁰. The eval checks such a claim twice. *Structurally:* `forbidden_constants` lists α and
the four harness constants that are α in disguise (ε₀, μ₀, R∞, a₀, given the exact h, c, e and the
measured m_e); a theory that consumes any of them anywhere is refused before it is asked, and
shows as ERROR `circular`. *Numerically:* against 7.297 352 5643(11) × 10⁻³ (CODATA 2022).

**Results (2026-12-15, run here).**

| theory | verdict | closeness | note |
|---|---|---|---|
| eddington | FAIL | 37.9% | 1/137 exactly: 2.6 × 10⁻⁴ off, 1.7 × 10⁶ σ; consumes no constant |
| asymmetric-tensor | ERROR (circular) | | consumes alpha and epsilon_0 |
| status-quo | ABSTAIN | | the Standard Model takes α as an input and says so: it does not implement the observable |
| bohr, dirac, newton | ABSTAIN | | |

**Why asymmetric-tensor is refused, exactly.** Its manifest lists `alpha` in two fragments and
`epsilon_0` in one:

- `observables.d/atomic.yaml` (modules/atomic.py): the shell energies E_n = −Z²α² m_e c²/2n²,
  the binding energy m_e c²(1 − √(1 − (Zα)²)) and the helium closure all take α as a number; the
  declared `constants.alpha` is the manuscript's "recovery" α = e²/(4πε₀ħc), which needs ε₀.
- `observables.d/particle.yaml` (modules/particle.py, another pack): a_e = α/2π.

The manuscripts do the same. They introduce α as a property of the medium (the ratio of shear to
bulk capacity) and then insert the measured value:
"α ≡ (Kξ₀)² = v_s²/c² = v_drift/c ≈ 1/137.036 (measured in atomic spectroscopy as the
fine-structure constant)"
([Cavitation Mechanics L135](https://github.com/lilalittle/asymmetric-tensor/blob/1e07bee2e765b237301ef8e69491dc4f3957f010/Cavitation%20Mechanics/Cavitation%20Mechanics.tex#L135));
the Coulomb force constant is defined as 𝒦_τ = αħc
([Cheat Sheet L4019–L4022](https://github.com/lilalittle/asymmetric-tensor/blob/1e07bee2e765b237301ef8e69491dc4f3957f010/Continuum%20Mechanics/Cheat%20Sheet%20-%20Condensed.tex#L4019-L4022));
and the step presented as recovering α equates that force with the measured e²/4πε₀r²
([Cheat Sheet L4468–L4476](https://github.com/lilalittle/asymmetric-tensor/blob/1e07bee2e765b237301ef8e69491dc4f3957f010/Continuum%20Mechanics/Cheat%20Sheet%20-%20Condensed.tex#L4468-L4476)),
which returns the α that was put in. The "twelve-way equivalence" of α
([L1773–L1778](https://github.com/lilalittle/asymmetric-tensor/blob/1e07bee2e765b237301ef8e69491dc4f3957f010/Continuum%20Mechanics/Cheat%20Sheet%20-%20Condensed.tex#L1773-L1778))
has two members that are not definitions: α = 2m_e/m_π± (1/136.57) and α = 2π a_e (1/137.24).
Both need a measured input that the harness does not hand out, so they are not implemented; as
predictions of α they would fail at the third digit.

**How the refusal works** (tested in [../tests/test_atomic.py](../tests/test_atomic.py)):
harness/run.py compares `forbidden_constants` with the theory's whole list of consumed
constants, merged over all its modules. That is the right granularity for the claim "this
theory predicts α", and it means a theory cannot keep α out of one module and use it in another.

**Known weaknesses.**

- No accepted theory passes or could pass; the eval ranks nothing among working theories. Its
  purpose is to hold a place where a derivation is checked, and to show (with eddington) what
  a non-circular failure looks like: three digits from two small integers has happened before.
- The CODATA value is the output of an adjustment that uses QED (see `theory_laden`).
- The refusal is by declared constants. A theory that hard-codes 0.0072973… in its source is
  not caught here; it is caught by the knob-bit count.
- The prior (log-uniform over four decades) is a convention; it sets the closeness of a
  three-digit answer to about 38%.

**Selftest (2026-12-15).** noise FAIL; oracle PASS at 100%, carrying more bits than it matches
(no jitter or off-grid probe is possible: the question has no inputs); mutation detected;
provenance verified.
