# string-theory

String theory on this board, stated plainly.

## What it says about the evals here

Nothing of its own. At every energy and distance that any eval in this suite probes (at most
a few TeV at the LHC; at least about 10⁻¹⁹ m), string theory in a vacuum chosen to resemble ours
reduces to general relativity with a cosmological constant plus the Standard Model, plus a dark
matter that the theory accommodates (axions, WIMPs) but does not fix, which is exactly the status
quo. So every cell of this theory is the status quo's module, borrowed
unchanged and flagged `borrows: status-quo`; every one is drawn as identical to the status quo
(the blue-grey "=" cell), and there is no cell on the board that is this theory's own.

Its scope is declared `all`, because the theory claims to be a theory of everything. Where the
status quo abstains (the Higgs mass, the radial acceleration relation, for instance), this theory abstains
too, and those cells are honest gaps, not boundaries.

## What it claims that no eval here can test

- **Strings and extra dimensions.** The string scale is, in the usual scenarios, within a few
  orders of the Planck energy (10¹⁹ GeV); the extra dimensions are compact at a size that
  tabletop gravity experiments bound to below about 30 µm and colliders to above a few TeV in
  mass. No eval here reaches either.
- **Supersymmetry at some scale.** Broken at a scale the theory does not fix; the LHC finds no
  coloured superpartners below roughly 1–2 TeV, and no electroweak ones below a few hundred GeV. Nothing on this board depends on it.
- **The landscape.** The theory has an enormous number of vacua; which one is ours, and hence
  the values of the Standard Model's couplings and masses and of the cosmological constant,
  is not derived. The 65 numbers the status quo declares (46 of them fitted, in its manifest
  fragments, copied into this theory's) are therefore fitted or carried here too. The theory
  *accommodates* the status quo; it does not *predict* it.

The board shows exactly this: coverage 100% of what is claimed, zero cells of its own, and the
same knob bits as the status quo. If an eval is ever added at which string theory and the
status quo differ, it will appear as this theory's first coloured cell.

## How it is built

The manifest fragments in `observables.d/` are copies of the status quo's, written by
`theories/general-relativity/derivations/borrow_status_quo.py`; the modules in `modules/` do
nothing but borrow. There is no implementation of string theory in this directory, and there
cannot be one that changes an answer here.
