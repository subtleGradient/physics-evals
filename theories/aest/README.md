# aest

The relativistic theory for MOND of Skordis and Zlosnik (Phys. Rev. Lett. 127, 161302, 2021; arXiv:2007.00082,
in `~/Uploads/02c_arxiv-modified-gravity-dark-sector/teves-aest/`), usually called AeST (aether-scalar-tensor).

## What the theory says

An action (Eq. 5, p.2) for the metric, a scalar phi and a unit timelike vector A_mu, with a free function
F(Y, Q), built to meet five stated requirements (p.1):

| requirement | how the paper meets it | what this row does |
|---|---|---|
| (i) general relativity where gradients are large | tracking or screening of the scalar (parameter lambda_s), p.2 | out of scope: a requirement the action meets, not a computed limit (row `general-relativity`) |
| (ii) the MOND law where they are small | quasistatic limit, Eq. (6), p.3, with the interpolating function left free | borrows `mond` (its function and its fitted a0), `postulated` |
| (iii) a cosmology like Lambda-CDM's | the scalar's density scales as dust; Lambda stays a free parameter, pp.2-3 | out of scope: the background is not computed from the action here (row `lambda-cdm`) |
| (iv) lensing without dark matter | Psi = Phi, p.3 | borrows `mond`'s lensing answers, `derived` |
| (v) tensor waves at the speed of light | "the tensor mode action is as in GR", p.5 | its own two cells: gw.speed, gw.potential_delay |

Matter couples to the metric alone (p.3), so the laboratory Lorentz tests and free fall would be answered as in
general relativity (our reading); the source does not compute them, so they are out of scope.

AeST is a relativistic completion of MOND, so the row declares `extends: mond` and borrows `mond`'s galaxy
module.  Until turn 5 it also borrowed general relativity's and flat Lambda-CDM's answers from `status-quo`
and Newton's from `newton`; those were bolt-ons (docs/DECOMPOSITION.md) and are now out of scope.

## Results of the last run (no probes)

- Own cells: dynamics/gw170817-speed PASS, dynamics/gw170817-shapiro-delay PASS (`teves` fails both).
- Borrowed from `mond`: the galaxy pack as `mond` scores it (rotation curves PASS at chi2/dof 4.4 in sample,
  outer-from-inner TENSION, lensing-circular-velocity TENSION, the rest PASS).
- Out of scope, each with its reason: the cosmology pack, the solar-system tests, the laboratory Lorentz tests and
  free fall (all borrowed from `status-quo` until turn 5), preferred-frame parameters, binary pulsars, the Nordtvedt effect, G-dot,
  the extra acceleration at the planets, wave polarizations, black-hole shadows, gyroscopes, the primordial
  spectrum, and everything outside gravity and cosmology.

## What is honest to say

- **The row shows consistency, not success.**  Every pass except two is MOND's answer, and the theory
  was written so that it would carry over.  The two cells of its own are a requirement imposed after
  the measurement.  The board draws all of this as borrowed, and it should.
- **What it adds to the board** is a contrast with `teves`: the same ingredients, arranged so that gravitational
  waves and light share a null cone.
- **Where the borrowing from `mond` is weakest, and what is not borrowed.**  (a) The MOND law holds only for r below r_C ~ (r_M mu^-2)^(1/3); the source
  requires mu^-1 > ~1 Mpc, which puts r_C near 200 kpc for a galaxy of 1e11 solar masses at the bound.  The
  lensing evals that reach 1 to 2 Mpc (lensing-circular-velocity, lensing-rar-deprojected) are answered in the
  limit mu -> 0; at the bound the theory's own answer there would be different and is not computed.  (b) The
  solar-system behaviour is a requirement, not a post-Newtonian calculation: the source says corrections must
  be below 1e-4 at Mercury and does not compute them (hence out of scope).  (c) The cosmological background is
  Lambda-CDM's only up to corrections the source says must be small (hence out of scope); the interesting part
  (perturbations, Figs. 1 and 2 of the paper) is not asked by any eval here, and the spectra are printed as
  figures only.
- **Not computed in the source, and so not here:** the preferred-frame effects of its vector field, which is
  where a theory with an aether is most exposed (dynamics/preferred-frame-gravity; compare `einstein-aether`),
  and the radiation of its scalar and vector modes by binary pulsars.

## Sectors

gravity and cosmology.  It says nothing about quantum theory, atoms, nuclei or particles.
