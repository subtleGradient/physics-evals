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
| [newtonian-constant](newtonian-constant/README.md) | `gravity.constant_measured` | seventeen measurements of G, 1980 to 2013 (Table II of arXiv:1505.01774) | 1 (17 values, common level free) | yes; every one-constant theory fails it at the published errors |

The observables and their fields are in [OBSERVABLES.md](OBSERVABLES.md). Numbers typed or copied from
papers are in `data/classic-experiments/`, each with the string as printed, and are checked against the
sources by `python3 data/classic-experiments/check_typed_numbers.py`.

## Who is favoured by this pack existing

Newtonian mechanics, and therefore the status quo and every theory that reduces to it. The pack is made of
the experiments that established it. The eval that fails it here, the scatter of the measurements of G,
fails every theory alike.

## Known weaknesses of the pack

- See each eval's README. Entries below are added by the eval's author.
