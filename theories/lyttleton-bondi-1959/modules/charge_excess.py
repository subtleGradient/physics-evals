"""Lyttleton and Bondi (1959): the universe expands because matter carries a slight excess of charge.

The proposal (Proc. R. Soc. A 252, 313 (1959); not on this machine, recalled from memory; cited as ref. [9]
of Bressi et al., arXiv:1102.2766, who write that 'a small deviation from the neutrality of matter could
explain the expansion of the universe', p.1):

  L1  The proton's charge exceeds the electron's in magnitude by a fraction y: a hydrogen atom has charge y e.
  L2  Smoothed-out matter then repels itself electrically.  Two hydrogen atoms repel more strongly than
      they attract by gravity when

          (y e)^2 / (4 pi epsilon_0)  >  G m_H^2 ,     i.e.   y > y_c = m_H sqrt(4 pi epsilon_0 G) / e ,

      and the authors took y = 2e-18, about twice the threshold, to obtain the observed expansion
      (value from memory).  derivations/threshold.py computes y_c = 0.90e-18 from the constants.
  L3  Charge is conserved when a neutron decays into a proton, an electron and a neutral antineutrino, so
      the neutron carries the same excess y e.  (Our reading; it is the assumption under which the
      experiments of the time were compared with the proposal, arXiv:1102.2766 p.2.)

So a body of Z protons, Z_e electrons and N neutrons has charge  [Z - Z_e + y (Z + N)] e.
"""
from pe_theory import observable

ZEPTO = 1e-21


@observable("matter.net_charge")
def net_charge(inputs, ctx):
    y = ctx.parameters["charge_excess_per_nucleon"]
    total = inputs["protons"] - inputs["electrons"] + y * (inputs["protons"] + inputs["neutrons"])
    return {"net_charge_zepto_e": total / ZEPTO}
