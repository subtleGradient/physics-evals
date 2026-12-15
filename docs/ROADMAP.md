# What to build next

Collected from the people who wrote each part. Ordered within each section by
how much each item would sharpen the comparison between theories.

## Evals that would separate theories that are tied today

| eval | what it would separate | what is missing |
|---|---|---|
| Halo structure without per-galaxy fits (rotation curves from a mass–concentration relation and abundance matching) | the standard stack from MOND-like theories on equal terms: today the standard theory answers rotation curves with 134 fitted numbers and declines the acceleration relation | a ΛCDM variant with those priors |
| KiDS lensing relation split by galaxy type | "g_obs depends on g_bar only" against halo models | data are in the uploaded archive (Fig. 8 files) |
| Dipole radiation: pulsar–white-dwarf binaries; the −1PN coefficient from GWTC-5 | any theory with a scalar or vector mode (Einstein-aether, the capillary variant) from general relativity | pulsar–white-dwarf timing tables; a capability for radiated mode content |
| Raw-observable preferred-frame tests (orbital polarisation against velocity through the frame) | media with a rest frame that cannot honestly answer in PPN language | capabilities and the original papers |
| CMB acoustic peaks as a train eval with a real recombination calculation | theories without a cold component, decisively | a Boltzmann or recombination module in the reference |
| Growth of structure (fσ₈) | dust as an integration constant against particle dark matter | a growth capability; data are in the BAO bundle |
| Neutron skins (PREX-II, CREX), ⁴He form factor, B(E2) values, separation energies | nuclear models beyond the liquid drop | extraction from uploaded PDFs |
| Measured Lyman-α of He II … C VI; deuterium isotope shift; hyperfine splittings | atomic theories at the next rung | NIST line lists; a capability with nuclear moments |
| π p and K p total cross-sections | universality of the ln² s term | data are in the PDG bundle |
| White-dwarf mass–radius relation (Gaia) | any theory of degenerate matter plus gravity | catalogue is uploaded; needs a capability |
| More glass-formers with the loss-peak height as input; aging of other liquids | constitutive laws for viscous liquids, where continuum mechanics is the reference | data are in the Roskilde archives |

Not buildable from what is uploaded (no tabulated measurements with
uncertainties): water at negative pressure, cavitation thresholds, vortex-dipole
periods in condensates, Hawking temperature of a sonic horizon.

## Harness

1. **Evals kept out of the repository.** The one defence against a theory tuned
   on public data. A referee runs them; the repository holds only their hashes.
2. **Per-answer basis.** `ctx.assume` records what a theory says it did not
   derive. The formal track can check the opposite claim: mark an answer
   "derived" only when a Lean theorem connects it to the theory's definitions.
3. **One-sided limits and asymmetric errors** in the base scoring class; several
   evals hand-roll them.
4. **Shared nuisances across evals** (one stellar-mass scale for all SPARC evals).
5. **Fit quality.** Least-squares polishing with residual vectors; profile
   limits for parameters the data bound from one side only; a warning when a
   parameter is fitted only outside the domain that declares it.
6. **Uncertainty propagation for evals with custom scoring.**
7. **A second implementation of the reference in another language**, checked
   answer-for-answer against the first.
8. **More constants** (or more digits) in `pe/constants.py` if the hydrogen ladder
   is to go below 2 × 10⁻¹¹.

## Formal track

See `formal/README.md`. Next obligations: the perihelion formula from the
geodesic equation of a static metric; the Friedmann first integral from the
homogeneous action; wave speed from a quadratic Lagrangian; dimensional
consistency of every capability answer.

## Theories

- **binyamin-at**: see its README, "For the author". The three decisions that
  move the most cells are the static metric, a two-body and radiation law, and
  a distance law derived from the metric.
- **claude-medium**: see its README, "Open problems". The first is one
  constitutive law with both a cold component and a low-acceleration regime.
- **Candidates worth adding as baselines**: the Skordis–Złośnik theory;
  superfluid dark matter; Verlinde's emergent gravity (the KiDS paper tests it);
  ΛCDM with evolving dark energy; conformal gravity.
