# galaxies/sparc-rotation-curves

**Question.** Given where the stars and gas of a disk galaxy are, how fast does
matter orbit at each radius? The theory sees no observed velocity.

**Why it is in the suite.** It is the cleanest place where "gravity from the
matter we see" fails by a large factor. The data are public and machine-readable,
the inputs and outputs are close to what telescopes record, and the rival answers
differ in kind: more matter (a halo per galaxy), a different force law, or a
medium. It rewards theories with few numbers and exposes theories that need many.

**Data.** SPARC (Lelli, McGaugh & Schombert 2016, arXiv:1606.09251): 175 disk
galaxies with 3.6 µm photometry and HI/Hα rotation curves.

| step | galaxies | points |
|---|---|---|
| all of SPARC | 175 | 3,391 |
| quality flag 1 or 2 and inclination ≥ 30° (the paper's science sample) | 153 | 3,168 |
| points with velocity error ≤ 10% of the velocity | 149 | 2,700 |

One case per galaxy; 104 galaxies in the dev split, 45 held out.

**What the theory sees.** Radii; the Newtonian circular speeds of gas, disk and
bulge that the SPARC team computed from the observed gas and light (disk and
bulge for a mass-to-light ratio of 1); the adopted mass-to-light ratios and
helium factor; surface brightnesses; and global properties (distance,
inclination, luminosities, scale length, HI mass, type).

**Scoring.** Residuals are taken in log10 of the speed. The covariance of a
galaxy's points is

    C = diag(errV²) + Σ_modes (f_m V)(f_m V)ᵀ

with the published per-point errors and five per-galaxy modes
([../_shared.py](../_shared.py), `error_modes`; numbers and page references in
[data/sparc/adopted.yaml](../../../data/sparc/adopted.yaml)):

| mode | fractional size f(r) | median | largest | side |
|---|---|---|---|---|
| inclination | d inc / tan inc, same at all radii | 3.4% | 30% | data |
| distance | ½ dD/D, same at all radii | 6.9% | 15% | inputs |
| disk mass-to-light | ½ · ln10 · 0.1 dex · (disk share of V_bar² at r) | ≤ 10.8% | 11.5% | inputs |
| bulge mass-to-light | same with the bulge share (31 galaxies) | 0 | 11.5% | inputs |
| gas mass | ½ · 10% · (gas share of V_bar² at r) | ≤ 2.1% | 4.8% | inputs |

Because the per-galaxy part is our construction the verdict is a band:
PASS χ²/dof ≤ 2, TENSION ≤ 4, FAIL beyond.

## Referee's report on version 1, and what changed

Version 1 of this eval (commit 1fb6ae9) was reviewed before any theory other
than visible-matter Newton had been run. Changes, in order of importance:

1. **The correlated error had the wrong shape.** v1 added one rank-one mode per
   galaxy, proportional to the speed, whose size was the quadrature sum of the
   inclination, distance and mass-to-light terms, the last one using the *median*
   stellar share. But the three sources are independent, and the mass-to-light
   mode is not proportional to the speed: it is large where stars dominate
   (inside) and small where gas dominates (outside). v2 builds the covariance
   from separate modes with their own radial shapes, treats disk and bulge
   separately, and adds the HI flux calibration (10%). A wrong mass-to-light
   ratio can now tilt a predicted curve, not only shift it.
   Effect on visible-matter Newton: χ²/dof 120.8 → 20.8. It still fails by more
   than 200σ; the old number overstated the failure because a tilt was charged
   point by point.
2. **A number from memory.** v1 used a mass-to-light scatter of 0.11 dex
   "adopted in the RAR papers". Those papers (Lelli et al. 2017, Li et al. 2018)
   are not on this machine. v2 uses the "∼0.1 dex" printed in the SPARC paper
   (Sect. 5.3.2) and records the page.
3. **Selection.** v1 required at least 5 surviving points, which silently removed
   21 of the 153 galaxies of the science sample, all of them dwarfs or
   low-surface-brightness galaxies (and the journal entry said 153). v2 keeps
   every galaxy with at least one surviving point: 149 galaxies, 2,700 points.
4. **Parsing.** The byte-by-byte header of `SPARC_Lelli2016c.mrt` does not match
   its rows, so fixed-width parsing is not possible; splitting on white space is
   correct (175 rows × 19 fields, no touching fields; `tests/test_sparc.py`).
   v1 was right here; v2 adds the check and reads four more columns.
5. **Inputs.** Added `helium_factor` (so that no theory has to carry 1.33) and
   `bulge_luminosity_1e9lsun` (so that a theory that needs the total baryonic
   mass does not have to assign the bulge the disk's mass-to-light ratio).

Not changed: the 10% cut on velocity errors. It is a convention of the
radial-acceleration literature, not of the SPARC paper; with a χ² that weights
points by their errors it is not needed, and it removes 468 points, mostly the
slow inner points of dwarfs. It was kept because changing the selection after
seeing which theories it helps would be worse than keeping a conventional cut.

## Known weaknesses

- **The input-side modes use the Newtonian response.** Distance, mass-to-light
  and gas-mass errors change the *prediction*, by an amount that depends on the
  theory. We move them to the data side with d ln V / d ln M = ½ × share, exact
  for visible-matter Newton and an upper bound for deep-MOND-like laws (¼) and
  for halo models. Theories other than Newton therefore get somewhat more slack
  than they are entitled to. The fix is for the harness to measure each theory's
  own response (proposed to the lead; not implemented).
- **The inputs are Newtonian speeds.** A theory whose field equation is not a
  local function of the Newtonian acceleration (for example a modified Poisson
  equation in a flattened system) has to approximate.
- **One mass-to-light ratio for all galaxies.** Fitting it per galaxy is a
  different question, asked by `galaxies/sparc-outer-from-inner`, where fits are
  measured.
- **Hubble-flow distances assume H0 = 73 km/s/Mpc** for 82 galaxies; a theory
  with another distance scale would shift all of them together, which the
  per-galaxy distance mode does not represent.
- **The per-point errors are not purely statistical** (they include the
  approaching/receding asymmetry) and are treated as uncorrelated between radii,
  although beam smearing correlates neighbours.
- Linearised modes are a poor description when an inclination error is 10° at
  an inclination of 30° (f = 0.30).

## Scores

See the bottom of [../README.md](../README.md) for the table of all galaxy evals.
