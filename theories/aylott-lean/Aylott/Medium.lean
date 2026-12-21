/-
The medium, C4 as run (theories/aylott/derivations/C4_DESIGN.md, sections 1-2).

C1  A prepared group is one continuous medium with n ends.  Each end has a transverse displacement, a phasor
    (h, v).  An analyser clamps its end with two perpendicular ports, along (+) and across (-).
C2  The preparation leaves a coupling linear in each end's displacement, stored as product patterns
    U = sum_r w_r prod_k <u_k | x_rk>.  It is used only to transport a clamp: the anchor of the last end is the
    direction of dU/du at the clamps.  Nothing squares it.
C4  Each end reports the sign of cos(phi - port) for its hidden phase phi.  The phase is spread by projected
    displacement (Lambert) about an anchor.  An end clamped while another is free is anchored on a principal
    axis (C5); the last end on the force.  The clamping order is averaged uniformly.
C5  An end alone lies on a principal axis, with the odds that make both clamping orders one law: the share of
    the coupling's energy on that axis.

Every probability is an exact integral of the Lambert density over the arc where a sign takes a value: the
density is +-cos between breakpoints, so the integral is a difference of sines at the breakpoints.
-/
namespace Aylott

def pi : Float := Float.acos (-1)
def halfPi : Float := pi / 2

/-- A result read at one end. -/
inductive Sign where
  | plus
  | minus
  deriving DecidableEq, Repr, Inhabited

def Sign.value : Sign → Float
  | .plus => 1
  | .minus => -1

def Sign.flip : Sign → Sign
  | .plus => .minus
  | .minus => .plus

def Sign.both : List Sign := [.plus, .minus]

/-- Angle to [-pi, pi). -/
def wrap (x : Float) : Float := x - 2 * pi * Float.floor ((x + pi) / (2 * pi))

/-- The overlap of a Lambert half [-q, q] (about its anchor) with the arc [d - q, d + q] on which a sign
read-out is positive, d the read-out's port relative to the anchor.  Generic, so that the laws in
Aylott/Laws.lean are proved about this very definition. -/
def overlap {α : Type} [Max α] [Min α] [Add α] [Sub α] [Neg α] (q d : α) : α × α :=
  (max (-q) (d - q), min q (d + q))

/-- The mass of an arc for an antiderivative F of the density: F hi - F lo, nothing on an empty arc. -/
def mass {α : Type} [LT α] [DecidableRel (α := α) (· < ·)] [Sub α] [OfNat α 0] (F : α → α) (arc : α × α) : α :=
  if arc.1 < arc.2 then F arc.2 - F arc.1 else 0

/-- The read-out's port relative to the anchor; the minus read-out is the plus read-out of the port turned
half a turn. -/
def offsetWith {α : Type} [Add α] [Sub α] [OfNat α 0] (wrapF : α → α) (half : α) (anchor port : α) :
    Sign → α
  | .plus => wrapF (port - anchor + 0)
  | .minus => wrapF (port - anchor + half)

def offset (anchor port : Float) (s : Sign) : Float := offsetWith wrap pi anchor port s

/-- LM: the mass of the Lambert half about `anchor` (density cos(phi - anchor)/2) where s * cos(phi - port) > 0. -/
def lambertMass (anchor port : Float) (s : Sign) : Float :=
  mass Float.sin (overlap halfPi (offset anchor port s)) / 2

/-- dLM/dport: the density at the breakpoint that moves with the port (Leibniz rule). -/
def lambertMassDPort (anchor port : Float) (s : Sign) : Float :=
  let d := offset anchor port s
  if d >= 0 then -Float.cos (d - halfPi) / 2 else Float.cos (d + halfPi) / 2

/-! ## The circle form of a maximally coupled string (Psi-, Psi+), with both derivatives -/

/-- Psi-: a quarter turn of the director, mu -> mu + pi on the phase circle.  Psi+: a mirror, mu -> pi - mu. -/
inductive StringKind where
  | psiMinus
  | psiPlus
  deriving DecidableEq, Repr

def StringKind.transport : StringKind → Float → Float
  | .psiMinus, m => m + pi
  | .psiPlus, m => pi - m

def StringKind.back : StringKind → Float → Float
  | .psiMinus, m => m - pi
  | .psiPlus, m => pi - m

/-- The velocity of a transported clamp: +1 for the turn, -1 for the mirror. -/
def StringKind.slope : StringKind → Float
  | .psiMinus => 1
  | .psiPlus => -1

/-- A correlation and its derivatives in the two ports' phase-circle angles. -/
structure Graded where
  e : Float
  dA : Float
  dB : Float

def portPoint (psi : Float) : Sign → Float
  | .plus => psi
  | .minus => psi + pi

/-- E = <A B> for a string, by the chain over both clamping orders.  The end clamped first is alone: its two
principal axes (any two antipodal points of the circle for a maximal string) at even shares.  The other end is
driven about the transported clamp. -/
def stringCircle (kind : StringKind) (psiA psiB : Float) : Graded := Id.run do
  let mut g : Graded := ⟨0, 0, 0⟩
  for s in Sign.both do
    let pa := (lambertMass 0 psiA s + lambertMass pi psiA s) / 2
    let dpa := (lambertMassDPort 0 psiA s + lambertMassDPort pi psiA s) / 2
    for t in Sign.both do
      let pb := (lambertMass 0 psiB t + lambertMass pi psiB t) / 2
      let dpb := (lambertMassDPort 0 psiB t + lambertMassDPort pi psiB t) / 2
      let anchorB := kind.transport (portPoint psiA s)
      let anchorA := kind.back (portPoint psiB t)
      let l1 := lambertMass anchorB psiB t
      let dl1 := lambertMassDPort anchorB psiB t
      let l2 := lambertMass anchorA psiA s
      let dl2 := lambertMassDPort anchorA psiA s
      let st := s.value * t.value / 2
      g := { e := g.e + st * (pa * l1 + pb * l2)
             dA := g.dA + st * (dpa * l1 - pa * dl1 * kind.slope + pb * dl2)
             dB := g.dB + st * (pa * dl1 + dpb * l2 - pb * dl2 * kind.slope) }
  return g

/-! ## The generic chain: phasors, patterns, clamps -/

structure Complex where
  re : Float
  im : Float
  deriving Inhabited

namespace Complex
def real (x : Float) : Complex := ⟨x, 0⟩
instance : Add Complex := ⟨fun a b => ⟨a.re + b.re, a.im + b.im⟩⟩
instance : Mul Complex := ⟨fun a b => ⟨a.re * b.re - a.im * b.im, a.re * b.im + a.im * b.re⟩⟩
def conj (a : Complex) : Complex := ⟨a.re, -a.im⟩
def norm2 (a : Complex) : Float := a.re * a.re + a.im * a.im
end Complex

/-- A displacement of one end: components along H and V. -/
structure Phasor where
  h : Complex
  v : Complex
  deriving Inhabited

namespace Phasor
def scale (w : Complex) (x : Phasor) : Phasor := ⟨w * x.h, w * x.v⟩
instance : Add Phasor := ⟨fun a b => ⟨a.h + b.h, a.v + b.v⟩⟩
def zero : Phasor := ⟨Complex.real 0, Complex.real 0⟩
def norm2 (x : Phasor) : Float := x.h.norm2 + x.v.norm2
/-- <e | x>: the clamp at port e contracts a pattern's leg x. -/
def inner (e x : Phasor) : Complex := e.h.conj * x.h + e.v.conj * x.v
def horizontal : Phasor := ⟨Complex.real 1, Complex.real 0⟩
def vertical : Phasor := ⟨Complex.real 0, Complex.real 1⟩
/-- A real director at angle theta from H. -/
def director (theta : Float) : Phasor := ⟨Complex.real (Float.cos theta), Complex.real (Float.sin theta)⟩

/-- The phasor's point on the phase sphere (its Bloch vector). -/
def bloch (u : Phasor) : Float × Float × Float :=
  let c := u.h.conj * u.v
  let n := u.norm2
  (2 * c.re / n, 2 * c.im / n, (u.h.norm2 - u.v.norm2) / n)
end Phasor

/-- The great-circle angle between two phasors' points on the phase sphere. -/
def sphereAngle (u e : Phasor) : Float :=
  let (a1, a2, a3) := u.bloch
  let (b1, b2, b3) := e.bloch
  let c1 := a2 * b3 - a3 * b2
  let c2 := a3 * b1 - a1 * b3
  let c3 := a1 * b2 - a2 * b1
  Float.atan2 (Float.sqrt (c1 * c1 + c2 * c2 + c3 * c3)) (a1 * b1 + a2 * b2 + a3 * b3)

/-- An end Lambert-spread about `anchor` reads + on port e.  A Lambert half read by a sign depends only on the
great-circle angle between anchor and port, so one circle integral serves the sphere. -/
def lambertRead (anchor e : Phasor) : Float := lambertMass 0 (sphereAngle anchor e) .plus

/-- One product pattern of the coupling: a weight and one leg per end. -/
structure Pattern where
  weight : Complex
  legs : Array Phasor
  deriving Inhabited

/-- An analyser's two ports. -/
structure Ports where
  along : Phasor
  across : Phasor
  deriving Inhabited

def Ports.port (p : Ports) : Sign → Phasor
  | .plus => p.along
  | .minus => p.across

/-- C5: the share of the coupling's energy carried by each pattern. -/
def shares (pats : Array Pattern) : Array Float :=
  let raw := pats.map fun p => p.weight.norm2 * p.legs.foldl (fun acc x => acc * x.norm2) 1
  let total := raw.foldl (· + ·) 0
  raw.map (· / total)

/-- C5: an end alone, on its principal axes with their shares, read on port e. -/
def endAlone (pats : Array Pattern) (k : Nat) (e : Phasor) : Float :=
  let sh := shares pats
  (List.range pats.size).foldl (fun acc r => acc + sh[r]! * lambertRead (pats[r]!.legs[k]!) e) 0

/-- Every order of clamping n ends. -/
def orders : List Nat → List (List Nat)
  | [] => [[]]
  | x :: rest => (orders rest).flatMap (insertEverywhere x)
where
  insertEverywhere (x : Nat) : List Nat → List (List Nat)
    | [] => [[x]]
    | y :: ys => (x :: y :: ys) :: (insertEverywhere x ys).map (y :: ·)

/-- A joint law over the 2^n sign tuples; index bit k set means end k read minus. -/
abbrev Joint := Array Float

def signBit : Sign → Nat
  | .plus => 0
  | .minus => 1

/-- The chain for one clamping order: each end but the last alone (C5), its clamp contracting the coupling;
the last end driven about dU/du at the clamps. -/
partial def chainOrder (ports : Array Ports) (order : List Nat) (pats : Array Pattern) (prob : Float)
    (index : Nat) (out : Joint) : Joint :=
  if prob == 0 then out else
  match order with
  | [] => out
  | [k] =>
    let anchor := pats.foldl (fun acc p => acc + Phasor.scale p.weight (p.legs[k]!)) Phasor.zero
    Sign.both.foldl (fun out s =>
      let i := index + signBit s * 2 ^ k
      out.set! i (out[i]! + prob * lambertRead anchor ((ports[k]!).port s))) out
  | k :: rest =>
    Sign.both.foldl (fun out s =>
      let e := (ports[k]!).port s
      let p := endAlone pats k e
      let clamped := pats.map fun pat => { pat with weight := pat.weight * Phasor.inner e (pat.legs[k]!) }
      chainOrder ports rest clamped (prob * p) (index + signBit s * 2 ^ k) out) out

/-- C4: the chain averaged uniformly over every clamping order. -/
def chain (pats : Array Pattern) (ports : Array Ports) : Joint :=
  let all := orders (List.range ports.size)
  let sum := all.foldl (fun out o => chainOrder ports o pats 1 0 out) (Array.replicate (2 ^ ports.size) 0)
  sum.map (· / all.length.toFloat)

/-- A1, a broken medium: its ends alone, each on its own C5 law, independently. -/
def endsAlone (pats : Array Pattern) (ports : Array Ports) : Joint :=
  (List.range (2 ^ ports.size)).toArray.map fun i =>
    (List.range ports.size).foldl (fun acc k =>
      acc * endAlone pats k ((ports[k]!).port (if (i / 2 ^ k) % 2 == 0 then .plus else .minus))) 1

/-- <product of the n results> under a joint law. -/
def productMean (j : Joint) (n : Nat) : Float :=
  (List.range (2 ^ n)).foldl (fun acc i =>
    let sign := (List.range n).foldl (fun s k => if (i / 2 ^ k) % 2 == 0 then s else -s) (1 : Float)
    acc + sign * j[i]!) 0

/-! ## Media the evals name (C2) -/

def invSqrt2 : Float := Float.sqrt 0.5

/-- a|HH> + b|VV>: a string stretched along H by a and along V by b. -/
def stretched (a b : Float) : Array Pattern :=
  let n := Float.sqrt (a * a + b * b)
  #[⟨Complex.real (a / n), #[Phasor.horizontal, Phasor.horizontal]⟩,
    ⟨Complex.real (b / n), #[Phasor.vertical, Phasor.vertical]⟩]

/-- A junction whose legs move together on one pattern of H and V or on its complement, in phase. -/
def junction (first : Array Bool) : Array Pattern :=
  let leg (isH : Bool) := if isH then Phasor.horizontal else Phasor.vertical
  #[⟨Complex.real invSqrt2, first.map leg⟩, ⟨Complex.real invSqrt2, first.map (fun b => leg !b)⟩]

end Aylott
