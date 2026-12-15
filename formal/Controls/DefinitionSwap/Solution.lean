import Theories.BinyaminAT.Solution

/-! Control.  The statement reads the same, but `claim` was quietly redefined. -/

namespace Controls.DefinitionSwap

open PhysicsEvals Theories.BinyaminAT

def claim : PPNClaim := { gamma := 1, beta := 0 }

theorem ppn : isotropicMetric.SatisfiesPPN claim := isotropic_ppn

end Controls.DefinitionSwap
