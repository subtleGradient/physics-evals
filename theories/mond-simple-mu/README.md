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

It implements no galaxy observable. A galaxy-pack module with this function
would fit rotation curves about as well as `theories/mond`; that comparison
belongs to the galaxy pack and is not made here.

Not included in that answer: the external field of the Galaxy (to first order
in a₀/g_N it does not change the spherical part of the anomaly), and any
relativistic completion.

## The Galaxy's field (added in session 3)

Three evals name this row under `selected_for` and it had no answer on them:
dynamics/saturn-external-field-quadrupole (counted) and the two wide-binary
evals (disputed, shown and not counted). `modules/external_field.py` answers
them with the two integrals of `theories/mond` (borrowed and flagged), run
with this row's interpolating function ν(y) = ½ + √(¼ + 1/y) and its a₀. The
field equation behind both is Milgrom's QUMOND, an additional postulate that
the algebraic law does not contain, named as in `theories/mond`.

**Expectation, written before the first run** (2026-12-15, fixer-2). The
simple function returns to Newton more slowly than the function of
`theories/mond`, whose quadrupole is already about ten times Cassini's value
(FAIL at 8.4σ on the last board). So: FAIL on the Saturn eval, by more than
mond's. On the wide binaries the simple function gives the larger boost of the
two (Banik et al. 2024, Table 4, print 1.42 against 1.37 at their a₀, as typed
in `theories/mond/derivations/check_external_field.py`), so FAIL on Banik 2024,
which measures no boost (mond: FAIL at 13.8σ), and at least TENSION on Chae 2023
(mond: 3.5σ). These are this row's own inconvenient evals; nothing is tuned.
