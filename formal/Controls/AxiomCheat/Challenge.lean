import Theories.BinyaminAT.Defs

/-! Control.  A false statement: the isotropic form with general relativity's `β`. -/

namespace Controls.AxiomCheat

open PhysicsEvals Theories.BinyaminAT

theorem ppn : isotropicMetric.SatisfiesPPN { gamma := 1, beta := 1 } := sorry

end Controls.AxiomCheat
