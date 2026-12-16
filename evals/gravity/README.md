# evals/gravity — the static field of one body, from the weak field to the horizon

Six questions that every theory of gravity is asked first, each put in a form that does not presuppose
the answer: *given these inputs, what is measured?*

| eval | observable | data | cases |
|---|---|---|---|
| [mercury-perihelion](mercury-perihelion/README.md) | `orbit.perihelion_advance` | planetary ephemerides with MESSENGER, via Will (2014) | 1 (+5 off-grid) |
| [solar-light-deflection](solar-light-deflection/README.md) | `light.deflection` | global VLBI 2009, VLBA 2005 | 2 (+6) |
| [cassini-shapiro-delay](cassini-shapiro-delay/README.md) | `light.shapiro_delay` | Cassini conjunction 2002 | 1 (+4) |
| [gravitational-redshift](gravitational-redshift/README.md) | `clock.gravitational_redshift` | Galileo GSAT-0201/0202 (two analyses), Gravity Probe A | 3 (+4) |
| [gyroscope-precession](gyroscope-precession/README.md) | `gyro.precession` | Gravity Probe B (geodetic, frame dragging), lunar laser ranging (de Sitter) | 3 |
| [black-hole-shadows](black-hole-shadows/README.md) | `bh.shadow_diameter` | Event Horizon Telescope: Sgr A*, M87* | 2 (+3) |
| [short-range-inverse-square](short-range-inverse-square/README.md) | `gravity.yukawa_strength` | Eöt-Wash torsion balances: Kapner et al. 2006 (arXiv:hep-ph/0611184, p.4), Lee et al. 2020 (arXiv:2002.11761, p.5) | 2 |

The seventh eval, short-range-inverse-square, was added in session 3 by pk-gravity2b
([docs/session3/pk-gravity2b.md](../../docs/session3/pk-gravity2b.md)); the "six questions" above and the
standings below were written before it and do not include it.

Everything that is not the static field of one body (gravitational waves, binary pulsars, lunar laser
ranging of the equivalence principle, anomalous accelerations) is in `evals/dynamics/`.

## Standings (2026-12-15)

| | perihelion | deflection | Shapiro | redshift | gyroscopes | shadows |
|---|---|---|---|---|---|---|
| newton | FAIL (0) | FAIL (½) | FAIL (−½) | FAIL (0) | FAIL (0, 0) | abstains |
| nordstrom | FAIL (−⅙) | FAIL (0) | FAIL (0) | PASS | FAIL (−⅓, 0) | abstains |
| asymmetric-tensor (the printed line element) | PASS* | PASS | PASS* | PASS | PARTIAL* (abstains on frame dragging) | PASS* |
| asymmetric-tensor-isotropic (the Preprint's Cartesian matrix) | **FAIL* (4⁄3)** | PASS | PASS* | PASS | PARTIAL* (abstains on frame dragging) | **FAIL* (+54%, 5.6σ)** |
| status-quo (general relativity) | PASS | PASS | PASS | PASS | PASS | PASS |

Numbers in brackets are the theory's answer in units of general relativity's. An asterisk marks an
answer that the theory's author never printed and that was worked out here from the metric he did print
(flag `implied`): a failure there is a failure of our inference from one reading of the manuscripts.
Post-Newtonian parameters read off the four metrics by `pe_gravity.post_newtonian_parameters`:
Schwarzschild and the areal line element (γ, β) = (1, 1); isotropic matrix (1, 0); Nordström (−1, ½).

`python3 evals/gravity/show_answers.py` prints every theory's answer to every case next to the measurement.

## How a theory enters

A theory that gives the field outside a spherical body as a metric

    ds² = −A(r) c² dt² + B(r) dr² + C(r) dΩ²

writes one function and is done:

```python
from pe_geodesics import StaticMetric
from pe_gravity import register

def metric(gm, c):
    rs = 2 * gm / c**2
    return StaticMetric(lambda r: 1 - rs / r, lambda r: 1 / (1 - rs / r), lambda r: r * r)

register(metric)            # all six observables; switches: matter, light, clocks, gyros, frame_dragging
```

[sdk/python/pe_geodesics.py](../../sdk/python/pe_geodesics.py) computes the exact geodesics (no
post-Newtonian expansion, 50-digit arithmetic, quadratures converged to 10⁻¹² of the relativistic effect);
[sdk/python/pe_gravity.py](../../sdk/python/pe_gravity.py) holds the unit conventions of these evals. Neither
knows which theory it is serving. The five theories above differ by three to ten lines each
(`theories/*/modules/gravity.py`). A theory that is not a metric theory answers the observables directly,
as `theories/newton` does.

    python3 -m unittest discover -s evals/gravity/tests      # 29 tests against Schwarzschild closed forms

## Conventions

Inputs are coordinate-free: masses as GM, positions as **areal radii**, light rays by impact parameter
or by apparent angle, times on a distant static clock. See [OBSERVABLES.md](OBSERVABLES.md). The
convention matters in exactly one eval, the Shapiro delay, where it is discussed at length.

## What these evals can and cannot show

Read this before quoting a sigma from the table.

1. **Most targets are general relativity's first-order formula times a fitted multiplier.** Modern
   solar-system tests are published as (1+γ)/2, 1+α, K_gp, β − 1: parameters of a model that is general
   relativity plus a deviation. Turning them back into "the measured angle" needs the formula they
   multiply ([_shared.py](_shared.py) collects them, with sources). Consequently these evals can show a
   theory wrong by much more than the error; they cannot show general relativity wrong, and a theory
   that lands within a few sigma has not been tested to the precision quoted. The exceptions, which are
   direct measurements: the two Gravity Probe B rates and the Sgr A* shadow diameter.
2. **The reductions assumed general relativity elsewhere.** Planetary masses and orbits, spacecraft
   trajectories, the solar-geodetic correction of Gravity Probe B, the simulations that calibrate the
   shadow. Each eval lists these under `theory_laden`. The authors of the ephemeris review used here say
   explicitly that a supplementary perihelion advance must not be compared with another theory's
   prediction without rebuilding the ephemeris; we quote them and do it anyway, for theories that miss
   by arcseconds.
3. **Some inputs are ours.** Mercury's orbital elements come from the analytic ephemeris in ERFA (no
   paper here prints them). The Gravity Probe B orbit radius and the Earth's angular momentum are
   recovered from the team's own predictions. The geometries at which the light-deflection and
   time-delay multipliers are turned into numbers are chosen by us. Each is stated where it is used.
4. **Numbers typed from papers** are in [data/gravity-tests/](../../data/gravity-tests/PROVENANCE.md) with
   page references; `python3 evals/gravity/check_typed_numbers.py` finds 86 of 86 on the stated pages of
   the PDFs. The same context typed and checked them; a second reader has not.

## Files

    _shared.py                 data loading, constants, the first-order reduction formulas
    OBSERVABLES.md             registry rows and conventions
    check_typed_numbers.py     typed YAML against the PDFs
    show_answers.py            answers of every theory, case by case
    tests/                     unit tests of sdk/python/pe_geodesics.py and pe_gravity.py
