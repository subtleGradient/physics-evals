# mechanics/hist-pendulum-collisions

**Not counted** (`counts: false`): shown on the board, not summed into any total. The targets are worked
examples in round numbers and the error is a rule of ours applied to one sentence of the source.

**What is asked.** Two bodies hung as pendulums meet directly at the bottom of their swings. The quantity
of motion (mass times speed) of each before they meet is given, with its sign, and so is the motion of the
first body after they part. What is the motion of the second body after they part?

    motion_b_after, in the same parts of motion as the inputs

**Data.** The Scholium that follows the Laws of Motion in Newton's *Principia*. With pendulums of ten feet,
"in unequal as well as equal bodies", falling through 8, 12 or 16 feet, he "found always, without an error
of 3 inches, that when the bodies concurred together directly, equal changes towards the contrary parts
were produced in their motions", and he gives three examples, which are the three cases:

| case | A before | B before | A after | B after (target) |
|---|---|---|---|---|
| b-at-rest | 9 | 0 | 2 | 7 |
| contrary-motions | 12 | -6 | -2 | 8 |
| same-way | 14 | 5 | 5 | 14 |

Typed in `data/hist-principia-collisions/scholium.yaml` with the strings as printed (three numbers are
printed as words), checked against the HTML of the book by the checker of that directory.

**Era.** Newton. The rules of impact were the first conservation law to be settled by experiment: Descartes
had conserved the quantity of motion without regard to its direction; Wren, Wallis and Huygens (1668-69)
and then Newton's pendulums settled that the direction counts.

## Error model (written before any theory or engine was run)

Newton prints one number for his accuracy, a bound: 3 inches (restated a few lines on as "an inch or two").

1. The bound is taken as one standard deviation of the measure of a motion.
2. It is referred to the smallest descent he names, 8 feet, and that descent is taken to be the largest
   motion of the trial: sigma = (3/96) x the largest of the two motions before.
3. The examples are in whole parts; the rounding, 1/sqrt(12) of a part, is added in quadrature.

That gives 0.40, 0.47 and 0.52 parts for the three cases (3 to 6 per cent of the targets). Points 1 and 2
both err on the side of a large error: read as a maximum on a 16-foot descent the bound would be four or
more times tighter. Nothing was tuned after a run.

## What the cases can tell apart

- **Conservation of the signed sum** (Newton's third law): 7, 8, 14. Exact in all three.
- **Conservation of the sum without signs** (Descartes' quantity of motion): 7, 16, 14. It agrees in the
  first and third trials, where nothing reverses, and is wrong by 8 parts, seventeen standard deviations,
  in the second. The second trial is the one that carries the eval.
- A theory or an engine that loses motion in flight or at impact shows up in all three.

The question gives no masses and no elasticity, because Newton gives none for his examples. A theory needs
neither. A simulation has to choose bodies; if it conserves motion the choice does not matter, and if the
choice matters that is the finding. (Two equal bodies with the ratio of relative velocities that Newton
measured for balls of wool, 5 to 9, reproduce the first two examples exactly, and two equal, perfectly
elastic bodies the third. This is an observation about the examples, made while building the eval; it is
not used as an input.)

## Who is favoured by this eval existing

Newton, and every row that contains his third law: the examples are his own illustrations of his own law,
in numbers round enough to be exact. The eval was added knowing the answers of newton and the status quo
(`selected_for`). It exists to give the rigid-body engines (game physics, robotics simulators) a
measured question they can answer by simulation, and to let a theory with a different rule of impact fail.

## Known weaknesses

- Three cases, round numbers, one sentence of accuracy. Not counted for that reason.
- The mechanics of the pendulum (speed at the bottom from the chord) is assumed on the side of the data.
- Only the bookkeeping of motion is tested. How much relative velocity is lost (5 to 9 in wool, 15 to 16
  in glass) is a property of the material that no row predicts and the eval does not ask.
- A blind draw from the prior (uniform on 100 parts) passes one case about one time in 37 (a window of three
  standard deviations either side) and the eval as a whole about one time in 50 000.
