# mond-simple-mu

Milgrom's modified dynamics, μ(g/a₀) g = g_N, with the "simple" interpolating
function μ(x) = x/(1 + x) and the acceleration scale a₀ = 1.1×10⁻¹⁰ m/s² that
`theories/mond` fitted to the SPARC rotation curves.

It exists for one reason: to put on the board the failure that
`dynamics/solar-system-extra-acceleration` was written to detect. For an
isolated spherical mass the law gives

    g − g_N = ½ [√(g_N² + 4 a₀ g_N) − g_N]  →  a₀   for g_N ≫ a₀,

an extra pull of 10⁻¹⁰ m/s² at every planet, four orders of magnitude above
what the perihelia of Mars and Saturn allow. The exponential function used by
`theories/mond` reaches the Newtonian regime fast enough to pass.

It implements no other observable. A galaxy-pack module with this function
would fit rotation curves about as well as `theories/mond`; that comparison
belongs to the galaxy pack and is not made here.

Not included: the external field of the Galaxy (to first order in a₀/g_N it
does not change the spherical part of the anomaly), and any relativistic
completion.
