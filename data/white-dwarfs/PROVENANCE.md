# White dwarfs with dynamical masses: no data yet

This directory holds a template and nothing else. There is no measured white-dwarf mass or radius on this
machine (the Gaia catalogue among the uploads gives masses that come from a mass-radius relation, which is
the thing to be tested), and the network cannot reach the papers.

`TEMPLATE.yaml` names four stars and the papers to fetch (author and year only, written down on 2026-12-15
without reading them) and lists the fields to fill. It contains no value. An earlier plan to type the values
from memory was dropped before anything was committed: a number recalled by the same model that wrote the
status-quo calculation is not an independent target, and a coloured cell is read as a result whatever its label.

When the papers are supplied: copy the template to `measured.yaml`, type each value with its page and table,
record who typed it, have someone else re-read it, and put the file's sha256 in
`evals/cross/white-dwarf-mass-radius/eval.yaml`. Until `measured.yaml` exists the eval is skipped.
