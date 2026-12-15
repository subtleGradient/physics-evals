# dynamics/llr-nordtvedt

**Question.** The Earth owes 4.6×10⁻¹⁰ of its mass to its own gravitational
binding energy, the Moon 0.2×10⁻¹⁰. Both fall toward the Sun. Does the
difference in self-energy make them fall at different rates, and by how much?

**Why it is in the suite.** Laboratory tests of free fall say nothing about
gravitational energy: a laboratory body has 10⁻²⁷ of it. General relativity
says that gravity's own energy falls like everything else (the strong
equivalence principle); most other theories with an extra gravitational field
say it does not, and the size of the difference is a number each theory can
compute, the Nordtvedt parameter η. It is the cleanest test of whether
"gravity gravitates" the way inertia requires.

**Data.** One number. Lunar laser ranging, 1970–2004 (Williams, Turyshev &
Boggs, arXiv:gr-qc/0411113):

| quantity | value |
|---|---|
| Earth minus Moon, total difference of M_G/M_I from ranging | (−1.0 ± 1.4)×10⁻¹³ |
| laboratory test on Earth-like and Moon-like compositions | (+1.0 ± 1.4)×10⁻¹³ |
| **self-energy part (target)** | **(−2.0 ± 2.0)×10⁻¹³** |
| difference of self-energy fractions (input) | −4.45×10⁻¹⁰ |
| equivalent Nordtvedt parameter η | (4.4 ± 4.5)×10⁻⁴ |

**The handle.** `self_energy_weight_ratio` = 1 in the real world. A theory
answers (handle − 1 + η_theory) × (−4.45×10⁻¹⁰). The harness scales the handle
by 10⁻³ and expects the answer to move by 4.45×10⁻¹³; a theory that returns a
bare zero is flagged `asserted-null`. This is the same device as
`lorentz/free-fall-universality`, applied to gravitational instead of nuclear
binding energy.

**Scores** (full table in [../README.md](../README.md)). General relativity, Nordström,
Einstein-aether: zero (1 σ from the measured −2.0 ± 2.0), PASS, each with the kinematic response to the
handle. Brans–Dicke at ω = 5: −6.4×10⁻¹¹, FAIL at 317 σ. Newton: zero, PASS, flagged `asserted-null`.
The asymmetric-tensor manuscripts assert the weak principle only: abstains.

**Known weaknesses.**

- One datum, and it is a difference of two numbers of equal size and error,
  one from the sky and one from a laboratory.
- The newer ranging result (Biskupek et al. 2021, (−2.1 ± 2.4)×10⁻¹⁴ for the
  total) is six times sharper but has no published self-energy separation;
  with the same laboratory number the test would still be at 1.4×10⁻¹³.
- η mixes several post-Newtonian parameters; a theory with compensating terms
  passes.
- Nordström's scalar theory passes (η = 4β − γ − 3 = 0 with β = ½, γ = −1).
  The eval kills scalar-tensor theories with small ω, not scalar gravity as such.
