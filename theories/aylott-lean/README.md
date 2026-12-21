# aylott-lean

The medium of [theories/aylott](../aylott/) implemented a second time, in Lean 4, as
[theories/bohr-lean](../bohr-lean/) repeats theories/bohr.  The physics is that row's; see its README.

Layout (Float throughout):

- `Main.lean` — the protocol (hello/ready, predict/reply, bye) over JSON lines, with the toolchain's `Lean.Data.Json`.
- `Aylott/Medium.lean` — the hidden phase, its projected-displacement measure, sign readouts, exact piecewise
  integration over phi (split the circle at the readouts' zeros, integrate each arc in closed form).
- `Aylott/Apparatus.lean` — calibration fits (Gauss-Newton with analytic derivatives) and sigma.
- `Aylott/Bell.lean` — one handler per observable.

Status: phase 1.  Every observable abstains; the C4 physics is to be written per
`theories/aylott/derivations/C4_DESIGN.md`, computed by integrating over the hidden phase.
