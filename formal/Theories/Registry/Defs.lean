import Theories.Standard.Defs
import Theories.BinyaminAT.Defs
import Theories.Nordstrom.Defs
import Theories.ClaudeMedium.Defs

/-!
# The registry: which implementation each formal claim is about

One entry per static line element.  `ids` are harness labels
(`theory` or `theory@variant`, as in `LEADERBOARD.md`).  `EmitClaims.lean` prints
this list as JSON; `crosscheck.py` compares it with what each implementation
returns.  `Challenge.lean` next to this file states what makes the printed
numbers mean something: each entry is tied to one named line element.
-/

namespace Theories

open PhysicsEvals

structure Entry where
  /-- harness labels of the implementations that use this line element -/
  ids : List String
  /-- the line element on rationals -/
  metricQ : RatMetric
  /-- its claimed Eddington–Robertson parameters -/
  claim : PPNClaim
  /-- labels among `ids` whose implementation adds to orbits a pull that is not
  in this line element; the orbital factors are then not claimed for them -/
  extraPull : List String := []

def registry : List Entry :=
  [ { ids := ["standard"],
      metricQ := Standard.metricQ, claim := Standard.claim },
    { ids := ["binyamin-at@isotropic"],
      metricQ := BinyaminAT.isotropicMetricQ, claim := BinyaminAT.isotropicClaim },
    { ids := ["binyamin-at@areal"],
      metricQ := BinyaminAT.arealMetricQ, claim := BinyaminAT.arealClaim },
    { ids := ["nordstrom"],
      metricQ := Nordstrom.metricQ, claim := Nordstrom.claim },
    { ids := ["claude-medium@river", "claude-medium@elastic",
              "claude-medium@capillary-simple", "claude-medium@capillary"],
      metricQ := ClaudeMedium.metricQ, claim := ClaudeMedium.claim,
      extraPull := ["claude-medium@capillary-simple", "claude-medium@capillary"] } ]

/-- The line elements the entries are about, in the same order.  (Real-valued,
hence not computable; `registry` is the computable shadow that gets printed.) -/
noncomputable def lineElements : List StaticMetric :=
  [ Standard.metric, BinyaminAT.isotropicMetric, BinyaminAT.arealMetric, Nordstrom.metric,
    ClaudeMedium.metric ]

end Theories
