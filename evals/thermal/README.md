# evals/thermal — heat, gases and radiation as thermodynamics

Heat and radiation asked of every theory, from the measurements printed in the original literature: the
constants of black-body radiation, and (as they are added) gas laws, the mechanical equivalent of heat and
specific heats. The working theory is thermodynamics with statistical mechanics and, for radiation, the
quantum; the status quo contains it. A theory of everything is asked the same questions and is drawn as
out of scope where it has no answer.

A pack enters the means only when it has at least three counted evals; until then all of it is a preview.

| eval | observable | data | cases | counted |
|---|---|---|---|---|
| [radiation-constants-to-electron-charge](radiation-constants-to-electron-charge/README.md) | `radiation.elementary_charge_from_constants` | the Stefan-Boltzmann and displacement constants as printed by Planck (1913), against Millikan's oil-drop charge (1924) | 1 | yes; errors from the printed replicates (1.4 %); the answer was known (cells `selected`) |

The observables and their fields are in [OBSERVABLES.md](OBSERVABLES.md). Numbers typed from books are in
`data/hist-*/`, each with the string as printed, and each directory has a `check_typed_numbers.py`.

## Who is favoured by this pack existing

Thermodynamics and the quantum theory of radiation, and so the status quo. The evals are the historical
arguments for them, added by someone who knew how they come out. The rows that fail are the theories that
history dropped for these reasons (Wien's law as a complete law, the caloric); they were chosen because
they give another number, not because they are weak.

## What is not here, and why

- **The black-body curve itself.** Neither the measurements of Lummer and Pringsheim or Rubens and
  Kurlbaum nor the COBE spectrum is on this machine as numbers. Planck's book prints the constants, not
  the curves. With a measured spectrum, the Rayleigh-Jeans row and the Wien row would each fail on their
  own side of the peak; here Rayleigh-Jeans is out of scope.
- **Joule's mechanical equivalent of heat, Boyle's table, Regnault's gases.** None of the uploaded books
  prints the tables.

## Known weaknesses of the pack

- See each eval's README. Entries below are added by the eval's author.
- One eval so far, with one case. The pack is a preview until it has three counted evals.
