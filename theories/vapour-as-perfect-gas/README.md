# vapour-as-perfect-gas

Thermodynamics of boiling with one shortcut: the saturated vapour is a perfect gas and the liquid's volume
is nothing beside it. It is not a rival theory of heat; it is the approximation that nineteenth-century
textbooks worked with, and Planck's *Treatise* prints how far it is off.

**What it computes.** The specific heat of a saturated vapour as the liquid's plus dL/dT
(`thermal/hist-steam-specific-heat`): 1.03 − 0.708 = 0.32 for steam at 100 °C.

**What is borrowed.** Nothing.

**What fails.** That eval: 0.32 against Regnault's 0.48 ("a value considerably too small", Planck § 182).
With the eval's error of 0.051 (which is mostly our cautious reading of one printed number, and the reason
the eval is not counted) it is in TENSION, not a FAIL.

**What it declines.** The slope of the vapour-pressure curve from the heat and the *measured* volume change
(`thermal/hist-latent-heat-steam`, `matter/water-clausius-clapeyron`): the shortcut would replace the
measured volume by RT/(mp), and those questions give the volume and not the pressure.

**What is not fair to it.** Nobody held it as a theory. It is here so that the steam evals are answered by
something other than the exact relation, with a number taken from the same book.
