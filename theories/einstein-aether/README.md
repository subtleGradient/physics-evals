# einstein-aether

General relativity plus a dynamical unit timelike vector field u, the aether
(Jacobson & Mattingly 2001). Matter couples to the metric only. The aether's
action is the most general one with two derivatives:

    L = R − [c₁ gᵃᵇ g_mn + c₂ δᵃ_m δᵇ_n + c₃ δᵃ_n δᵇ_m − c₄ uᵃuᵇ g_mn] (∇_a uᵐ)(∇_b uⁿ) + λ(u·u + 1)

Four dimensionless couplings. General relativity is c₁ = c₂ = c₃ = c₄ = 0.

## Why it is here

It is the best-studied covariant theory in which gravity has a local rest
frame, and so the natural serious comparator for any theory in which gravity
is the state of a medium. Everything such a theory has to face is worked out
for it in closed form: three kinds of waves with three speeds, preferred-frame
effects in the solar system, modified radiation from binaries. Each is a
function of the couplings, and each eval of the dynamics pack removes a piece
of the parameter space.

## What the sources give, and what this directory implements

Sources on this machine: Jacobson's status report (arXiv:0801.1547), Oost,
Mukohyama & Wang (arXiv:1802.04303), Will's review (arXiv:1403.7377,
Sec. 3.3.4), Jacobson & Mattingly on the wave modes (arXiv:gr-qc/0402005).
With c₁₃ = c₁ + c₃, c₁₄ = c₁ + c₄, c₁₂₃ = c₁ + c₂ + c₃:

| quantity | formula | eval that constrains it |
|---|---|---|
| speed² of tensor waves | 1/(1 − c₁₃) | dynamics/gw170817-speed: \|c₁₃\| ≲ 10⁻¹⁴ |
| speed² of vector waves | (2c₁ − c₁² + c₃²)/(2c₁₄(1 − c₁₃)) | none here (no Čerenkov eval): must be ≥ 1 |
| speed² of scalar waves | c₁₂₃(2 − c₁₄)/(c₁₄(1 − c₁₃)(2 + c₁₃ + 3c₂)) | none here: must be ≥ 1 |
| Newton's constant | G/(1 − c₁₄/2) | absorbed in the measured G |
| α₁ | −8(c₃² + c₁c₄)/(2c₁ − c₁² + c₃²)  (= −4c₁₄ when c₁₃ = 0) | dynamics/preferred-frame-gravity: c₁₄ ≲ 2×10⁻⁵ |
| α₂ | α₁/2 − (2c₁₃ − c₁₄)(c₁₃ + c₁₄ + 3c₂)/(c₁₂₃(2 − c₁₄))  (≈ −c₁₄/2 when c₁₃ = 0, c₁₄ ≪ c₂) | the same: c₁₄ ≲ 4×10⁻⁹ from the pulsar limit |
| β, γ, ξ | 1, 1, 0 for any couplings | gravity pack: as general relativity |
| Nordtvedt η | −α₁ + ⅔α₂ | dynamics/llr-nordtvedt (weaker than the above) |
| quadrupole radiation | (G_N 𝒜[c]/5) (d³Q/dt³)², 𝒜 → 1 as c → 0; 𝒜 not printed in the sources | dynamics/binary-pulsar-orbital-decay: would bound c at about 10⁻⁴ if 𝒜 were known |
| neutron-star sensitivities | "scale as c" , not computed in the sources | same |

## The declared point

c₁ = 10⁻⁸, c₂ = 10⁻⁸, c₃ = −10⁻⁸, c₄ = −9×10⁻⁹, so c₁₃ = 0 and c₁₄ = 10⁻⁹. It lies in
region (i) of Oost et al. (their Eq. 3.23: c₁₃ = 0, 0 < c₁₄ ≤ 2×10⁻⁷,
c₁₄ ≲ c₂ ≲ 0.095, and c₁₄ ≲ c₁), pushed further down so that α₂ = −4.5×10⁻¹⁰
is inside the millisecond-pulsar limit that Will's table gives (2×10⁻⁹). The
wave speeds are 1 (tensor), √10 (vector) and √10 (scalar) times the speed of
light; α₁ = −4×10⁻⁹.

At this point the theory is general relativity to parts in 10⁸, and that is
the finding: the allowed region is a thin neighbourhood of the origin. The
four couplings cost knob bits and buy nothing that general relativity does not
already deliver. `theories/einstein-aether-2008` is the same code at the
couplings the theory's 2008 status report considered viable.

## Flags to expect

- `asserted-null` on dynamics/preferred-frame-gravity. The module responds to
  the eval's handle (it moves c₁₃, which is what sets the tensor speed), but at
  couplings of 10⁻⁸ a step of 10⁻³ in the speed is far outside the linear regime
  and the response is not the kinematic one. The flag is fair for a simpler
  reason: nothing in the theory makes α₁ and α₂ vanish; they are small because
  the couplings were chosen small. (In the linear regime, c₁₃ ≪ c₁, c₂ and
  c₁₄ → 0, the theory gives α₂ = c₁₃ = 1 − 1/r², the same size as the kinematic
  argument in the eval's README and the opposite sign.)
- The two binary-pulsar evals are out of scope.  The first-order timing
  formulas and the quadrupole formula are general relativity's, as the sources
  say they are up to corrections of the order of the couplings that the sources
  do not print; until turn 5 they were borrowed from status-quo and returned
  with that size as uncertainty, which made them general relativity's cells.

## Not implemented

The static, spherically symmetric "static aether" solution (it depends on c₁₄
only and differs from Schwarzschild at relative order c₁₄) for the gravity
pack; the function 𝒜[c] and the sensitivities, which are in Foster's papers
and not on this machine.
