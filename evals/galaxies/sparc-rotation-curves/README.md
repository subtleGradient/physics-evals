# galaxies/sparc-rotation-curves

**Question.** Given where the stars and gas of a disk galaxy are, how fast does
matter orbit at each radius?

**Why this is the first eval.** It is the cleanest place where "gravity from the
matter we see" fails by a large factor, the data are public and machine-readable,
the inputs and outputs are close to what telescopes record, and the rival answers
differ in kind: more matter (a halo per galaxy), a different force law, or a
medium. It rewards theories with few numbers and exposes theories that need many.

**Data.** SPARC (Lelli, McGaugh & Schombert 2016): 175 disk galaxies with 3.6 µm
photometry and HI/Hα rotation curves. After the standard cuts (quality 1–2,
inclination ≥ 30°, velocity error ≤ 10%, at least 5 points) the eval has one
case per galaxy.

**What the theory sees.** Radii, the Newtonian circular speeds of gas, disk and
bulge computed from the observed light and gas, the adopted mass-to-light ratios,
and global properties. It never sees an observed velocity.

**Scoring.** χ² of the predicted against the observed circular speed, with the
published per-point error and one fully correlated fractional error per galaxy
for inclination, distance and mass-to-light uncertainty (formula in
[../_shared.py](../_shared.py), `correlated_fraction`). Because that error model
is ours, the verdict is a band: PASS χ²/dof ≤ 2, TENSION ≤ 4, FAIL beyond.

**Known weaknesses.**

- The inputs are Newtonian speeds. A theory whose field equation is not a local
  function of the Newtonian acceleration has to approximate.
- The mass-to-light ratio is fixed. Fitting it per galaxy is a different
  question, asked by `galaxies/sparc-outer-from-inner` where fits are measured.
- The correlated error uses the Newtonian response (½) for distance and
  mass-to-light. It is generous to theories with a weaker response.
- Distances of 97 galaxies assume H0 = 73 km/s/Mpc.

**Selftest (2026-12-15).** noise: FAIL, closeness 0%, χ²/dof ≈ 1.6 × 10⁴. oracle:
PASS at 100% and flagged `lookup-like`, carrying 32,542 bits to reproduce 8,623.
