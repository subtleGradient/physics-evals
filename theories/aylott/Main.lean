/-
The medium of theories/aylott (entanglement as one continuous elastic medium), implemented a second
time in Lean 4 so that the two implementations can be compared.  This file speaks the protocol
(docs/PROTOCOL.md): hello -> ready, predict -> reply, bye.
-/
import Lean.Data.Json
import Aylott.Bell
import Aylott.Laws
import Aylott.Balance
open Lean

def reply (id : Json) (request : Json) : Json :=
  let observable := (request.getObjValAs? String "observable").toOption.getD ""
  let inputs := (request.getObjVal? "inputs").toOption.getD Json.null
  match Aylott.Bell.answer observable inputs request with
  | .error reason => Json.mkObj [("id", id), ("abstain", reason)]
  | .ok r =>
    let base := [("id", id), ("outputs", r.outputs)]
    let withSigma := match r.sigma with
      | some s => base ++ [("sigma", s)]
      | none => base
    let fields := if r.fitted > 0 then withSigma ++ [("fitted", toJson r.fitted)] else withSigma
    Json.mkObj fields

partial def serve : IO Unit := do
  let stdin ← IO.getStdin
  let stdout ← IO.getStdout
  let line ← stdin.getLine
  if line.isEmpty then return
  match Json.parse line with
  | .error _ => serve
  | .ok request =>
    let kind := (request.getObjValAs? String "type").toOption.getD ""
    if kind == "hello" then
      stdout.putStrLn (Json.mkObj [("type", "ready")]).compress
      stdout.flush
      serve
    else if kind == "predict" then
      let id := (request.getObjVal? "id").toOption.getD Json.null
      stdout.putStrLn (reply id request).compress
      stdout.flush
      serve
    else return

def main : IO Unit := serve
