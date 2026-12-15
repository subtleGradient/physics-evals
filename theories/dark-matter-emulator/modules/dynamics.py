"""A dark-matter emulator: light feels the enhanced potential, gravitational waves the bare one.

P1  The acceleration of matter, and the potential that light responds to, is g = nu(g_N/a0) g_N,
    with g_N the Newtonian field of the visible matter and nu the function of theories/mond.
P2  Gravitational waves propagate in the metric of the visible matter alone.

The eval gives the dynamical mass (what orbits respond to) inside a radius.  By P1 that is an
enhanced visible mass: g = GM_dyn/r^2 at that radius, and g_N follows by inverting P1.  On the
path outside, light is delayed as in general relativity by the dynamical potential,
2 (G M_dyn/c^3) ln(D/r), and the wave by P2 with the visible mass in its place.  Both potentials are
taken as those of point masses, as the eval's own reduction does; with the enhanced potential
carried outward by P1 instead (it falls more slowly than 1/r) the difference would be larger.
"""
import math

from pe_theory import borrow, observable

mond = borrow("mond", "modules/galaxies.py", only=[])


def newtonian_field(g, a0):
    """Solve nu(g_N/a0) g_N = g for g_N by bisection in the logarithm (the left side grows with g_N)."""
    lo, hi = math.log(g) - 2.0 * math.log(1.0 + a0 / g) - 1.0, math.log(g)
    for _ in range(200):
        mid = (lo + hi) / 2.0
        trial = math.exp(mid)
        if float(mond.nu(trial / a0)) * trial > g:
            hi = mid
        else:
            lo = mid
    return math.exp((lo + hi) / 2.0)


@observable("gw.potential_delay")
def potential_delay(inputs, ctx):
    kpc = 1e3 * ctx.constants["pc"]
    radius = inputs["inner_radius_kpc"] * kpc
    g = inputs["gm_m3_s2"] / radius ** 2
    visible_fraction = newtonian_field(g, ctx.parameters["a0_m_s2"]) / g
    log_path = math.log(inputs["distance_mpc"] * 1e3 * kpc / radius)
    delay_of_light = 2.0 * inputs["gm_m3_s2"] / ctx.constants["c"] ** 3 * log_path
    return {"gw_minus_light_delay_s": -(1.0 - visible_fraction) * delay_of_light}
