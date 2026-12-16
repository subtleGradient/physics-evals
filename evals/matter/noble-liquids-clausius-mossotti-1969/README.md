# matter/noble-liquids-clausius-mossotti-1969

**Question.** The refractivity of argon, krypton or xenon gas is known at some twenty wavelengths, at a known
number density. The liquid is about 800 (argon), 650 (krypton) or 500 (xenon) times denser. What is the refractive
index of the liquid, at each of 8 to 10 wavelengths and 4 or 5 temperatures?

**Why it is here.** It is the cleanest test of how a dense medium is built from its atoms. Three famous rules
give three different answers from the same inputs:

| rule | what is proportional to the density | whose |
|---|---|---|
| Newton–Laplace | n² − 1 | the emission theory of light (Newton's *Opticks*; Laplace) |
| Gladstone–Dale | n − 1 | an empirical rule (1863) |
| Lorentz–Lorenz (Clausius–Mossotti) | (n² − 1)/(n² + 2) | the local field of the electron theory (1869–1880) |

At the density of liquid argon they differ by about 0.009 and 0.02 in n, against a printed precision of 0.0001.

## Data

- Liquid: Sinnock and Smith (1969), 13 rows (argon at 83.81, 86, 88, 90 K; krypton at 115.95, 118, 122, 126 K; xenon
  at 161.35, 166, 170, 174, 178 K), 117 indices to four decimals, from the refractiveindex.info database.
- Gas: Larsén (1934) for argon, Koch (1949) for krypton and xenon, tabulated, same database.
- Densities: reference equations of state ([data/coolprop-noble-fluids](../../../data/coolprop-noble-fluids/PROVENANCE.md)).
  They are inputs and are not measurements made with the indices.

One case per substance (the rows of a substance share the gas table and the equation of state).

## Error model (ours, written before any theory was run)

Each printed index ±0.0001, independent; plus 0.16 % of n − 1 common to a substance (0.12 % for the gas scale, from
the one lab-to-lab comparison in these files; 0.10 % for the density, our allowance). Verdict by χ² per degree of
freedom (PASS ≤ 2, TENSION ≤ 4).

## Weaknesses

- The density is from a fitted equation of state, evaluated by a library that is not one of the owner's files. Its
  error is not printed on this machine. If it is larger than 0.1 %, the verdicts near the boundary move.
- The conditions of Koch's krypton and xenon gas tables are assumed (0 °C, 760 torr), not stated in the file.
- Temperature errors and purity are not modelled; the tables look smoothed.
- One value is left out by rule (a probable misprint; see data/refractiveindex-info/PROVENANCE.md).
- The atom's polarizability is not exactly the same in the liquid. A failure of the Lorentz–Lorenz row at the level
  of a few parts in a thousand is physics, not a fault of the eval.
