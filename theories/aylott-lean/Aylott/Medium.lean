/-
The medium (C1-C3 of theories/aylott/README.md): one string per pair of systems, a hidden phase phi
on the circle, the projected-displacement measure over phi, and each end's result read by a sign.

Phase 1 holds only the shape: the physics is written in phase 2 per
theories/aylott/derivations/C4_DESIGN.md.  Everything here is computed by the mechanism, by
integrating over phi, never by a closed-form quantum expression.
-/
namespace Aylott.Medium

/-- A result read at one end: +1 or -1. -/
inductive Sign where
  | plus
  | minus
  deriving DecidableEq, Repr

def Sign.value : Sign → Float
  | .plus => 1
  | .minus => -1

def Sign.flip : Sign → Sign
  | .plus => .minus
  | .minus => .plus

theorem Sign.flip_flip (s : Sign) : s.flip.flip = s := by cases s <;> rfl

/-- A half-open arc [lo, hi) of the hidden phase on which every readout is constant.  Exact
integration over phi splits the circle at the zeros of the readouts and integrates the measure's
density in closed form on each arc. -/
structure Arc where
  lo : Float
  hi : Float

end Aylott.Medium
