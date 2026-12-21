# par: fork-join over lists (Bend's parallel let).  Plumbing, no physics.
#
#   sum(~f, depth, xs, x)   the sum of f(x, a) over a in xs, in 2^(depth+1) parallel lanes
#   map(~f, depth, xs, x)   [f(x, a) for a in xs], order kept, in 2^(depth+1) parallel lanes
#
# A list is dealt into its even and odd places at each level (structural recursion, so every def terminates and
# PROOF.bend checks them), and map weaves the two halves back so the order is kept (LAWS.bend: weave undoes deal).
import Base

type Two<-A: Data> is Data:
  Two{l: List<&2, A>, r: List<&2, A>}

def deal.put(-A: Data, h: A, two: Two<A>) -> Two<A>:
  Two{l, r} = two
  Two{h <> r, l}

# Places 0, 2, 4, ... to the left; 1, 3, 5, ... to the right.
def deal(-A: Data, xs: List<&2, A>) -> Two<A>:
  match xs:
    case Nil{}:
      Two{[], []}
    case Con{h, t}:
      deal.put(A, h, deal(A, t))

# The inverse of deal: left and right taken in turn.
def weave(-A: Data, l: List<&2, A>, r: List<&2, A>) -> List<&2, A>:
  match l r:
    case Nil{} _:
      r
    case Con{a, ta} Nil{}:
      a <> ta
    case Con{a, ta} Con{b, tb}:
      a <> b <> weave(A, ta, tb)

def sum.seq(~A: Data, ~X: Data, ~f: @+x:X -> @+a:A -> F32, xs: List<&2, A>, +x: X) -> F32:
  match xs:
    case Nil{}:
      0.0
    case Con{h, t}:
      (f(x, h) + sum.seq(~A, ~X, ~f, t, x) : F32)

def sum.go(~A: Data, ~X: Data, ~f: @+x:X -> @+a:A -> F32, +depth: Nat, two: Two<A>, +x: X) -> F32:
  match depth:
    case 0n:
      Two{l, r} = two
      a b = sum.seq(~A, ~X, ~f, l, x) sum.seq(~A, ~X, ~f, r, x)
      (a + b : F32)
    case 1n+d:
      Two{l, r} = two
      a b = sum.go(~A, ~X, ~f, d, deal(A, l), x) sum.go(~A, ~X, ~f, d, deal(A, r), x)
      (a + b : F32)

def sum(~A: Data, ~X: Data, ~f: @+x:X -> @+a:A -> F32, depth: Nat, xs: List<&2, A>, +x: X) -> F32:
  sum.go(~A, ~X, ~f, depth, deal(A, xs), x)

def map.seq(~A: Data, ~B: Data, ~X: Data, ~f: @+x:X -> @+a:A -> B, xs: List<&2, A>, +x: X) -> List<&2, B>:
  match xs:
    case Nil{}:
      []
    case Con{h, t}:
      f(x, h) <> map.seq(~A, ~B, ~X, ~f, t, x)

def map.go(~A: Data, ~B: Data, ~X: Data, ~f: @+x:X -> @+a:A -> B, +depth: Nat, two: Two<A>, +x: X) -> List<&2, B>:
  match depth:
    case 0n:
      Two{l, r} = two
      a b = map.seq(~A, ~B, ~X, ~f, l, x) map.seq(~A, ~B, ~X, ~f, r, x)
      weave(B, a, b)
    case 1n+d:
      Two{l, r} = two
      a b = map.go(~A, ~B, ~X, ~f, d, deal(A, l), x) map.go(~A, ~B, ~X, ~f, d, deal(A, r), x)
      weave(B, a, b)

def map(~A: Data, ~B: Data, ~X: Data, ~f: @+x:X -> @+a:A -> B, depth: Nat, xs: List<&2, A>, +x: X) -> List<&2, B>:
  map.go(~A, ~B, ~X, ~f, depth, deal(A, xs), x)

# The two halves woven back (LAWS.bend: weave_undoes_deal).
def undeal(-A: Data, two: Two<A>) -> List<&2, A>:
  match two:
    case Two{l, r}:
      weave(A, l, r)
