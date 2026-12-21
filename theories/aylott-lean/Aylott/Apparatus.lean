/-
The apparatus (A1, A2 of theories/aylott/README.md): fits of the few numbers an eval's calibration
sample offers (intact fraction, a turn of one laboratory's axes, per-analyser contrasts), by
Gauss-Newton with analytic derivatives, and the sigma reported with a prediction.

Phase 1: the shape only.
-/
namespace Aylott.Apparatus

/-- A calibration fit: the fitted numbers, their count (sent as `fitted`) and the residual chi2. -/
structure Fit where
  values : Array Float
  chi2 : Float

def Fit.count (fit : Fit) : Nat := fit.values.size

end Aylott.Apparatus
