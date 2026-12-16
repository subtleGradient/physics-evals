# dynamics/saturn-external-field-quadrupole

**Question.** The solar system falls toward the centre of the Galaxy at about 2 × 10⁻¹⁰ m/s². In Newtonian
gravity and in general relativity a uniform external field cannot be felt inside a freely falling system. In
MOND it can: the field equation is non-linear, and the Galactic field deforms the Sun's own field into a
quadrupole aligned with the Galactic centre, Φ = −GM/r − (Q2/2) xⁱxʲ(eᵢeⱼ − δᵢⱼ/3). What is Q2?

**Why it is here.** It is the solar-system test of the same external-field effect that the wide-binary evals
ask about ([galaxies/wide-binaries-chae2023](../../galaxies/wide-binaries-chae2023/README.md)), and unlike
those it is not disputed. A MOND-like row that fits galaxy rotation curves has to say what its interpolating
function does at 10⁴ to 10⁶ times a0; this is where that shows.

**Data.** Q2 = (3 ± 3) × 10⁻²⁷ s⁻², from nine years of Cassini range and Doppler tracking (Hees, Folkner,
Jacobson & Park 2014), as quoted in Eq. 13 of Hees, Famaey, Angus & Gentile (arXiv:1510.01369, p.7). The
primary paper is not on this machine. Typed into `data/cassini-quadrupole/hees2016.yaml` with pages.

**What the theory sees.** The Sun's GM, the external field (1.9 × 10⁻¹⁰ m/s², the smaller of the source's two
estimates) and the Sun's distance from the Galactic centre (8.2 kpc). It returns Q2 in s⁻². One unscored
question asks at the source's larger field, 2.4 × 10⁻¹⁰ m/s².

**Scoring.** One number, quoted 1σ error, strict verdict by p-value.

**What is theory-laden** (full list in `eval.yaml`, written before any theory was run). The number is
second-hand and the details of the fit cannot be read here; Q2 is one added parameter of a general-relativistic
ephemeris; the direction is assumed, not fitted; only a quadrupole of this form is bounded.

**Who is favoured.** Newtonian gravity and general relativity, whose answer is the ordinary Galactic tide, three
to four orders below the error; and MOND interpolating functions that return to Newton fast. The source's
Table 2 shows which MOND functions survive; the answer of the function used by the board's `mond` row was known
from that table before the eval was written (`selected_for`).

**Known weaknesses.** One number, no holdout. The central value sits one standard error above zero, so an exact
zero is 1σ off and a quadrupole of 3 × 10⁻²⁷ s⁻² would score perfectly: the eval cannot distinguish those.

## First run (2026-12-16 UTC, no probes)

| theory | verdict | answer (s⁻²) | σ | how |
|---|---|---|---|---|
| status-quo | PASS | 1.1 × 10⁻³⁰ ± 100% | 1.0 | derived: the uniform field cancels; the in-plane Galactic tide (3/2) g_e/R₀ remains (flat rotation curve assumed; the local-density term is not computed) |
| mond | FAIL | 2.82 × 10⁻²⁶ | 8.4 | postulated: QUMOND, with Milgrom's integral for q(η) evaluated with the row's interpolating function and a0 = 1.1 × 10⁻¹⁰ m/s² (η = 1.73, −q = 0.19) |

The status quo's 1.0σ is the distance of the measured central value from zero, not a property of its
answer. The failure of `mond` is the published one: its interpolating function, 1/(1 − e^(−√y)), is the
source's ν̂₁, for which the source's Table 2 gives 31 × 10⁻²⁷ s⁻² at its own a0; `derivations/check_solar_quadrupole.py`
in the row reproduces that table to 2%. The failure belongs to this interpolating function, which the same
row needs for the radial acceleration relation; the source finds one family of functions (its ν̄ with α ≥ 2)
that fits rotation curves and stays inside the Cassini interval.
