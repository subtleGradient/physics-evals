# evals/mechanics — classical mechanics and laboratory gravity

The physics of Newton's era asked of every theory: forces between masses on a bench, the constant of
gravitation, and (as they are added) pendulums, orbits and collisions. The working theory is Newton's
mechanics with his law of gravitation, which the status quo contains as the slow, weak-field limit of
general relativity. A theory of everything is asked the same questions and is drawn as out of scope where
it has no answer.

Two helpers add evals here (the classic experiments, and the experiments of the history books). Each eval
has one row in the table below; add rows at the end.

| eval | observable | data | cases | counted |
|---|---|---|---|---|
| [newtonian-constant](newtonian-constant/README.md) | `gravity.constant_measured` | seventeen measurements of G, 1980 to 2013 (Table II of arXiv:1505.01774) | 1 (17 values, common level free) | no: the measurements disagree among themselves beyond their errors, so a FAIL is about the experiments; shown as an open experimental problem |
| [hist-kepler-third-law](hist-kepler-third-law/README.md) | `orbit.distances_from_periods` | the tables of Newton's *Principia*, Book III: planets (Kepler, Boulliau), satellites of Jupiter (four observers) and of Saturn (Cassini) | 3 systems, 15 distances, one free scale each | yes; errors from the printed replicates; the answer was known (cells `selected`) |
| [hist-jupiter-oblateness](hist-jupiter-oblateness/README.md) | `planet.flattening_from_rotation` | *Principia* Book III, Prop. XIX: Pound's micrometer measurements of Jupiter's two diameters on four nights of 1719, against the rotation and the outermost satellite | 1 | yes; errors from the printed replicates (7.8 %); the answer was known (cells `selected`) |
| [hist-moon-test](hist-moon-test/README.md) | `gravity.surface_fall_from_orbit` | Newton's Moon test, *Principia* Book III, Prop. IV: five astronomers' lunar distances, the month, the French degree, Huygens's seconds pendulum | 1 | yes; good to 3 % only; the answer was known (cells `selected`) |
| [cavendish-1798](cavendish-1798/README.md) | `gravity.earth_mean_density` | Cavendish 1798, table of results p.520 (29 determinations, two wires) | 2 | no: the error is ours and the status quo's verdict flips when it is halved |
| [boys-1895](boys-1895/README.md) | `gravity.earth_mean_density` | Boys 1895: adopted density 5.5270 with his own statement of error | 1 | no: his G is 0.25 % below today's, seven of his outside errors; a record of an experiment's error budget |
| [hist-pendulum-collisions](hist-pendulum-collisions/README.md) | `collision.motion_after` | Newton's pendulum trials on impact (*Principia*, Scholium to the Laws of Motion): three worked examples in parts of motion | 3 | no: round examples, and the error is his one stated bound (3 inches) turned into a standard deviation by our rule; the second trial separates the signed sum of motions from Descartes' unsigned one |
| [pipe-friction-oregon](pipe-friction-oregon/README.md) | `pipe.friction_factor` | the Oregon smooth-pipe measurements, Re = 11 to 10^6, as shipped in the Python package fluids (not checked against the paper) | 3 (laminar 32 points, intermittent 7, turbulent 20) | no: no published errors on this machine, error model ours (point-to-point scatter); the laminar numbers sit above 64/Re by a smooth offset the error cannot see |

The observables and their fields are in [OBSERVABLES.md](OBSERVABLES.md). Numbers typed or copied from
papers are in `data/classic-experiments/`, each with the string as printed, and are checked against the
sources by `python3 data/classic-experiments/check_typed_numbers.py`.

## Standings of the classic-experiment evals (2026-12-15, all theories, with probes)

| eval | status-quo | other rows |
|---|---|---|
| newtonian-constant (not counted) | FAIL, χ² 335 for 16: the seventeen measurements disagree among themselves | none answers |
| cavendish-1798 (not counted) | PASS, 1.4 σ (5.52 predicted; 5.48 ± 0.04 and 5.31 ± 0.12 measured); FAIL if the errors, which are ours, are halved | none answers |
| boys-1895 (not counted) | FAIL, 6.9 σ with Boys's own outside error (5.513 predicted, 5.5270 measured) | none answers |

The three evals are one observation seen three ways: G measured on a bench agrees with the G that holds
the Earth together to a quarter of a per cent, and the experimenters' errors, then and now, are smaller
than their disagreements. None of the three is counted.

## Who is favoured by this pack existing

Newtonian mechanics, and therefore the status quo and every theory that reduces to it. The pack is made of
the experiments that established it. The eval that fails it here, the scatter of the measurements of G,
fails every theory alike.

## Known weaknesses of the pack

- See each eval's README. Entries below are added by the eval's author.
- `hist-kepler-third-law` and `hist-moon-test` are the comparisons Newton printed himself, with the astronomers he chose; their errors are built from the replicates he prints and are generous. They show which theories of 1687 join the sky to the ground (the Cartesian vortex fails the first and has no answer to the second); they do not test Newton at modern precision.
- `hist-pendulum-collisions` tests only the bookkeeping of motion in three round examples; it exists so that rigid-body engines have a measured question to answer by simulation, and so that a rule of impact without signs can fail. Not counted.
- `hist-jupiter-oblateness` (second pass) leaves the planet's interior to the theory, and the data accept any
  coefficient from 0.53 to 0.85 where theories of a fluid planet can say 0.50 to 1.25: a row that picks a
  density law is choosing with the answer in view. The status quo's cell is `postulated` (polytrope of index
  1) and `selected`. The bias of the seventeenth-century satellite distances (a fifth in every prediction) is
  larger than the error; the eval's README carries the verdicts with the modern distance.

## Found in the second pass and not built

- **The seconds pendulum at different latitudes** (*Principia*, Book III, Prop. XX). The text prints
  Newton's computed table and these observations of the shortening against Paris (3 feet 8 5/9 lines): Richer
  at Cayenne, 1¼ line; Varin and des Hayes at Goree, 2 lines, and at Guadeloupe and Martinico, 3 feet 6½
  lines; des Hayes at Cayenne and Granada "a small matter less than" 6½, at St Christophers 6¾, at St Domingo
  7 lines; Feuillé at Puerto Bello 5 7/12 ("the observation was faulty") and at Martinico 5 10/12; Couplet at
  Lisbon 2½ and at Paraiba 3⅔ lines shorter ("so gross, that we cannot confide in them"); with the latitudes.
  Reduced to the equator these run from 1.3 to 3.1 lines where a uniform Earth gives 1.09 (Newton's number),
  and, from memory and unchecked, the real Earth about 1.3. Newton trusts only Richer, whose value has no
  printed replicates; the others disagree among themselves by more than the effect that separates the
  theories, and Newton suspects the heat of the torrid zone. A counted eval would need a rule for which
  observers to keep, chosen with the answers in view; and, as with Jupiter, the Earth's interior would be the
  theory's to postulate. Not built.
- **The degrees of the meridian** (Prop. XIX: Norwood 57300, Picart 57060, Cassini 57061 toises) are three
  measurements of one arc at nearly one latitude and decide nothing about the figure.
- **The tides** (Props. XXXVI-XXXVII) are argued from two harbours with Newton's own adjustment of the
  Moon's force; no table of replicates.
- `pipe-friction-oregon` is the one fluid-dynamics eval and rests on numbers copied from a software package. It is here for one sentence: no row computes turbulent friction from first principles. Not counted.
