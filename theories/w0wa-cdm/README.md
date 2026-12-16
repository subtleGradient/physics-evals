# w0wa-cdm

Dynamical dark energy in the Chevallier-Polarski-Linder (CPL) parametrization: flat Lambda-CDM with
the cosmological constant replaced by a dark energy whose equation of state is
w(a) = w0 + wa (1 - a). This is the model in which the DESI collaboration reported a preference for
evolving dark energy in 2024-2025.

## What is claimed

Nothing about what the dark energy is. The claim is that the expansion history is described better by
two more numbers than Lambda-CDM has, and that the data prefer values away from w0 = -1, wa = 0.

## What is computed here

`modules/cosmology.py` is the background of `status-quo` with one extra factor,

    rho_de(z)/rho_de(0) = (1+z)^(3 (1 + w0 + wa)) exp(-3 wa z/(1+z)),

and the same routines of `sdk/python/pe_cosmology.py` for distances, the expansion rate and the sound
horizon. At w0 = -1, wa = 0 it is exactly the status quo's background. Only the background is
implemented. It answers the cosmology pack and nothing else; `cosmology/planck2018-primordial` is
declined (the parametrization says nothing about initial conditions).

## The fit, and what it shows

Four numbers are fitted: Omega_m, w0, wa, H0. The rule is the one every theory of the cosmology pack
follows (`evals/cosmology/fit_tools.py`): a joint fit to every counted cosmology eval the theory
answers, scored with the harness's chi2. **The counted cosmology cells of this theory are therefore in
sample**, exactly as the status quo's are; the uncounted evals are the out-of-sample checks. The script
is `derivations/fit_cosmology.py` and its output is `derivations/fit_cosmology.out`.

| | Omega_m | w0 | wa | H0 | chi2 (six counted evals) |
|---|---|---|---|---|---|
| Lambda-CDM (w0 = -1, wa = 0 held) | 0.2950 | -1 | 0 | 68.85 | 117.97 |
| constant w (wa = 0 held) | 0.2833 | -0.922 | 0 | 68.62 | 111.58 |
| w0, wa free | 0.2972 +- 0.0086 | -0.880 +- 0.041 | -0.41 +- 0.22 | 68.58 +- 0.44 | 109.95 |

Declared (rounded by the pack's rule): Omega_m = 0.297, w0 = -0.88, wa = -0.4, H0 = 68.55.

What is honest to say about this:

- The two extra numbers lower chi2 by 8.0. For two parameters that is a preference of a little over two
  standard deviations, in the direction DESI reports (w0 > -1, wa < 0), and weaker than the
  collaboration's own figure, which uses the full CMB likelihood and the full supernova likelihoods.
- Most of the gain comes from w0 alone (6.4 of the 8.0), and **it comes from the supernova evals**:
  `des-dovekie-nodes` 21.7 to 15.4, `pantheonplus-nodes` 31.1 to 27.1. `desi-dr2-bao` itself gets
  slightly worse (10.3 to 11.7), and the uncounted `desi-dr2-bao-absolute` gets worse (10.4 to 14.5).
  On this board the model does not shine on DESI BAO alone; it shines on the combination.
- The uncounted supernova evals, which are out of sample, move the same way: `des-sn5yr-nodes` 35.4 to
  25.6, `union3-nodes` 29.6 to 25.2. They are not independent of the fitted compilations (shared
  supernovae), so this is weak corroboration.
- The distance-ladder tension is untouched (chi2 24.5 against 23.8 for four degrees of freedom).
- The fitted w crosses -1 (w0 + wa = -1.28 at early times). A single minimally coupled scalar field
  cannot do that. The parametrization does not care; a physical model would.

## What fails

`cosmology/shoes-distance-ladder` is in TENSION (4.0 sigma), as for Lambda-CDM. Nothing else in the pack
fails, and nothing outside the pack is answered.

## References

- M. Chevallier and D. Polarski, Int. J. Mod. Phys. D 10, 213 (2001); E. V. Linder, Phys. Rev. Lett. 90,
  091301 (2003). Cited from memory.
- DESI Collaboration, DR2 results II, arXiv:2503.14738. Cited from memory for the reported preference;
  the data are those of `cosmology/desi-dr2-bao`.
