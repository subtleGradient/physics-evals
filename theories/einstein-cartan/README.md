# einstein-cartan

Einstein-Cartan-Sciama-Kibble gravity as the two papers in
`~/Uploads/05_arxiv-continuum-analogue-torsion/einstein-cartan-torsion/` state it.

## What the theory says

- The connection has torsion; its source is the spin density of matter.  The torsion equation is
  algebraic: torsion is non-zero only where there is spin, and "must vanish in vacuum"
  (Mao, Tegmark, Guth, Cabi, arXiv:gr-qc/0608121v4, p.2).
- It "differs significantly from general relativity only at densities of matter much larger than the
  nuclear density" (Poplawski, arXiv:1007.0587v2, p.1).
- In cosmology the spin of quarks and leptons gives a negative effective energy density that scales
  as a^-6; it stops the collapse at a finite radius.  Today its density parameter is about -1e-69
  (1007.0587, abstract and Eq. 23).

## What is borrowed

Every eval of the gravity, dynamics and lorentz packs is made in vacuum or with unpolarized matter
at ordinary density.  There the theory's field equations are Einstein's, so the answers are general
relativity's.  They are taken from `theories/status-quo` (modules gravity, dynamics, lorentz) and the
board charges and draws them as imported.  **No cell of this row is its own.**  A pass here says that
Einstein-Cartan theory is not excluded by these tests; it says nothing in its favour over general
relativity.

## What it claims about the three questions asked of every continuum row

- Lorentz invariance: exact and local (it is the gauge theory of the Poincare group).
- Gravitational waves: the two tensor polarisations of general relativity at the speed of light;
  torsion does not propagate, so it adds no polarisation.
- Entanglement: nothing.  It is a classical field theory.

## What is out of scope, and why

- Cosmology and galaxies: the expansion history after the bounce is general relativity's with the
  matter content and Lambda as inputs.  The row does not borrow the fitted Lambda-CDM numbers.
- The primordial spectrum: Poplawski argues the bounce replaces inflation but computes no tilt.
- Atoms, nuclei, particles, quantum tests: no quantum theory of matter.

## What would decide it

Nothing on the board.  The papers name no laboratory measurement within reach; see the
`untested_predictions` of the manifest.

Generated files: `python3 theories/einstein-cartan/derivations/sync.py` (from `derivations/cut.yaml`).
