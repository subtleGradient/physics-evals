# particle/neutrino-oscillations

**Question.** There are three neutrinos. Given nothing else, what are the two differences of their squared
masses and the three mixing angles? Five cases, one number each: Δm²21, |Δm²3ℓ|, sin²θ12, sin²θ23, sin²θ13.

**Data.** NuFIT 6.0 (Esteban et al., arXiv:2410.05380v2), Table 1 on printed page 6, normal ordering, the
variant "IC24 with SK atmospheric data". The numbers are typed in `data/nufit-6.0/table1.yaml` (both variants),
with the re-reading recipe in `data/nufit-6.0/PROVENANCE.md`. The other numbers of the paper are in figures
and are not used.

| case | best fit | sigma used (3σ range / 6) | printed ±1σ |
|---|---|---|---|
| Δm²21 | 7.49e-5 eV² | 0.188e-5 | +0.19 −0.19 |
| \|Δm²31\| | 2.513e-3 eV² | 0.021e-3 | +0.021 −0.019 |
| sin²θ12 | 0.308 | 0.0117 | +0.012 −0.011 |
| sin²θ23 | 0.470 | 0.0250 | +0.017 −0.013 |
| sin²θ13 | 0.02215 | 0.00060 | +0.00056 −0.00058 |

## Decided before any theory was run

1. **Which variant.** "IC24 with SK atmospheric data": it uses more data, and normal ordering is its best fit.
   The other variant ("IC19 without SK atmospheric data") differs mainly in the octant of θ23 (0.561 instead of 0.470).
2. **Error model.** The target is the best-fit point and sigma is one sixth of the printed 3σ range, for all
   five. This is an invented rule. It changes four of the errors by less than 8 percent. It widens the error
   of sin²θ23 from about 0.015 to 0.025, because the fit has a second minimum in the other octant and the
   printed 1σ interval does not describe that. It is still a Gaussian around one octant and is too severe on
   the other. No correlations are used; none are printed.
3. **A theory with no mixing.** If all three masses are equal (zero), mixing angles are not defined: no
   experiment could see a rotation among degenerate states. Such a theory answers the two splittings with
   zero and leaves the three angle cases unanswered with that reason. It is then scored on two cases out of five.
   It is not given credit or blame for angles.
4. **A theory with angles and no masses** answers the three angle cases and leaves the splittings unanswered.
5. **Zero on a logarithmic scale.** The prior for a splitting is logarithmic from 1e-12 to 100 eV². An
   answer of exactly zero is placed off the bottom of that scale (the harness's rule for a logarithmic
   prior): it fails, with a closeness at or below zero.

## What is theory-laden

Everything: see `theory_laden` in `eval.yaml`. The five numbers are fitted parameters of the three-neutrino
model with standard interactions, not direct measurements. A theory that explains flavour change differently
cannot be tested with this eval; it would need the event spectra.

## What the status quo scores, and why

Out of scope. In the three-neutrino extension of the Standard Model the masses and mixings are inputs. The
status-quo theory declares the observable and leaves every case unanswered with that reason
(`theories/status-quo/modules/neutrino.py`).

Two theories were added with the eval: `sm-massless-neutrinos` (the Standard Model as written before 1998;
it must fail the splittings) and `tribimaximal-mixing` (Harrison, Perkins and Scott 2002; fixed angles, no
splittings; θ13 = 0 must fail).

## Known weaknesses

- Five numbers from one table, no holdout. Nothing can be fitted to them honestly; a theory with a free
  parameter per number would simply restate them.
- **The eval cannot be probed.** There is no continuous input to jitter. One off-grid question (inverted
  ordering) is asked and not scored. A five-number table in a theory's source is detected only by the
  answer scan (`./pe scan`) and by reading the source.
- **What the scan said (2026-12-15, after the first runs).** Of the five scored numbers, the lookup fixture
  is reported for two (0.002513 and 0.02215); no other theory on the board carries any. The scan compares
  only literals and parameter values of four or more significant digits, and three of the five targets
  (7.49e-5, 0.308, 0.470) have three. A theory that typed those three as three-digit literals would not be
  reported. Reading the source is the only guard for them.
- The builder knew the measured values and the outcome for each of the three theories in outline.
- The normal ordering is assumed, not established.
- The Gaussian for sin²θ23 is a poor stand-in for a two-humped likelihood (see point 2).
