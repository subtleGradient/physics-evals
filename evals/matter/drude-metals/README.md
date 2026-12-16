# matter/drude-metals

**A preview: shown, not counted** (compiled tables without published errors).

## What is asked

For ten metals (Al, Au, Cu, Fe, Mo, Ni, Pb, Ta, Ti, W) the eval gives the tabulated n and k at every
wavelength from 20 µm outwards, the far infrared, and asks for n and k at the shorter tabulated
wavelengths, in three bands scored as separate cases: 5 to 20 µm, 1.5 to 5 µm, and 0.5 to 1.5 µm.

The far infrared is where a metal responds to light much as it does to a battery: the given points fix
how well it conducts and how quickly its current decays.  The question is how far towards the visible
that knowledge carries.

## Design and error model, fixed before any theory was run

- Given: all tabulated points with λ ≥ 20 µm (13 to 17 per metal).  Targets: the rest, in three bands.
- Error: 5 % of the modulus √(n² + k²) for n and for k, uncorrelated.  Ours; the database has none.
- Verdict: χ² per degree of freedom, PASS to 2, TENSION to 4, FAIL beyond.

The eval first planned by the lead gave the electron density and the steady-current conductivity of each
metal instead of far-infrared points.  Those are handbook numbers, no handbook is on this machine, and
nothing is typed from memory here; the far-infrared n and k carry the same two pieces of information.

## Results

Filled in after the red commit.
