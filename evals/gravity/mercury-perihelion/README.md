# gravity/mercury-perihelion

**Question.** A small body moves on a bound orbit around an isolated spherical mass. Given the
semi-major axis, eccentricity and period of the orbit, by how much does the perihelion turn per
century, beyond the closed ellipse of the Newtonian two-body problem?

    advance_arcsec_per_century   (Julian century; positive in the direction of motion)

The central mass is not an input: Kepler's third law, GM = 4π²a³/P², supplies it, so there is no
redundant number and no constant of nature is needed except c.

**Why it is here.** It is the oldest quantitative failure of Newtonian gravity and the cheapest test
of the *second-order* part of a theory's static field: two metrics that agree on the Newtonian limit,
on light bending and on the redshift can differ here by a third. It separated the two static metrics
in the Asymmetric Metric-Tensor manuscripts on the first morning of this repository.

## What "observed" means, exactly

Nobody measures 43″ per century. Radar and spacecraft ranging give the positions of Mercury; an
ephemeris, a numerical model of the whole solar system with many fitted parameters, is
adjusted to them. The published result is not an angle but a statement about parameters of that
model.

The target used here is Will's Eq. (65) (arXiv:1403.7377, p.45),

    ω̇ = 42.98″/century × (2 + 2γ − β)/3     (+ a solar-quadrupole term, removed),

evaluated with the fitted values γ − 1 = (2.1 ± 2.3) × 10⁻⁵ (Cassini) and β − 1 = (−4.1 ± 7.8) × 10⁻⁵
(planetary ephemerides with MESSENGER ranging, γ held at the Cassini value):

| | ″ per century |
|---|---|
| printed coefficient (general relativity, first order, "standard orbital elements") | 42.98 |
| × fitted multiplier 1 + (2.8 ± 3.0) × 10⁻⁵ | **42.9812** |
| error: fitted multiplier | 0.0013 |
| error: rounding of the printed 42.98 | 0.0029 |
| error: solar J2 = (2.2 ± 0.1) × 10⁻⁷ (its 0.028″ were subtracted) | 0.0013 |
| **total** | **0.0034** |

What was subtracted from the raw motion of the perihelion, and with which theory, is listed under
`theory_laden` in [eval.yaml](eval.yaml). In short: the planets (Newtonian N-body), the reference frame
(quasars), the Sun's oblateness (helioseismology), all inside a model whose equations of motion are the
first post-Newtonian ones of general relativity.

**The caveat that matters.** Fienga and Minazzoli (arXiv:2303.01821, Sec. 5.2–5.4) argue that numbers of
this kind must not be compared directly with the prediction of another theory: an ephemeris rebuilt in
that theory would have different masses and initial conditions, and only the residuals of two complete
ephemerides can be compared. They are right, and this eval does what they discourage. It is safe at the
level at which the wrong theories here fail (arcseconds: no refit of planetary masses absorbs a secular
14″ per century in one planet, and the solar J2 that could mimic it would have to be 500 times the
helioseismic value and would then spoil Venus, Earth and Mars, whose quadrupole terms scale differently).
It is not safe at the level of the quoted 0.003″: a theory that lands within a few sigma of the target
has not been excluded by this eval, and one that lands within 0.1″ should be checked by someone who can
rerun an ephemeris.

## Inputs

| input | value | source |
|---|---|---|
| `semi_major_axis_m` | 0.3870983 au | mean of the osculating elements over J2000 ± 25 yr, `erfa.plan94` (Simon et al. 1994) |
| `eccentricity` | 0.205632 | same |
| `orbital_period_s` | 87.96913 d | Kepler's third law for that semi-major axis (a fit to the longitude gives 87.96915 d) |

No paper on this machine prints Mercury's elements, hence the detour through ERFA
([data/gravity-tests/make_orbital_elements.py](../../../data/gravity-tests/make_orbital_elements.py)).
General relativity evaluated on these elements gives 42.9807, inside the rounding of the printed 42.98.

Five orbits that do not exist (a from 0.01 to 2.5 au, e up to 0.9) are asked and not scored: a theory
answers them, a table cannot.

## Scores (2026-12-15)

| theory | answer (″/century) | verdict | why |
|---|---|---|---|
| newton | 0 | FAIL | closed ellipses |
| nordstrom | −7.1634 | FAIL | −1/6 of Einstein: the scalar theory's second-order term has the wrong sign and size |
| asymmetric-tensor-isotropic | 57.3076 | FAIL (+14.3″), implied | Cartesian matrix of the Preprint's Sec. 3.1 and of Lean: 4/3 of Einstein (PPN β = 0) |
| asymmetric-tensor | 42.9807 | PASS (−0.15σ), implied | the line element printed in four of the author's five documents is the Schwarzschild metric |
| status-quo | 42.9807 | PASS (−0.15σ) | Schwarzschild geodesic, no adjustable number |

**The two Asymmetric Tensor numbers are not the author's.** 57.3″ for the isotropic matrix and 42.98″
for the areal line element are both consequences drawn in this repository. The manuscripts print the
static metric in two inequivalent forms, and state that bodies follow its geodesics; they print no
perihelion advance and make no post-Newtonian statement. Both cells are flagged `implied` on the scoreboard.
The failure of the variant is a failure of one reading of the metric, not of a printed prediction.

Every metric theory's number is the exact apsidal angle of a bound geodesic, computed by
[sdk/python/pe_geodesics.py](../../../sdk/python/pe_geodesics.py) from the theory's metric; the theories
differ by three lines. Jitter exponents are the physics: d ln(advance)/d ln a = +2, d ln P = −3.

## Known weaknesses

- One planet, one number. Table 10 of Fienga and Minazzoli gives 1σ uncertainties of "supplementary
  advances" for Venus to Saturn, but no central values; no file on this machine gives the observed
  advance of any other body with an uncertainty, so none is included.
- The central value of the target is the general-relativistic coefficient times a fitted multiplier
  consistent with 1. The eval therefore cannot show general relativity to be wrong by more than the
  multiplier allows; it can show other theories to be wrong. That is the state of the data, not a choice.
- The typed numbers have been checked by machine against the PDF
  (`python3 evals/gravity/check_typed_numbers.py`) by the context that typed them, not yet by a second reader.
