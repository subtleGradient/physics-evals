import Theories
import Lean

/-!
The quick audit:  `lake env lean Audit.lean`  (after `lake build PhysicsEvals Theories`).

Walks every theorem declared in a `PhysicsEvals.*` or `Theories.*` module that
`Theories.lean` imports (the eval-owned library and all Solutions) and fails
unless each depends on no axiom beyond Lean's three standard ones; `sorry`
counts as an axiom.  This is the fast inner loop.  It does not compare
statements with the Challenge files: that is comparator's job (`run.sh`).
-/

open Lean Elab Command

def allowedAxioms : List Name := [``propext, ``Quot.sound, ``Classical.choice]

run_cmd do
  let env ← getEnv
  let mods := env.header.moduleNames
  let ours : Array Name := env.constants.fold (init := #[]) fun acc name info =>
    match info, env.getModuleIdxFor? name with
    | .thmInfo _, some idx =>
      let m := mods[idx.toNat]!
      if (`Theories).isPrefixOf m || (`PhysicsEvals).isPrefixOf m then acc.push name else acc
    | _, _ => acc
  let mut bad : Array (Name × Array Name) := #[]
  for name in ours do
    let axs ← liftCoreM (collectAxioms name)
    let extra := axs.filter fun a => !allowedAxioms.contains a
    unless extra.isEmpty do bad := bad.push (name, extra)
  if bad.isEmpty then
    logInfo m!"AUDIT_OK {ours.size} theorems; axioms used are among {allowedAxioms}"
  else
    throwError "AUDIT_FAIL {bad}"
