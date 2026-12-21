/-
The apparatus (A1): the few numbers a calibration sample offers, fitted by Levenberg-Marquardt with the
analytic Jacobian (the moving-breakpoint rule of Aylott/Medium.lean), and the covariance that gives sigma.
-/
import Aylott.Medium

namespace Aylott

/-- Solve A x = b by Gaussian elimination with partial pivoting (A is k x k, row-major). -/
def solve (a : Array (Array Float)) (b : Array Float) : Array Float := Id.run do
  let n := b.size
  let mut m := (List.range n).toArray.map fun i => (a[i]!).push b[i]!
  for c in [0:n] do
    let mut p := c
    for r in [c+1:n] do
      if Float.abs (m[r]!)[c]! > Float.abs (m[p]!)[c]! then p := r
    let rowP := m[p]!
    m := (m.set! p m[c]!).set! c rowP
    for r in [c+1:n] do
      let f := (m[r]!)[c]! / (m[c]!)[c]!
      m := m.set! r ((List.range (n + 1)).toArray.map fun j => (m[r]!)[j]! - f * (m[c]!)[j]!)
  let mut x := Array.replicate n (0 : Float)
  for i' in [0:n] do
    let i := n - 1 - i'
    let mut s := (m[i]!)[n]!
    for j in [i+1:n] do
      s := s - (m[i]!)[j]! * x[j]!
    x := x.set! i (s / (m[i]!)[i]!)
  return x

def inverse (a : Array (Array Float)) : Array (Array Float) :=
  let n := a.size
  let cols := (List.range n).toArray.map fun j => solve a ((List.range n).toArray.map fun i => if i == j then 1 else 0)
  (List.range n).toArray.map fun i => cols.map (·[i]!)

def clamp (lo hi x : Float) : Float := if x < lo then lo else if x > hi then hi else x

/-- A model's values and Jacobian (one row per point) at given numbers. -/
abbrev Model := Array Float → Array Float × Array (Array Float)

def weightedCost (w y f : Array Float) : Float :=
  (List.range y.size).foldl (fun acc i => acc + w[i]! * (f[i]! - y[i]!) * (f[i]! - y[i]!)) 0

/-- J^T W J. -/
def normal (w : Array Float) (jac : Array (Array Float)) (k : Nat) : Array (Array Float) :=
  (List.range k).toArray.map fun a => (List.range k).toArray.map fun b =>
    (List.range w.size).foldl (fun acc i => acc + w[i]! * (jac[i]!)[a]! * (jac[i]!)[b]!) 0

/-- Levenberg-Marquardt: damping lambda0 = 1e-3, divided by 3 on success (with a floor, if given) and
multiplied by 5 on failure; the step is clipped to the bounds; stop early when a step is below `tolerance`. -/
def levenbergMarquardt (model : Model) (w y : Array Float) (start lo hi : Array Float) (iterations : Nat)
    (floor tolerance : Float) : Array Float := Id.run do
  let k := start.size
  let mut x := start
  let mut lam : Float := 1e-3
  for _ in [0:iterations] do
    let (f, jac) := model x
    let a := normal w jac k
    let g := (List.range k).toArray.map fun c =>
      (List.range y.size).foldl (fun acc i => acc + w[i]! * (jac[i]!)[c]! * (f[i]! - y[i]!)) 0
    let damped := (List.range k).toArray.map fun i =>
      (a[i]!).set! i ((a[i]!)[i]! + lam * (a[i]!)[i]!)
    let step := solve damped (g.map (- ·))
    let nx := (List.range k).toArray.map fun i => clamp lo[i]! hi[i]! (x[i]! + step[i]!)
    if weightedCost w y (model nx).1 <= weightedCost w y f then
      x := nx
      lam := max (lam / 3) floor
      if tolerance > 0 && step.foldl (fun m s => max m (Float.abs s)) 0 < tolerance then break
    else
      lam := lam * 5
  return x

/-- sigma of each prediction: sqrt(g C g^T), g the prediction's gradient in the fitted numbers, C their
covariance (J^T W J)^-1 on the calibration. -/
def predictionSigma (cov : Array (Array Float)) (grad : Array (Array Float)) : Array Float :=
  grad.map fun g =>
    let k := g.size
    Float.sqrt ((List.range k).foldl (fun acc a =>
      (List.range k).foldl (fun acc b => acc + g[a]! * (cov[a]!)[b]! * g[b]!) acc) 0)

end Aylott
