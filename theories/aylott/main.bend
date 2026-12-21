# aylott v0.2: entanglement as one continuous elastic medium, run by C4 alone (README.md).
#
#   medium.bend     C1 the medium, C2 its coupling patterns, C4 the clamp-and-transport chain, C5 the end alone
#   apparatus.bend  A1 fitted to a calibration (Levenberg-Marquardt, analytic Jacobian)
#   bell.bend       the Bell and GHZ observables
#   par.bend        fork-join over lists
#   LAWS.bend       the structural laws, proved in PROOF.bend (bend PROOF.bend)
import Base
import ./pe_sdk/pe.bend as PE
import ./bell.bend as B

# Observables of the quantum pack the medium claims (it says what a measurement is) and this row does not yet
# compute.  Each is an abstention; the reason says what would have to be written, from C1-C5.
def todo.why(a: Bool, b: Bool, c: Bool, d: Bool, e: Bool) -> String:
  match a b c d e:
    case True{} _ _ _ _:
      "a single emitter as a medium with one end split by a beam splitter into two legs; the timing of a second end is not written"
    case False{} True{} _ _ _:
      "one medium whose end is split and recombined (a two-path end of the chain); not written"
    case False{} False{} True{} _ _:
      "the chain reads each end once with a sign; a multi-path apparatus as one end with several ports is not written"
    case False{} False{} False{} True{} _:
      "matter-wave gratings as boundaries of the medium; not written"
    case False{} False{} False{} False{} True{}:
      "sequential measurements of one end (an end clamped twice); C4 does not yet say how a clamped end is released"
    case False{} False{} False{} False{} False{}:
      "the medium has no collapse; whether a string radiates while it is held is not written"

def todo(+o: String) -> String:
  "todo: " ++ o ++ ": " ++ todo.why(String.eq(o, "photon.pulsed_coincidence_ratio"),
    String.eq(o, "photon.delayed_choice_interferometer"), String.eq(o, "interference.higher_order_term"),
    String.eq(o, "interference.talbot_lau_relative_contrast"), String.eq(o, "contextuality.square_product"))

def route(+r: PE.Request, +o: String, bc: Bool, ch: Bool, sc: Bool, gz: Bool) -> PE.Reply:
  match bc ch sc gz:
    case True{} _ _ _:
      B.correlations(r)
    case False{} True{} _ _:
      B.ch_ratio(r)
    case False{} False{} True{} _:
      B.correlation_scan(r)
    case False{} False{} False{} True{}:
      B.fourth_correlation(r)
    case False{} False{} False{} False{}:
      PE.abstain(todo(o))

def answer(+hello: PE.Hello, +request: PE.Request) -> PE.Reply:
  +o = PE.observable(request)
  route(request, o, String.eq(o, "bell.correlations"), String.eq(o, "bell.ch_ratio"),
    String.eq(o, "bell.correlation_scan"), String.eq(o, "ghz.fourth_correlation"))

def main() -> IO(Unit):
  PE.serve(~answer)
