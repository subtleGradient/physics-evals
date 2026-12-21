/-
C1–C2: a multilinear coupling of transverse phasors. Each clamp contracts one leg.
C4: integrate the sign over a Lambert half. K: every order must give the same table,
and the prefix law is blind to later settings. The resulting conditional odds have
a two-axis realization on the *remaining* coupling. See README for the assumptions.
-/
namespace Aylott

def pi : Float := Float.acos (-1)
def halfPi : Float := pi / 2

/-- A result read at one end. -/
inductive Sign where
  | plus
  | minus
  deriving DecidableEq, Repr, Inhabited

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

/-- The velocity of a transported clamp: +1 for the turn, -1 for the mirror. -/
def StringKind.slope : StringKind → Float
  | .psiMinus => 1
  | .psiPlus => -1

/-- A correlation and its derivatives in the two ports' phase-circle angles. -/
structure Graded where
  e : Float
  dA : Float
  dB : Float

/-- A maximal string has a fair first sign (opposite anchors). Flipping both signs
preserves the product, so either first sign gives its mean. Differentiate the
one moving arc, transporting the first clamp by the turn or the mirror. -/
def stringCircle (kind : StringKind) (psiA psiB : Float) : Graded :=
  let anchor := kind.transport psiA
  let slope := 2 * lambertMassDPort anchor psiB .plus
  ⟨2 * lambertMass anchor psiB .plus - 1, -kind.slope * slope, slope⟩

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
def norm2 (a : Complex) := a.re * a.re + a.im * a.im
end Complex

/-- A displacement of one end: components along H and V. -/
structure Phasor where
  h : Complex
  v : Complex
  deriving Inhabited

namespace Phasor
/-- <e | x>: the clamp at port e contracts a pattern's leg x. -/
def inner (e x : Phasor) : Complex := e.h.conj * x.h + e.v.conj * x.v
def horizontal : Phasor := ⟨Complex.real 1, Complex.real 0⟩
def vertical : Phasor := ⟨Complex.real 0, Complex.real 1⟩
/-- A real director at angle theta from H. -/
def director (theta : Float) : Phasor := ⟨Complex.real (Float.cos theta), Complex.real (Float.sin theta)⟩

end Phasor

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

/-- Sum the coupling in a fixed H/V basis before applying the first port.
Arrange the free legs in traversal order, first leg in the low bit. -/
def prepare (pats : Array Pattern) (order : List Nat) : Array Complex :=
  pats.foldl (fun t p =>
    let term := order.foldr (fun k xs =>
      xs.flatMap fun w => #[w * p.legs[k]!.h, w * p.legs[k]!.v]) #[p.weight]
    t.zipWith (· + ·) term) (Array.replicate (2 ^ order.length) (Complex.real 0))

/-- Group by the remaining H/V indices. Each column is a coherent force. -/
def columns (t : Array Complex) : Array Phasor :=
  (Array.range (t.size / 2)).map fun i => ⟨t[2*i]!, t[2*i+1]!⟩

/-- Form the principal frame *before* choosing a port. In Bloch coordinates
the trace-normalized axis (2 Re c, 2 Im c, z) has length equal to the relative eigenvalue gap.
A repeated eigenvalue permits any axis. The last site has a single column.
The zero tensor has no conditional law. -/
def splitMass (xs : Array Phasor) (e : Phasor) : Float :=
  let h := xs.foldl (fun s x => s + x.h.norm2) 0
  let v := xs.foldl (fun s x => s + x.v.norm2) 0
  let t := h + v
  if t == 0 then 0 / 0 else
  let cross := xs.foldl (fun s x => s + x.h.conj * x.v) (Complex.real 0)
  let c : Complex := ⟨cross.re / t, cross.im / t⟩
  let z := (h - v) / t
  let gap := Float.sqrt (z*z + 4*c.norm2)
  let w := (1 + min 1 gap) / 2
  let dot := z * (e.h.norm2 - e.v.norm2) + 4 * (c * e.h * e.v.conj).re
  let d := if gap == 0 then 0 else Float.acos (max (-1) (min 1 (dot / (gap * (e.h.norm2 + e.v.norm2)))))
  w * lambertMass 0 d .plus + (1 - w) * lambertMass pi d .plus

/-- A joint law indexed by the bits of the minus ports. -/
abbrev Joint := Array Float

def chainOrder (ports : Array Ports) (order : List Nat) (pats : Array Pattern) :=
  visit order (prepare pats order)
where
  visit (ks : List Nat) (t : Array Complex) (prob : Float) (index : Nat) (out : Joint) : Joint :=
    -- An exactly dark child has no outcome, even if an arc rounded a unit
    -- probability down by one ulp. Never ask that child to normalize zero.
    if prob == 0 || (prob < 1 && t.all fun x => x.re == 0 && x.im == 0) then out else
    match ks with
    | [] => out.set! index (out[index]! + prob)
    | k :: rest =>
      let xs := columns t
      let e := ports[k]!
      let p := splitMass xs e.along
      let out := visit rest (xs.map e.along.inner) (prob * p) index out
      visit rest (xs.map e.across.inner) (prob * (1 - p)) (index + 2 ^ k) out

/-- Order agreement makes one traversal sufficient. -/
def chain (pats : Array Pattern) (ports : Array Ports) : Joint :=
  chainOrder ports (List.range ports.size) pats 1 0 (Array.replicate (2 ^ ports.size) 0)

/-- A1: independent ends with their unclamped marginal laws. -/
def endsAlone (pats : Array Pattern) (ports : Array Ports) : Joint :=
  let sites := List.range ports.size
  let ps := ports.mapIdx fun k e =>
    let t := prepare pats (k :: sites.erase k)
    splitMass (columns t) e.along
  (Array.range (2 ^ ports.size)).map fun i =>
    sites.foldl (fun acc k => acc * (if (i / 2 ^ k) % 2 == 0 then ps[k]! else 1 - ps[k]!)) 1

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
