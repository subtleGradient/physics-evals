import Theories.Registry.Defs

/-!
Prints the registry as JSON:  `lake env lean --run EmitClaims.lean`.

Everything printed is computed by Lean from the very constants the theorems in
`Theories/*/Challenge.lean` are about: the claimed `γ`, `β`, the observable
factors evaluated on them in `ℚ`, and the rational line element sampled at a
few values of `w = μ/(r c²)`.  Rationals are printed exactly, as "num/den".
-/

open PhysicsEvals Theories

def ratStr (q : ℚ) : String := "\"" ++ toString q.num ++ "/" ++ toString q.den ++ "\""

def field (k v : String) : String := "\"" ++ k ++ "\": " ++ v

def obj (fs : List String) : String := "{" ++ ", ".intercalate fs ++ "}"

def arr (xs : List String) : String := "[" ++ ", ".intercalate xs ++ "]"

/-- Mercury-like, then progressively stronger fields, so that terms beyond the
leading order are compared too. -/
def samples : List ℚ := [mkRat 1 40000000, mkRat 1 100000, mkRat 1 1000, mkRat 1 100, mkRat 1 10]

def sampleJson (m : RatMetric) (w : ℚ) : String :=
  obj [field "w" (ratStr w), field "dA" (ratStr (m.A w - 1)),
       field "dB" (ratStr (m.B w - 1)), field "dC" (ratStr (m.C w - 1))]

def entryJson (e : Entry) : String :=
  let γ := e.claim.gamma
  let β := e.claim.beta
  obj [field "ids" (arr (e.ids.map fun s => "\"" ++ s ++ "\"")),
       field "extra_pull" (arr (e.extraPull.map fun s => "\"" ++ s ++ "\"")),
       field "gamma" (ratStr γ), field "beta" (ratStr β),
       field "perihelion_factor" (ratStr (perihelionFactor γ β)),
       field "deflection_factor" (ratStr (deflectionFactor γ)),
       field "shapiro_factor" (ratStr (shapiroFactor γ)),
       field "geodetic_factor" (ratStr (geodeticFactor γ)),
       field "nordtvedt_eta" (ratStr (nordtvedtEta γ β)),
       field "static_metric_samples" (arr (samples.map (sampleJson e.metricQ)))]

def main : IO Unit :=
  IO.println ("[\n  " ++ ",\n  ".intercalate (registry.map entryJson) ++ "\n]")
