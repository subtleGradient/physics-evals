# matter/water-sound-speed

**Not counted** (`counts: false`): shown on the board, not summed into any total. The reason is in
"What this eval cannot do" below.

**Question.** A fluid is at rest at a known temperature, pressure and density. Its heat capacities
c_p and c_v and its thermal expansion coefficient α are measured. How fast does sound travel in it?

    sound_speed_m_s, in the limit of low frequency and small amplitude

**Why it is here.** It is the oldest place where mechanics alone gives the wrong answer and
thermodynamics repairs it. Newton computed the speed of sound from Boyle's law and was 15 % low in
air; Laplace made the compressions adiabatic. The general statement needs no gas law:

    w² = (∂p/∂ρ)_s = (c_p/c_v)(∂p/∂ρ)_T,   c_p − c_v = T α²/(ρ κ_T)   ⇒   w² = c_p (c_p − c_v) / (c_v T α²)

and holds for a liquid as well as for a gas. The eval asks it of both.

## Data

The NIST Chemistry WebBook table of water on the 0.1 MPa isobar, 274 K to 600 K in steps of 2 K, five
significant figures ([provenance](../../../data/nist-webbook-water/PROVENANCE.md)).

- **Cases:** every 10 K where a five-row stencil fits inside one phase: liquid at 290 K to 360 K (8),
  steam at 380 K to 590 K (22). Twelve of the 30 are a hash-selected holdout.
- **Inputs:** T, p, ρ, c_p, c_v from the row, and α = −d ln ρ/dT from the five-point derivative of the
  density column over T − 4 K … T + 4 K.
- **Target:** the tabulated sound speed: 1472 to 1555 m/s in the liquid, 477 to 594 m/s in steam.
- **Off-grid questions** (asked, not scored): four made-up states (an air-like gas, a mercury-like
  liquid, a cryogenic liquid, a dense hot gas).

Pressure and density are given although the thermodynamic answer does not use them once α is known:
Newton's and Laplace's gas formulas need them, and a theory should not be refused its own inputs.

## Error model (ours; fixed before any theory was run)

Rounding as in the sister eval (one unit of the fifth figure over √12), carried through: the density
stencil for α (the largest term in steam, 0.09 % to 0.23 %), a truncation bound (five-point against
three-point), c_p and c_v weighted by the sensitivity of the answer to each, and the printed sound
speed. In the liquid the answer depends on the small difference c_p − c_v and on a small α, and the
error is 0.2 % to 0.9 %.

A candidate case is kept if its error is below 1 %. That rule, which uses the inputs only, drops one
candidate: the liquid at 280 K, near the density maximum at 277 K, where α is almost zero and five
figures do not determine it (4 %).

The weights of c_p and c_v are those of the thermodynamic formula. This is where the error model
leans on the theory it tests.

## What this eval cannot do

The table is computed from one Helmholtz free energy (IAPWS-95), and its sound speed is the adiabatic
derivative of that function. The identity above holds in the table by construction. The eval can show
that a theory's account of sound is not the thermodynamic one. It cannot show thermodynamics wrong,
and that is why it is not counted.

It would become a real test with measured sound speeds (for liquid water at atmospheric pressure
these exist to a few parts in 10⁵), measured densities along the isobar, and calorimetric heat
capacities, each from its own experiment with its published uncertainty. None is on this machine.

## Scores (2026-12-15)

| theory | verdict | why |
|---|---|---|
| status-quo | PASS, χ²/dof 0.82 | adiabatic sound with the general Mayer relation |
| thermodynamics | the same, borrowed from the status quo | |
| newton-sound | FAIL, closeness 20 % | √(p/ρ): 13 % low in steam at 380 K (isothermal, and steam is not quite ideal), and 10 m/s in the liquid, where Boyle's law does not hold |
| every other theory | out of scope | |

## Known weaknesses

- Not a test against nature (above).
- α is obtained by differencing a rounded table, which costs two digits; the eval is much less
  precise than the table.
- One isobar of one substance; no dispersion, no relaxation, no shear waves.
