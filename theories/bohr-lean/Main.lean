/-
Bohr 1913, a second implementation of theories/bohr, written in Lean 4 to show
that the interface is language-agnostic: it must score exactly as the Python one.

One electron: E_n = -(1/2) μ c² (Z α)² / n², μ the reduced mass; the same for every l and j.
Two electrons, ground level: both on one circle at opposite ends of a diameter, so each
sees the charge Z - 1/4 and the pair has energy -2 (Z - 1/4)² Rydberg.
-/
import Lean.Data.Json
open Lean

structure Constants where
  alpha : Float
  electronMass : Float
  atomicMassUnit : Float
  lightSpeed : Float
  planck : Float
  charge : Float

/-- (1/2) μ c² α² for the reduced mass μ, in joule. -/
def rydbergJoule (k : Constants) (nuclearMassU : Float) : Float :=
  let nucleus := nuclearMassU * k.atomicMassUnit
  let reduced := k.electronMass * nucleus / (k.electronMass + nucleus)
  reduced * (k.lightSpeed * k.alpha) * (k.lightSpeed * k.alpha) / 2

def bindingJoule (k : Constants) (nuclearCharge nuclearMassU n : Float) : Float :=
  rydbergJoule k nuclearMassU * nuclearCharge * nuclearCharge / (n * n)

def number (object : Json) (key : String) : Except String Float := do
  let value ← object.getObjVal? key
  let parsed ← value.getNum?
  pure parsed.toFloat

def floatJson (x : Float) : Json :=
  match JsonNumber.fromFloat? x with
  | .inr value => Json.num value
  | .inl _ => Json.null

def readConstants (object : Json) : Except String Constants := do
  pure { alpha := ← number object "alpha", electronMass := ← number object "m_e",
         atomicMassUnit := ← number object "m_u", lightSpeed := ← number object "c",
         planck := ← number object "h", charge := ← number object "e" }

/-- The outputs for one question, or the reason for abstaining. -/
def answer (k : Constants) (request : Json) : Except String Json := do
  let observable ← request.getObjValAs? String "observable"
  let inputs ← request.getObjVal? "inputs"
  let z ← number inputs "nuclear_charge"
  let mass ← number inputs "nuclear_mass_u"
  let n ← number inputs "n"
  if observable == "atom.level_energy" then
    let reference ← number inputs "ref_n"
    let joule := bindingJoule k z mass reference - bindingJoule k z mass n
    pure (Json.mkObj [("energy_cm1", floatJson (joule / (k.planck * k.lightSpeed) / 100))])
  else if observable == "atom.ionization_energy" then
    let electrons ← number inputs "electrons"
    if electrons.round == 1 then
      pure (Json.mkObj [("ionization_energy_ev", floatJson (bindingJoule k z mass n / k.charge))])
    else if electrons.round == 2 && n.round == 1 then
      let joule := rydbergJoule k mass * (2 * (z - 1 / 4) * (z - 1 / 4) - z * z)
      pure (Json.mkObj [("ionization_energy_ev", floatJson (joule / k.charge))])
    else
      throw "the 1913 model has no excited two-electron levels and no atoms beyond the ring models"
  else
    throw "observable not implemented"

partial def serve (constants : Option Constants) : IO Unit := do
  let stdin ← IO.getStdin
  let stdout ← IO.getStdout
  let line ← stdin.getLine
  if line.isEmpty then return
  match Json.parse line with
  | .error _ => serve constants
  | .ok request =>
    let kind := (request.getObjValAs? String "type").toOption.getD ""
    if kind == "hello" then
      let given := (request.getObjVal? "constants").toOption.getD Json.null
      stdout.putStrLn (Json.mkObj [("type", "ready")]).compress
      stdout.flush
      serve (readConstants given).toOption
    else if kind == "predict" then
      let id := (request.getObjVal? "id").toOption.getD Json.null
      let reply := match constants with
        | none => Json.mkObj [("id", id), ("error", "constants were not supplied")]
        | some k => match answer k request with
          | .ok outputs => Json.mkObj [("id", id), ("outputs", outputs)]
          | .error reason => Json.mkObj [("id", id), ("abstain", reason)]
      stdout.putStrLn reply.compress
      stdout.flush
      serve constants
    else return

def main : IO Unit := serve none
