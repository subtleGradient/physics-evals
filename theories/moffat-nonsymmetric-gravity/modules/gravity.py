"""Moffat's massive nonsymmetric gravity outside one body, far from it: general relativity's tests, borrowed.

gr-qc/9411006, Sec. 5: in the short-range approximation (1/mu much larger than 2m) the static,
spherically symmetric solution is Wyman's, and "for 2m/r < 1 and 0 < s m^2/r^2 < 1 ... alpha and
gamma take the Schwarzschild form: gamma = 1/alpha = 1 - 2m/r" (Eq. 5.10), with the line element
ds^2 = gamma dt^2 - alpha dr^2 - r^2 dOmega^2 (Eq. 5.2).  The paper's own words are that the theory
"satisfies the standard gravitational experimental tests" (Sec. 6).  So the weak-field tests are
general relativity's calculations with the Schwarzschild metric, borrowed from theories/status-quo
(as theories/general-relativity borrows them), not retyped.

Assumed here and not printed in the paper: test bodies, light, clocks and gyroscopes follow the
symmetric part of the metric.

Not borrowed, because the paper's theory differs from general relativity there or is silent:
  the shadow of a compact object: the paper's object has no horizon; its field near r = 2m is the full
      Wyman solution (Eqs. 5.6-5.9) with the free constant s, and the paths of light there are not given;
  frame dragging: the paper has the static field only.
"""
import pe_gravity
from pe_geodesics import GeodesicError
from pe_theory import Abstain, borrow, observable

relativity = borrow("status-quo", "modules/gravity.py",
                    only=["orbit.perihelion_advance", "light.deflection", "light.shapiro_delay", "clock.gravitational_redshift"])


@observable("gyro.precession")
def gyroscope(inputs, ctx):
    if "frame_dragging_mas_per_yr" in ctx.outputs:
        raise Abstain("gr-qc/9411006 gives the static field only; the field of a rotating body is not in the paper")
    try:
        return {"geodetic_mas_per_yr": pe_gravity.geodetic_mas_per_yr(relativity.schwarzschild, inputs, ctx.constants["c"])}
    except GeodesicError as reason:
        raise Abstain(f"the far-field metric has no such orbit: {reason}") from None


@observable("bh.shadow_diameter")
def shadow(inputs, ctx):
    raise Abstain("no horizon in this theory; the field near r = 2m depends on the free constant s of the Wyman "
                  "solution (gr-qc/9411006 Eqs. 5.6-5.9) and the paper does not give the paths of light there")
