import Theories.BinyaminAT.Defs

/-! Control.  The claim is a named definition; the statement is false for it. -/

namespace Controls.DefinitionSwap

open PhysicsEvals Theories.BinyaminAT

def claim : PPNClaim := { gamma := 1, beta := 1 }

theorem ppn : isotropicMetric.SatisfiesPPN claim := sorry

end Controls.DefinitionSwap
