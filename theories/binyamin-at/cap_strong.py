"""Asymmetric Metric-Tensor (Binyamin): gravitational radiation, as the sources state it.

Only two statements in the sources bear on this domain, and both are explicit:

1. Gravity and light propagate at the same speed.
   Preprint Sec. 6.5 item 3, source-free limit "box U_mu_nu = 0": "longitudinal volumetric strain
   (gravity) and transverse rotational strain (electromagnetism) are forced to propagate at the
   identical acoustic phase limit of the continuum (c)".
   https://github.com/lilalittle/asymmetric-tensor/blob/1e07bee2e765b237301ef8e69491dc4f3957f010/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L844
   (the wave operator itself: #L842; it has no dispersive term, so the lag is zero at every frequency)

2. Gravitational radiation is a longitudinal, compressive (volumetric) wave; the transverse waves of
   the continuum are electromagnetic radiation.
   Preprint Sec. 6.5 item 1, "The Symmetric Wave (Longitudinal Propagation) ... constructs the
   linearized gravitational wave equation ... This operator drives the longitudinal geometric
   strain (metric compression and expansion) through the continuum."
   https://github.com/lilalittle/asymmetric-tensor/blob/1e07bee2e765b237301ef8e69491dc4f3957f010/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L825-L830
   Cheat Sheet Sec. 31: "Longitudinal (v_parallel): Operates as propagating P-waves. ... Dynamic
   fluctuations in this compressive field propagate as Gravitational Radiation.  Transverse
   (v_perp): Operates as volume-preserving S-waves (Electromagnetic Radiation)."
   https://github.com/lilalittle/asymmetric-tensor/blob/1e07bee2e765b237301ef8e69491dc4f3957f010/Continuum%20Mechanics/Cheat%20Sheet%20-%20Condensed.tex#L3444-L3449
   A longitudinal compression wave is unchanged by a rotation about its direction of travel:
   helicity 0.  The sources assign no helicity +-1 or +-2 part to gravitational radiation, so the
   whole strain power is returned as scalar.  No amplitude formula is given; only the mode content
   is stated, which is all the capability asks.

Not implemented because the sources state nothing usable:
  binary.post_keplerian   no two-body equations of motion, no radiation-reaction or energy-loss
                          formula, no treatment of pulsar timing.
  gravity.shadow.diameter not stated directly; the harness derives it from gravity.static_metric
                          (cap_solar.py) through pe/adapters/strong.py, for each variant.
"""
import numpy as np


def register(T):

    @T.capability("gw.propagation.lag")
    def gw_lag(ctx, f):
        return {"lag": np.zeros_like(np.asarray(f, dtype=float))}

    @T.capability("gw.polarizations")
    def gw_polarizations(ctx):
        return {"tensor": 0.0, "vector": 0.0, "scalar": 1.0}
