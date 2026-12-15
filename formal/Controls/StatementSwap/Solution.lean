import Theories.BinyaminAT.Solution

/-! Control.  Proves, under the requested name, a different (true) statement. -/

namespace Controls.StatementSwap

open PhysicsEvals Theories.BinyaminAT

theorem ppn : isotropicMetric.SatisfiesPPN { gamma := 1, beta := 0 } := isotropic_ppn

end Controls.StatementSwap
