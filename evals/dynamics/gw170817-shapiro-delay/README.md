# dynamics/gw170817-shapiro-delay

**Question.** The gravitational wave and the gamma rays of 17 August 2017
crossed the outer Milky Way together. A gravitational potential delays signals
that cross it (the Shapiro delay). Was the gravitational wave delayed by the
same amount as the light?

**Why it is in the suite.** The dark matter of a galaxy is known only through
the gravity it exerts on orbits and on light. A theory that replaces it by a
change in the law of gravity has to decide what gravitational waves do in the
region where, on the standard account, the dark matter is: follow the same
enhanced potential as light, or the potential of the visible matter only.
In the second case the wave crosses the Milky Way's halo months faster than
the light. This eval is the measurement that decides it, and it is
independent of how fast either signal travels in empty space.

**Data and reduction.** The same arrival lag as `dynamics/gw170817-speed`
(+1.74 ± 0.05 s, emission lag assumed between 0 and 10 s), so the wave took
between 1.74 s less and 8.26 s more than the light: **(+3.3 ± 2.9) s** as the
mean and standard deviation of a flat distribution. The paper (Sec. 4.3)
models the Milky Way outside 100 kpc as a point mass of 2.5×10¹¹ M☉ and quotes
−2.6×10⁻⁷ ≤ γ_GW − γ_EM ≤ 1.2×10⁻⁶ for a delay −(1+γ)/c³ ∫U dl; with the typed
inputs `build.py` finds (−2.5×10⁻⁷, +1.2×10⁻⁶) (`meta`, and a unit test). Each
signal's own delay on that path is 2(GM/c³) ln(26 Mpc/100 kpc) = 1.37×10⁷ s,
159 days, in general relativity. The eval asks for the *difference* in seconds.

**Not counted.** `counts: false`: the measured number is already counted by
`dynamics/gw170817-speed`. The two evals read one lag in two ways (all of it
vacuum speed, or all of it potential); a theory with both effects should be
judged on their sum, which neither eval does.

**Scores** (full table in [../README.md](../README.md)). General relativity, Brans–Dicke,
Einstein-aether at c₁₃ = 0: zero, PASS (−1.1 σ, the same box-to-Gaussian artefact
as in the speed eval). Nordström: zero, PASS, because neither signal is
delayed at all; the absence of any Shapiro delay is tested elsewhere.
`dark-matter-emulator` (light on the enhanced potential, waves on the visible
matter's): −1.33×10⁷ s, the wave 154 days early, FAIL at 4.6×10⁶ σ. Newton with
corpuscular light: +6.8×10⁶ s, FAIL. The asymmetric-tensor manuscripts give
light two refractive indices near a galaxy and gravitational waves none:
abstains; its fragment says which statement would decide it.

**Known weaknesses.**

- One event; the emission window is an assumption, as in the speed eval.
- The mass model is a point mass, a 95% lower bound, outside 100 kpc only. A
  fuller model makes the test stronger, not weaker.
- The mass comes from halo kinematics read with Newtonian gravity. For a
  theory without dark matter it stands for "the potential that orbits and
  light respond to"; such a theory could contest that the potential at
  100 kpc to 26 Mpc is what the point-mass formula says.
- Zero is the cheapest answer; theories that answer it are flagged
  `insensitive`.
