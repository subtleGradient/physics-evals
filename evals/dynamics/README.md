# Dynamics pack: gravity that moves

The gravity pack asks what the static field of one body does to orbits, light
and clocks. This pack asks everything a static field cannot answer: how fast
gravity travels, how a binary loses energy, whether gravitational energy falls
like other energy, whether the constant of gravitation is constant, whether
gravity has a rest frame, and whether anything is left of a modification of
gravity where gravity is strong. These are the tests that remove theories in
which gravity is a medium with a state of rest, a scalar field, or Newton's
law with a patch.

    ./pe selftest -e 'dynamics/*'
    ./pe run -e 'dynamics/*' -t status-quo -t newton -t nordstrom -t einstein-aether -t einstein-aether-2008 -t brans-dicke -t mond-simple-mu -t dark-matter-emulator -t asymmetric-tensor
    python3 -m unittest discover -s evals/dynamics/tests        # 25 tests, half a minute
    python3 evals/dynamics/check_typed_numbers.py               # 68 typed entries against the PDFs
    python3 evals/dynamics/score_table.py --answers             # the tables below

## The evals

| eval | observable | cases / points | data | kills |
|---|---|---|---|---|
| [gw170817-speed](gw170817-speed/) | `gw.speed` | 1 / 1 | arrival lag of GRB 170817A after GW170817 (arXiv:1710.05834) | instantaneous action; any medium whose tensor-wave speed is not tied to the light cone |
| [gw170817-shapiro-delay](gw170817-shapiro-delay/) | `gw.potential_delay` | 1 / 1 (not counted) | the same lag, read as a difference of Shapiro delays in the Milky Way's halo (Sec. 4.3 of the same paper) | theories that remove dark matter by letting light, and not gravitational waves, feel an enhanced potential |
| [binary-pulsar-orbital-decay](binary-pulsar-orbital-decay/) | `binary.orbital_decay` | 2 / 2 | PSR B1913+16 (arXiv:1606.02744), PSR J0737−3039A (arXiv:2112.06795) | no radiation; scalar radiation; dipole radiation |
| [double-pulsar-post-keplerian](double-pulsar-post-keplerian/) | `binary.post_keplerian` | 3 / 3 | PSR J0737−3039A/B, Table IV of arXiv:2112.06795 | no periastron advance; retreat; no propagation delay |
| [solar-system-extra-acceleration](solar-system-extra-acceleration/) | `orbit.anomalous_acceleration` | 6 / 6 (+2 unscored) | bounds on supplementary perihelion advances, Table 10 of arXiv:2303.01821 | modified-gravity laws that approach Newton slowly |
| [llr-nordtvedt](llr-nordtvedt/) | `freefall.self_gravity` | 1 / 1 | lunar laser ranging (arXiv:gr-qc/0411113) | scalar-tensor theories with small ω |
| [g-dot](g-dot/) | `gravity.constant_drift` | 2 / 2 | lunar laser ranging (arXiv:2012.12032), Mars ranging (Table 5 of arXiv:1403.7377) | G tied to the expansion |
| [preferred-frame-gravity](preferred-frame-gravity/) | `gravity.preferred_frame` | 5 / 5 | limits on α₁, α₂, ξ (Table 4 of arXiv:1403.7377; arXiv:0801.1547) | a gravitational rest frame at couplings above 10⁻⁹ to 10⁻⁴ |
| [saturn-external-field-quadrupole](saturn-external-field-quadrupole/) | `orbit.external_field_quadrupole` | 1 / 1 | Cassini's bound on a quadrupole of the Sun's field along the direction of the Galactic centre (Hees et al. 2014, as quoted in arXiv:1510.01369, Eq. 13; the primary paper is not on this machine) | a modified law in which the Galaxy's field reaches inside the solar system (MOND's external-field effect with the interpolating function of the radial acceleration relation) |
| [pulsar-white-dwarf-orbital-decay](pulsar-white-dwarf-orbital-decay/) | `binary.orbital_decay_from_masses` | 3 / 3 | PSR J1738+0333, J0348+0432, J1012+5307 (Table 1 of arXiv:2104.04596; arXiv:1403.7377 pp. 71–73) | no radiation; dipole radiation between a neutron star and a white dwarf (scalar-tensor theories with small ω) |
| [gw-graviton-mass](gw-graviton-mass/) | `gw.dispersion_amplitude` | 1 / 1 (+7 unscored powers) | the mass term of the dispersion of gravitational waves from 43 mergers (Table VII of arXiv:2112.06861) | a graviton heavier than the bound; no row on the board fails it, and its author says it does not discriminate |
| [gw250114-ringdown](gw250114-ringdown/) | `gw.ringdown_fundamental_mode` | 1 / 2 | frequency and damping time of the 220 mode of GW250114 (arXiv:2509.08099; masses from arXiv:2509.08054, Table I) | no black hole (no horizon, no Kerr spectrum); extra ringing fields; corrections to the Kerr spectrum above 2 % |

Twenty numbers in seven counted evals, and one eval that re-reads a number
already counted; the Saturn eval, added in session 3 by pk-decisive, is an eighth counted eval with one number,
typed into `data/cassini-quadrupole/` (see [docs/session3/pk-decisive.md](../../docs/session3/pk-decisive.md)). The last two rows of the table, added in session 3 by pk-gravity2b
(typed into `data/pulsar-white-dwarf/` and `data/lvk-gwtc3-dispersion/`; see [docs/session3/pk-gravity2b.md](../../docs/session3/pk-gravity2b.md)),
are counted as well: ten counted evals with 25 numbers in all (recounted from the case lists on 2026-12-15). The table of scores below predates these three. Every one was typed from a paper on this machine into
`data/gravity-tests/` (by the gravity pack) or `data/dynamics-tests/` (by this
pack), with its page, and is checked against the PDF by a script. Observable
signatures are in [OBSERVABLES.md](OBSERVABLES.md).

## Scores

Verdict, closeness and χ² per degree of freedom of the reference theories, with
probes (`score_table.py`; the answers case by case are in `score_table.out`; a dash means
the theory does not implement the observable):

| theory | gw170817-speed | gw170817-shapiro-delay | binary-pulsar-orbital-decay | double-pulsar-post-keplerian | solar-system-extra-acceleration | llr-nordtvedt | g-dot | preferred-frame-gravity |
|---|---|---|---|---|---|---|---|---|
| status-quo | PASS 100%, χ²/dof 1.27 [insensitive] | PASS 99%, χ²/dof 1.27 [insensitive] | PASS 99%, χ²/dof 0.698 | PASS 100%, χ²/dof 0.163 | PASS 100%, χ²/dof 4.84e-20 | PASS 100%, χ²/dof 1 | PASS 100%, χ²/dof 0.138 [insensitive] | PASS 100%, χ²/dof 0 |
| einstein-aether | PASS 100%, χ²/dof 1.27 [insensitive] | PASS 99%, χ²/dof 1.27 [insensitive] | PASS 99%, χ²/dof 0.698 | PASS 100%, χ²/dof 0.163 | PASS 100%, χ²/dof 0 [insensitive] | PASS 100%, χ²/dof 1 | PASS 100%, χ²/dof 0.138 [insensitive] | PASS 100%, χ²/dof 0.0101 [asserted-null] |
| einstein-aether-2008 | FAIL 13%, χ²/dof 2.16e+25 [insensitive] | abstains | PASS 99%, χ²/dof 0.698 | PASS 100%, χ²/dof 0.163 | PASS 100%, χ²/dof 0 [insensitive] | PASS 100%, χ²/dof 1 | PASS 100%, χ²/dof 0.138 [insensitive] | PASS 100%, χ²/dof 6.12e-17 [asserted-null] |
| brans-dicke | PASS 100%, χ²/dof 1.27 [insensitive] | PASS 99%, χ²/dof 1.27 [insensitive] | abstains | abstains | PASS 100%, χ²/dof 0 [insensitive] | FAIL 16%, χ²/dof 1e+05 | FAIL 24%, χ²/dof 8.42e+05 | PASS 100%, χ²/dof 0 |
| nordstrom | PASS 100%, χ²/dof 1.27 [insensitive] | PASS 99%, χ²/dof 1.27 [insensitive] | FAIL 7% (1/2), χ²/dof 1.73e+08 | FAIL 50%, χ²/dof 4.28e+05 | PASS 100%, χ²/dof 0 [insensitive] | PASS 100%, χ²/dof 1 | PASS 100%, χ²/dof 0.138 [insensitive] | PASS 100%, χ²/dof 0 |
| newton | FAIL -3%, χ²/dof 8.59e+29 [insensitive] | FAIL 3%, χ²/dof 5.62e+12 | FAIL 9%, χ²/dof 1.25e+08 [insensitive] | FAIL 18%, χ²/dof 2.12e+06 [insensitive] | PASS 100%, χ²/dof 0 [insensitive] | PASS 100%, χ²/dof 1 [asserted-null] | PASS 100%, χ²/dof 0.138 [insensitive] | PARTIAL 48% (2/5), χ²/dof 0 [insensitive] |
| mond-simple-mu | — | — | — | — | FAIL 13%, χ²/dof 8.88e+07 | — | — | — |
| dark-matter-emulator | — | FAIL -1%, χ²/dof 2.11e+13 | — | — | — | — | — | — |
| asymmetric-tensor | PASS 100%, χ²/dof 1.27 [insensitive] | abstains | abstains | abstains | PASS 100%, χ²/dof 0 [insensitive] | abstains | abstains | abstains |

Reading the table:

- **General relativity passes all eight**, with the truncation of its
  leading-order binary-pulsar calculation stated as its own uncertainty.
- **Newton** fails wherever something has to propagate or radiate.
- **Nordström's scalar theory**, which passes the wave speed, the Nordtvedt
  test and the preferred-frame test, fails the binary pulsars on three counts:
  one sixth of the radiated power, a retreating periastron, no Shapiro delay.
  The radiation result is derived in `theories/nordstrom/modules/dynamics.py`
  and applies to any theory whose gravitational waves are a scalar
  compressional disturbance sourced by mass density.
- **Einstein-aether**, a covariant theory with a dynamical rest frame, survives
  only where its four couplings are below 10⁻⁸ or tuned; at the couplings its
  2008 status report called viable, the wave-speed eval alone kills it.
- **Brans–Dicke** at ω = 5 fails the Nordtvedt and G-dot evals here (and four
  evals of the gravity pack).
- **mond-simple-mu** shows what the planets do to an interpolating function
  that approaches Newton as a₀/g.
- **dark-matter-emulator** (light on the enhanced potential, gravitational
  waves on the visible matter's) is the class that GW170817 removed through
  the Shapiro delay: the wave would have arrived five months early.
- **asymmetric-tensor** is implemented from its manuscripts only: they state
  the wave speed and Newtonian motion above a₀ (two passes) and are silent on
  the other six (abstentions, each with the lines that were searched and, for
  radiation and for the Shapiro delay, the statement that would decide it).

## Choices a reader should know about

Each eval's `theory_laden` list has the detail. The choices that move numbers:

1. **GW170817**: the published bound is an interval resting on an assumed
   emission lag of 0–10 s. It is scored as a Gaussian with the mean and
   standard deviation of a flat distribution over that interval, so that equal
   speeds sit at −1.1 σ.
2. **Binary pulsars**: the targets are the authors' intrinsic period
   derivatives, after their kinematic (Shklovskii and Galactic) corrections and,
   for the double pulsar, their mass-loss correction. The uncertainties of the
   inputs are moved to the data side with the response of general relativity.
   In the Kepler-only eval the mass ratio (10⁻³) dominates and is shared by the
   three cases, which are nevertheless scored as independent.
3. **Planets**: no source gives a bound on an acceleration. Bounds on extra
   perihelion rotation (the column obtained with imposed rotations, which is
   centred on zero by construction) are converted assuming an acceleration
   uniform over the orbit. The authors of the table discourage the use of such
   numbers closer than orders of magnitude, and the eval repeats that.
4. **Nordtvedt**: the target is the authors' combination of a ranging result
   with a laboratory composition test.
5. **Preferred frame and location**: the sources give limits without central
   values or confidence levels; each limit is used as one standard deviation
   around zero. The outputs are PPN coefficients, a framework rather than an
   observable, because that is the only form in which these bounds exist here.
6. **Null handles** follow the Lorentz pack. On the α₂ cases the expected
   response, α₂ = 1/r² − 1 for a gravitational field with limiting speed rc, is
   derived in that eval's README from the boosted static potential.

## Not in the pack

- **Inspiral, ringdown and residual tests from the LVK release**
  (`Uploads/33_lvk-tests-of-gr-polarization`: FTI/TIGER posteriors of
  post-Newtonian phasing deviations, residual signal-to-noise ratios,
  quasi-normal-mode filters). The data are good. No theory on the board other
  than general relativity can compute a post-Newtonian phasing coefficient or a
  ringdown spectrum, so the eval would have one answer and could rank nothing.
  The −1PN (dipole) coefficient would become a real test once a scalar-tensor
  theory with neutron-star sensitivities is implemented.
- **The external-field quadrupole of modified-inertia theories**
  (Q₂ = (3 ± 3)×10⁻²⁷ s⁻² from Cassini ranging, quoted in arXiv:2303.01821):
  the only fully refitted outer-solar-system bound on this machine, waiting for
  a theory that computes its own Q₂.
- **Čerenkov and nucleosynthesis constraints on Einstein-aether** (wave speeds
  not below c; G in the Friedmann equation): stated in its README, not evals.
- **Strong-field versions of the equivalence principle** (the pulsar in a
  triple system, wide binary pulsars): the numbers are not on this machine.
