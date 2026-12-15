# nordstrom

Gunnar Nordström's second scalar theory of gravitation (1913), the first consistent relativistic
theory of gravity, in the geometric form that Einstein and Fokker gave it in 1914:

1. Spacetime is conformally flat: g = φ² η.
2. The Ricci scalar is proportional to the trace of the stress-energy tensor; in vacuum it
   vanishes, which for g = φ² η is the wave equation □φ = 0.
3. Matter and light move on the geodesics of g; clocks read its proper time.

Outside a static spherical body φ = 1 − GM/(rc²) exactly, so

    ds² = (1 − GM/(rc²))² (−c² dt² + dr² + r² dΩ²).

That metric is all this directory contains (`modules/gravity.py`, ten lines); every number comes from
the theory-neutral geodesic library `sdk/python/pe_geodesics.py`.

## Why it is here

It is the best wrong theory of gravity there is. It is Lorentz invariant, it is a metric theory, it
obeys the equivalence principle even for self-gravitating bodies (Will, arXiv:1403.7377, p.29), it has
no adjustable number, and it gets the Newtonian limit and the gravitational redshift right. It fails
because a conformally flat metric cannot bend light, and because its second-order term makes the
perihelion of Mercury retreat. An eval of gravity that cannot tell it from general relativity is not
measuring curvature of space.

| observable | Nordström | general relativity |
|---|---|---|
| perihelion advance | −1/6 of Einstein's (PPN γ = −1, β = ½) | 1 |
| light deflection | 0 | 1 |
| Shapiro delay | 0 (no logarithm) | 1 |
| gravitational redshift | 1 at first order | 1 |
| geodetic precession | −1/3 | 1 |
| frame dragging | 0 | 1 |
| black-hole shadow | abstains: no photon sphere, no horizon | 2√27 GM/(c²D) |

## Sources

No paper by Nordström is on this machine. The statement of the theory above follows the textbook
account; the one sentence about it in a file here is Will's, quoted in `theory.yaml`. The PPN values
γ = −1, β = ½ are not typed in: they are what the metric above gives, and the unit tests of the
geodesic library check the corresponding first-order coefficients.
