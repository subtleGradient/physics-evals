# 0006 — the derivation steps, machine-checked

The steps of `fluid4d` and its two drafts that can be stated exactly are Lean 4
theorems: [../theories/fluid4d/derivations/lean/](../theories/fluid4d/derivations/lean/),
66 named theorems in eight files, built offline against the pinned Mathlib, no
`sorry`, no axiom beyond Lean's three. `check.sh` rebuilds everything in a sandbox,
audits every declaration, and first proves that the audit rejects a planted hidden
`sorry` and a planted hidden axiom.

What is checked, in the README's own order: the inflow's acoustic metric is the
Schwarzschild form and the time shift that diagonalizes it is forced; the inflow
gives Newton's acceleration and does not conserve a fluid of uniform density; one
conserved fluid near equilibrium is Λ plus matter, with the error bounded; the
limits, bounds and monotonicity of the galactic response and the Tully–Fisher limit;
the slow-roll tilt and tensor ratio of the R² potential in closed form; the static
ground state of the Madelung fluid; the kinematics of the two-way light-speed
anisotropy; that a stress has no rest frame if and only if it is proportional to the
metric; that the incompatibility of a strain is the linearized Einstein tensor.

What is not, stated first in that directory's README: **Lovelock's theorem**, on
which the whole gravity sector rests, is cited. So is everything borrowed from
general relativity, the stability argument that selects R², and P6 itself, which is
a postulate.

The formalization was worth doing for what it corrected. Nine statements in the
lead's prose and code were wrong or loose and are fixed: a sign; a conservation
claim that needs "of uniform density"; a docstring that described Bohr's orbit and
called it the Madelung fluid (whose ground state does not flow); "n_s = 1 − 2/N"
presented as exact when it is the leading order (the module now uses the exact
slow-roll expressions); "P2 allows only R²" (it allows two terms; stability picks
one); "motion is undetectable by P2" (it needs P4); a capillarity called a stress.
None changed a verdict. All would have been found by a referee.
