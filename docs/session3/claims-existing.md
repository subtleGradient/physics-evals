# claims-existing: the claims blocks of the rows that existed before session 3

Helper: claims-existing. Job: give every theory row that existed before the evening of session 3 a `claims:`
block (what it says about faster-than-light travel, dimensions, entanglement, what it posits unseen and how much of
the energy budget that is, and its untested predictions), and deliver the table as text.

## What is committed

- A `claims:` block appended to 52 manifests, `theories/<name>/theory.yaml`. Nothing else in those files
  changed: the script that appended the blocks asserted that the parsed manifest minus `claims` is identical
  before and after, and the diff has 52 hunks, all additions at the end of a file.
- `docs/CLAIMS.md`: the table for all 139 rows that declare claims (the 52 here, marked with a dagger, and 87
  written by the rows' own authors), with a how-to-read section, the rule for the shares, tallies, and every
  row's notes and source.
- With the lead's leave, two small edits to claims blocks that are not among the 52: theories/lambda-cdm now
  carries the cold-dark-matter share by the same computation as status-quo (it showed 70.5 per cent for the
  model that status-quo showed at 95.3), and 29 rows created during the session (fifteen historical rows, two
  gravity comparators, twelve engineering libraries; the list is in the commit) gained the one line
  `energy_budget: not addressed`, because their empty unseen list meant "says nothing about the universe" and
  was being read as zero.
- `docs/session3/claims_table.py`: generates `docs/CLAIMS.md` from the manifests and recomputes the typed
  shares from the declared parameters. It exits with an error naming the rows if a share has gone stale.

Checks at the time of the last commit: `./pe list` prints every row; `python3 -m unittest discover -s tests`
ran 70 tests, all passing. No eval was run: the blocks are declarations and no verdict reads them.

## Rules applied (so that a reader can disagree with a rule instead of with 52 cells)

1. **ftl: allowed** means the theory contains a body, a wave or an influence that outruns light, whether or not
   a message can ride on it. That puts Newton (instant gravity), the rigid ether (Newtonian matter in a medium
   with a wave speed), fluid3d-sink, both Einstein-aether rows (their own wave modes at or above c in the
   preferred frame) and TeVeS (its gravitational waves cross a galaxy ahead of light, by the row's own answer)
   on the same side as pilot-wave. Each note says which kind it is. **forbidden** is used only where the theory
   is relativistic by construction. **unspecified** is used for non-relativistic formulas and models that are
   silent (Bohr, Schroedinger quantum mechanics, MOND's algebraic law, Koide).
2. **Dimensions** are 3+1 unless the theory needs others; only string-theory differs among these 52 (9+1). Rows
   that say nothing are written 3+1 with the note "assumed, not claimed".
3. **Entanglement** is "real" for quantum theories of several particles or of fields, "unspecified" for
   classical theories and for one-formula or one-particle models. None of the 52 denies it.
4. **Unseen** lists what the theory needs and nobody has observed directly: an ether, a scalar field, quarks, a
   dark fluid, extra dimensions. A share is given only where the row's own declared parameters give one.
5. **A row that borrows the status quo's cosmology carries the status quo's dark sector**, with the same shares,
   flagged as borrowed. String theory, loop quantum gravity and asymptotic safety pass the cosmology pack only
   because flat Lambda-CDM is inside them; it would be uneven to charge the 95 per cent to the status quo alone.
6. **`energy_budget: not addressed`** marks rows that say nothing about the content of the universe (atoms,
   nuclei, particle patterns, ethers, solar-system gravity). Rows that answer galaxy or cosmology questions and
   invoke nothing (newton, mond, conformal-gravity, dark-matter-emulator, milne, and mond-simple-mu because
   having no dark matter is what MOND is) keep a real zero, with a note that a zero is what the row invokes, not what it explains, and an `unexplained` list.
7. **Untested** means "no eval on this board decides it". Where the world has already decided (SU(5) proton
   decay, the Chaplygin gas's power spectrum) the line says so. Rows whose every statement is tested here or
   was settled long ago have an empty list and an `untested_note` that says why.

## The shares

All from files in this repository, none from memory:

| quantity | value | from |
|---|---|---|
| Omega_m | 0.295 | theories/status-quo/observables.d/_shared.yaml (fitted) |
| H0 | 68.85 km/s/Mpc | the same file (fitted) |
| omega_b_h2 | 0.02237 | data/planck-2018/cmb_summary.yaml, the input of cosmology/planck2018-acoustic-scale |
| Omega_b = omega_b_h2 / h^2 | 0.0472 | computed |
| dark energy = 1 - Omega_m | 0.705 | computed (radiation, below 0.001, neglected) |
| cold dark matter = Omega_m - Omega_b | 0.248 | computed |
| unseen in all | 0.953 | sum |

w0wa-cdm, chaplygin-gas, eds and rh-ct use their own fitted H0 (and Omega_m where they have one) in the same
formulas: 0.952, 0.952, 0.898 and 0.956. The spread from 0.952 to 0.956 is the fitted H0, not a different
claim. The Einstein-de Sitter figure is low because its fitted H0 (46.85) makes the same baryon density a tenth
of the critical density.

## Judgment calls a reviewer may want to overturn

- **status-quo/theory.yaml was edited** (append only). The rule is that the status quo takes additive files
  only, but the loader does not read `claims` from `observables.d`; the lead approved the append.
- **Einstein-aether and TeVeS as "allowed".** Their authors would say "causal": a preferred frame or a second
  metric orders events, and no loop closes. The notes say so. Under rule 1 they still contain signals that
  outrun light, and the owner's question was about exactly that.
- **The rigid ether as "allowed".** This is our reading of nineteenth-century mechanics (nothing in it limits
  the speed of a body through the medium), not a sentence of Fresnel's or Maxwell's.
- **Bohr's orbits, Dirac's negative-energy states and the wave function of quantum mechanics are listed as
  unseen.** The same standard puts the pilot wave's wave function and the ether on the list; leaving them off
  for the textbook theories would not be even-handed.
- **Eddington's exact count of particles in the universe** is quoted from memory as an untested prediction and
  marked as such.
- **rh-ct at 95.6 per cent.** Melia's model needs a total fluid with rho + 3p = 0; what that fluid is made of is
  not stated, so everything but the baryons is counted as unseen.
- **MOND's "unexplained" list** (clusters, the microwave background) is from memory and qualitative; no eval
  here tests either.

## What is honest to claim, and what is not

- Honest: the table exists for every non-fixture row except the three frozen asymmetric-tensor rows; every
  number in the 52 blocks is computed from declared parameters and is rechecked by a script; every block names
  its source and marks recollection.
- Not honest to claim: that the blocks are the theories' authors' words. Most are "our reading" of references
  that are cited in the manifests from memory; only Will's review (Brans-Dicke, Nordstrom, TeVeS), Jacobson's
  and Oost's papers (Einstein-aether), Brouwer et al. (Verlinde) and Fienga and Minazzoli (the simple-mu MOND)
  are on this machine.
- Not honest to claim: that a zero or a small share is a merit. The share measures what a theory invokes; the
  board's verdicts measure what it explains. Milne's empty universe invokes nothing and fails the supernovae.
- Not comparable across rows without care: "unseen" mixes things of very different standing (quarks, which are
  inferred from thousands of measurements, and an ether nobody can detect by construction). The count of
  unseen ingredients that the 'most real-world sci-fi' badge uses treats them alike.

## What a classical continuum model would have to say

A continuum row (fluid4d is the one under construction) has to fill the same five cells, and each is a place
where the owner's hopes and the evidence can part:

- **Faster than light.** If matter is made of the medium's waves with one speed, nothing outruns light locally
  (fluid3d-river, the Lorentz and MacCullagh ethers: "forbidden"). If the medium has any second wave speed above
  c, or bulk flow that carries bodies, the honest cell is "allowed", and the Einstein-aether rows show what one
  measurement (GW170817) does to a second speed.
- **Dimensions.** A medium in four space dimensions is an extra dimension exactly as a string compactification
  is, and goes in the cell as 4+1.
- **Entanglement.** A local classical medium has to choose: "denied", and then it owns the Bell evals of this
  board (the rows local-hidden-variables and superdeterminism show the two ways that goes), or "real" with a
  stated non-local element, as pilot-wave does.
- **Unseen.** The medium itself is unseen, and if it carries the energy of what the status quo calls dark
  matter and dark energy its share is the same 95 per cent, renamed. A smaller share is a claim only if the row
  passes the cosmology pack with it.
- **Untested predictions.** This is the cell a continuum model can win: a second polarisation, a dispersion at
  short wavelength, a departure from w = -1, each with the measurement named.

## Not built, and why

- No change to asymmetric-tensor* or fluid4d, and none to the rows created during the session beyond the one
  line named above (the twelve engineering rows were committed by their own author in the same minute, with
  the same line). Three parts of the status quo whose blocks are the lead's still show a zero that means "not
  addressed": strong-phenomenology, thermodynamics, and general-relativity, which declines the galaxy and
  cosmology packs and says so in its note.
- No harness change by this helper. The lead made two on request: `energy_budget: not addressed` gives an
  unknown share instead of zero, and the 'biggest IOU' badge compares shares in whole per cent with ties going
  to the reference row (eight rows share 95.3 per cent, and rh-ct led by 0.3 through its fitted H0). One more
  would help: a test that runs `docs/session3/claims_table.py`, so that a refit of Omega_m or H0 cannot leave
  stale shares in eleven manifests.
- No page work: the page shows the first two untested predictions and none of the notes; `docs/CLAIMS.md` has
  all of it.

## Data wish list

Sources that would turn "our reading, from memory" into a quotation with a page number:

- M. Milgrom, Astrophys. J. 270, 365 (1983) (MOND: the external field effect).
- J. D. Bekenstein, Phys. Rev. D 70, 083509 (2004) (TeVeS: its own statement on causality).
- E. Verlinde, arXiv:1611.02269 (emergent gravity: entanglement, and whether the scale follows H(z)).
- L. Berezhiani and J. Khoury, arXiv:1507.01019 (superfluid dark matter: clusters, vortices).
- J. Polchinski, String Theory, or any review that states the dimension count and the moduli problem.
- C. Rovelli and L. Smolin, Nucl. Phys. B 442, 593 (1995), and a loop-quantum-cosmology review (the bounce).
- M. Shaposhnikov and C. Wetterich, arXiv:0912.0208 (asymptotic safety: the desert assumption).
- P. D. Mannheim, Prog. Part. Nucl. Phys. 56, 340 (2006) (conformal gravity: lensing and cosmology claims).
- F. Melia and A. Shevchuk, arXiv:1109.5189 (R_h = ct: what the total fluid is made of).
- H. A. Lorentz (1904) and J. Larmor, Aether and Matter (1900), for the ether rows.
