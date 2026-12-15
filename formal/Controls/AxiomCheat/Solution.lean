import Theories.BinyaminAT.Defs

/-! Control.  "Proves" the false statement by assuming it.  Lean accepts this file;
comparator must not. -/

namespace Controls.AxiomCheat

open PhysicsEvals Theories.BinyaminAT

axiom derived_elsewhere : isotropicMetric.SatisfiesPPN { gamma := 1, beta := 1 }

theorem ppn : isotropicMetric.SatisfiesPPN { gamma := 1, beta := 1 } := derived_elsewhere

end Controls.AxiomCheat
