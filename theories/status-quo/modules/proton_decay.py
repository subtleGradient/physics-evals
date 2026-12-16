"""Proton decay in the Standard Model: none.  Owner: pk-limits (session 3).  Additive file.

The chain, from the Standard Model's postulates to the number zero:

  1. Fields.  Quarks are colour triplets; leptons and the Higgs doublet are colour singlets.
  2. Every term of a renormalizable Lagrangian has mass dimension four or less, so it holds at most two
     fermion fields (a fermion field has dimension 3/2).  A colour singlet made of quark fields alone
     needs a quark with an antiquark, or three quarks.  With two fermion fields only the first is
     possible.  So every renormalizable gauge-invariant term holds quarks in quark-antiquark pairs and
     is unchanged when all quark fields are multiplied by one common phase: baryon number is conserved
     at every order of perturbation theory.  It is an accidental symmetry: nobody postulated it.
  3. Beyond perturbation theory the weak interaction's anomaly changes baryon number only in steps of
     three, one unit per generation ('t Hooft 1976, from memory).  A proton has baryon number one and
     everything lighter has zero, so no such step lets one proton decay.

Hence the partial rate of p -> e+ pi0, of p -> mu+ pi0 and of every other decay of a single proton is
zero, and the expected number of signal events is zero in any exposure.

What this does not cover: terms of dimension six suppressed by a mass the Standard Model does not
contain (grand unification puts them in; see theories/su5-gut), and gravity (black holes, from which
the review hep-ph/0601023 quotes about 1e45 years).  The status quo on this board has neither.
"""
from pe_theory import observable


@observable("proton.decay_signal_events")
def signal_events(inputs, ctx):
    return {"signal_events": 0.0}
