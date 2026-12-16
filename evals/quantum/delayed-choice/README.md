# quantum/delayed-choice — Wheeler's delayed choice with single photons (shown, not counted)

**What is asked.** Single photons enter a 48 m interferometer. At its far end the two paths are either
recombined on a beam splitter ("closed") or left to go each to its own detector ("open"), and which it is gets
decided by a quantum random number generator after the photon has passed the input beam splitter, at a
space-like separation from its entry. The phase between the paths is scanned. What is the visibility of the
fringes in the counts of one detector, for each configuration?

**What a theory must supply.** What one photon does at two beam splitters, and whether it matters when the
second one is put in place.

## Data (Jacques et al. 2007, typed with pages in `data/quantum-foundations/delayed_choice.yaml`)

| case | printed | target | error |
|---|---|---|---|
| closed, chosen after entry | "interference with 94% visibility" | 0.94 | 0.06 (ours) |
| open, chosen after entry | "no interference is observed and equal detection probabilities (0.50 ± 0.01)" | 0 | 0.02 (ours) |

Also printed and not scored: the anticorrelation parameter between the two paths, α = 0.12 ± 0.01 (any
classical wave gives at least 1), equal to the source's separately measured g²(0) = 0.12; and a which-way
parameter above 0.99 in the open configuration.

## Error model (ours; this is why the eval is not counted)

The paper gives no error for 0.94 and says "the departure from unity is attributed to an imperfect overlap of
the two interfering beams", with no measurement of the overlap. A theory cannot be asked to predict an overlap
it is not told, so the error of the closed case is set to the whole gap, 0.06: **the ideal quantum answer, 1,
passes at one standard deviation by construction.** The eval distinguishes 0.94 from one half and from zero; it
does not distinguish it from 1. The open case's 0.02 is the printed ±0.01 on detection probabilities of 0.50.
Both were fixed before any theory was run.

## What the theories score

| theory | closed | open | verdict |
|---|---|---|---|
| status-quo, quantum-theory (pilot-wave, superdeterminism borrow it) | 1 | 0 | PASS (by construction of the error, see above) |
| wave-or-particle-at-entry (the photon settles at the entrance what to be) | 0.5 | 0 | FAIL, 7σ |
| a photon that always takes one path (`classical-particle`, if it answers) | 0 | 0 | would fail, 16σ |
| local-hidden-variables | out of scope: one photon does not test locality | | |

## Who is favoured, and known weaknesses

- Quantum mechanics, and by more than usual: its cell cannot fail here. Hence `counts: false` and `selected_for`.
- A classical wave gives the same two visibilities as quantum mechanics. What it cannot give is one click at a
  time (α = 0.12); an eval on α would need the source's background as an input with an error, and the paper
  gives "a signal over background ratio of about 10" only.
- Two numbers. The fringe data of Fig. 3 are not printed.
- **No quantum-eraser eval was built.** Kim et al. (2000) print no visibility, no fringe position and no focal
  length: their results are four figures and the sentences "a π phase shift between the two interference
  fringes" and "an absence of interference is clearly demonstrated" (typed in the YAML for the record). The
  open-source eraser kit in the Zenodo folder holds photographs only. A figure reading could be made; it would
  be ours, not the experiment's.
