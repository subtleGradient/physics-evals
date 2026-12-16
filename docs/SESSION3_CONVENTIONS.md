# Conventions for the third session (read this first)

Everything in docs/PROCESS.md, WRITING_AN_EVAL.md and WRITING_A_THEORY.md still holds. This page adds what is new.

## Packs

Existing: `atomic`, `cosmology`, `dynamics`, `galaxies`, `gravity`, `lorentz`, `nuclear`, `particle`, `matter` (a preview), `cross` (one slot without data).
New in this session (create the directory with README.md and OBSERVABLES.md in the style of `evals/matter/` if you are the first to use it):

| pack | what goes in it |
|---|---|
| `quantum` | foundations and the quantum-era laboratory: Bell and GHZ tests, interference of single particles, delayed choice, Stern–Gerlach, photoelectric effect, Compton scattering, Franck–Hertz, Zeeman, blackbody, quantum Hall |
| `electromagnetism` | charges, currents, fields and light as a wave: Coulomb, Faraday rotation, Hall, Fizeau drag, Kaufmann, the speed of light from electrical units, Hertz, Sagnac, optics of media |
| `mechanics` | classical mechanics and laboratory gravity: Kepler, pendulum, the Moon test, Cavendish and the measurements of G, collisions |
| `thermal` | heat, gases and radiation as thermodynamics: gas laws, the mechanical equivalent of heat, specific heats, Stefan and Wien |
| `devices` | the physics of electrical engineering, radio and computing: circuits, resonance, vacuum tubes, semiconductors, noise, standards |

Existing packs take evals of their own subject (gamma spectroscopy → `nuclear`; muon g−2, glueballs, jets → `particle`; muonic atoms, proton radius → `atomic`; optical constants, triboelectricity → `matter`; limits on the graviton mass or the inverse-square law → `gravity`).

A pack enters the means only when it has at least three counted evals; until then all of it is a preview.

## New keys in eval.yaml

- `era:` one of `newton` (to 1800: mechanics and gravitation), `electric` (1800–1895: electricity, magnetism, light, heat; Faraday, Maxwell, Hertz, Tesla, Edison), `einstein` (1895–1930: relativity and the quantum), `nuclear` (1930–1975: nuclei, particles, the first devices), `modern` (1975 on: precision tests, colliders, cosmology). The age of the physics the measurement first decided, not the year of the best data. One line `era_note:` says why.
- `selected_for: [theory, ...]` when you knew a theory's answer as you added the eval (journal/0007, G2).
- `counts: false` with `counts_note:` when the data are already counted by another eval, when the targets are not measurements with published errors, or when the error model is yours and was not fixed before any theory was run.

## Typed numbers

No number from memory, ever, in data or targets. Every number typed from a paper or book goes in a YAML under `data/<source>/` with the file it came from, page or table, and the exact string as printed; and the directory ships `check_typed_numbers.py`, which finds each printed string in the text of the source (pdftotext, the supplied OCR text, or the HTML) and fails if one is missing. An independent reviewer re-reads them. Machine-readable data (CSV, HEPData YAML, JSON) are read by `build.py` directly from `~/Uploads` with sha256 in eval.yaml, never retyped. Old OCR is unreliable: when a value comes from OCR text, open the page image or PDF as well and say in PROVENANCE.md that you did.

## New keys in theory.yaml

- `kind:` now also `engineering` (an off-the-shelf code used by working engineers or simulation builders, run as it ships).
- `invokes:` a list of the things the theory needs that have not been observed directly, each `{what: ..., share_of_cosmic_energy: 0.26 or null, note: ...}`. Dark matter, dark energy, an inflaton, extra dimensions, superpartners, a preferred frame, a medium. An empty list is a claim too.
- `stances:` what the theory says about questions no eval here decides. Use exactly these keys and values, and leave out what the theory does not address: `faster_than_light_signals: forbidden | allowed | not-addressed`; `spacetime_dimensions: <integer or text>`; `entanglement: real-nonlocal-correlations | local-hidden-variables | superdeterministic | not-addressed`; `determinism: deterministic | stochastic | not-addressed`; `dark_matter: particles | modified-law | medium | none-needed | not-addressed`; `singularities: present | resolved | not-addressed`; `quantum_gravity: addressed | not-addressed`. Each with a one-line `because:` that cites the theory's own source. A stance is not scored.
- `built_here: true`, `lineage:`, `same_physics_as:` as before.

## Rows for theories from the literature

A row is worth adding when the theory makes at least one sharp statement that an eval here (existing or new) can score, or when it is widely known and its stances and `invokes` are worth showing. Compute the sharp statement; do not borrow the rest to fill the row. If the literature's own tests are in the upload folder (`test__*.pdf`, `crit__*.pdf`), build the eval from the test paper's numbers and say in the eval who is favoured by its existing. Coefficients of the theory typed from its source paper carry the page; nothing from memory without the words "from memory, unchecked" in the manifest note.

## What is being measured about unification in this session

Two things are being added to the harness: a description length that charges borrowed code in full, and a trace of which lines of a theory's code run for which pack (code that serves several packs is the shared core). Write theories as you normally would: one module per domain, shared physics in shared functions. Do not restructure code to move a number.

## Limits scored as measurements (rule as applied from 20:00 PST on the night of session 3)

An eval whose targets are **all** one-sided limits that we turned into Gaussians centred on a value we chose
(zero, which is the status quo's answer) is shown and not counted: `counts: false`, with the reason in
`counts_note`.  This now covers seven evals: electromagnetism/michelson-morley,
quantum/collapse-spontaneous-radiation, particle/proton-lifetime, dynamics/graviton-mass-bound,
gravity/inverse-square-short-range (built tonight) and, by the reviewer's consistency finding,
dynamics/preferred-frame-gravity and dynamics/solar-system-extra-acceleration (counted in sessions 1 and 2).
An eval that mixes a measured value with a limit stays counted and names the limit case in its own text:
cosmology/planck2018-primordial (n_s is measured, 0.9649 +- 0.0042; the r case is a limit centred on zero and
can only count against a row that predicts tensor modes).  The mixed-eval clause was written after the finding;
the rows it leaves standing with a firm pass are the status quo (fitted there), starobinsky-inflation and
fluid4d, which was built here (its answer there was changed after the data were seen and is declared
starobinsky-inflation's physics, so the page does not count it as fluid4d's own).  The rule is written after the
fact and one of its beneficiaries is ours.
