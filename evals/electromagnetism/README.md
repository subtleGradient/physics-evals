# evals/electromagnetism — charges, currents, fields and light as a wave

The classic experiments of electricity, magnetism and optics asked of every theory: what moving matter
does to light, what a magnet does to a current and to light, how the momentum of a fast electron grows,
what rotation does to a magnet. The working theory is Maxwell's and Lorentz's electrodynamics with special
relativity and, where magnetism needs it, the electron's spin; the status quo contains it. A theory of
everything is asked the same questions and is drawn as out of scope where it has no answer.

Two helpers add evals here (the classic experiments, and the experiments of the history books). Each eval
has one row in the table below; add rows at the end.

| eval | observable | data | cases | counted |
|---|---|---|---|---|
| [fizeau-drag](fizeau-drag/README.md) | `light.drag_coefficient` | Michelson and Morley's repetition of Fizeau's experiment, 1886 (three series, water) | 1 (3 values, common error) | yes |

The observables and their fields are in [OBSERVABLES.md](OBSERVABLES.md). Numbers typed or copied from
papers are in `data/classic-experiments/`, each with the string as printed, and are checked against the
sources by `python3 data/classic-experiments/check_typed_numbers.py`.

## Who is favoured by this pack existing

Maxwell-Lorentz electrodynamics with special relativity, and so the status quo: these are the experiments
that established it, chosen because rivals of their day gave other numbers. The rivals are on the board as
historical rows and are expected to fail where history says they failed. Where the historical data
favoured the theory now held to be wrong, the eval says so and is shown without being counted.

## Known weaknesses of the pack

- See each eval's README. Entries below are added by the eval's author.
