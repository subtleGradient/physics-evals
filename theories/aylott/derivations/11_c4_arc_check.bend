# 11. The arc primitive and the two-order chain for Psi- in Bend 2, F32 (native F32.sin).
# Run: bend derivations/11_c4_arc_check.bend   (prints E at Munich (0,-45), (90,-45), Delft (0,-139.68), and (12.3, 77.7);
# float64 values: -0.7071067812, +0.7071067812, +0.7624425110, -0.4162807923; see 11_output.txt)
import Base

# mass of the Lambert half about `anchor` where sgn cos(phi - port) = sign (flip = 0 for +, pi for -)
def lm(+anchor: F32, +port: F32, +flip: F32) -> F32:
  +pi = F32.pi()
  +h = F32.div(pi, 2.0)
  +t = F32.add(F32.add(F32.sub(port, anchor), flip), pi)
  +w = F32.sub(F32.mod(F32.add(F32.mod(t, F32.mul(2.0, pi)), F32.mul(2.0, pi)), F32.mul(2.0, pi)), pi)
  +lo = F32.max(F32.neg(h), F32.sub(w, h))
  +hi = F32.min(h, F32.add(w, h))
  Bool.pick(F32, F32.is_gt(hi, lo), F32.mul(0.5, F32.sub(F32.sin(hi), F32.sin(lo))), 0.0)

# <A B> for Psi- by the chain over both clamping orders (phase-circle angles)
def term(+a: F32, +b: F32, +fa: F32, +fb: F32, +st: F32) -> F32:
  +pi = F32.pi()
  +pa = F32.mul(0.5, F32.add(lm(0.0, a, fa), lm(pi, a, fa)))
  +pb = F32.mul(0.5, F32.add(lm(0.0, b, fb), lm(pi, b, fb)))
  +l1 = lm(F32.add(F32.add(a, fa), pi), b, fb)
  +l2 = lm(F32.sub(F32.add(b, fb), pi), a, fa)
  F32.mul(F32.mul(st, 0.5), F32.add(F32.mul(pa, l1), F32.mul(pb, l2)))

def E(+a: F32, +b: F32) -> F32:
  +pi = F32.pi()
  F32.add(F32.add(term(a, b, 0.0, 0.0, 1.0), term(a, b, 0.0, pi, F32.neg(1.0))),
          F32.add(term(a, b, pi, 0.0, F32.neg(1.0)), term(a, b, pi, pi, 1.0)))

def main() -> IO(Unit):
  +d = F32.div(F32.pi(), 180.0)
  do IO<Unit>:
    IO.print(F32.show(E(0.0, F32.mul(F32.neg(45.0), d))))
    IO.print(F32.show(E(F32.mul(90.0, d), F32.mul(F32.neg(45.0), d))))
    IO.print(F32.show(E(0.0, F32.mul(F32.neg(139.68), d))))
    IO.print(F32.show(E(F32.mul(12.3, d), F32.mul(77.7, d))))
