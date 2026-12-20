# stellar-structure

> **Turn 5.** `theories/status-quo` is retired. This row no longer borrows from it: the modules it answered with are
> copied into its own `modules/` and `observables.d/` (trimmed to the answers this row gives where a module served
> several rows), its fit scripts into `derivations/`, and the row is charged for them. `observables.d/out_of_scope.yaml`
> is now kept by hand. What follows, written when the row was a generated part of the status quo, is kept as history;
> the current scope and tags are in `theory.yaml` and [docs/BLESSED.md](../../docs/BLESSED.md).


A part of the status quo, not a rival: the structure of a cold star held up by degenerate electrons. Its one
answer is borrowed unchanged from [`status-quo`](../status-quo/) (`modules/stars.py`) and is drawn on the
board as the status quo's.

## What it claims

Hydrostatic equilibrium in Newtonian gravity, with the pressure of an electron gas at zero temperature: the
electrons fill momentum states up to the Fermi momentum (the exclusion principle), each with the
relativistic energy for its momentum. Integrated from the centre to the surface, this gives a radius for
each mass and composition (Chandrasekhar's relation) and a limiting mass above which there is no cold
equilibrium. The constants consumed are G, ħ, c, m_e and the atomic mass unit, and the nominal G M_sun and
R_sun to read and write solar units. Nothing is fitted.

It is the only part of the status quo on this board whose single calculation draws on three sectors at
once: quantum statistics, special relativity and gravity.

## What is checked, and against what

No measured star is on this machine, so nothing here has been compared with an observation. The checks are
of the calculation against closed forms
([derivations of the status quo](../status-quo/derivations/stars_checks.txt), asserted in
[evals/cross/tests](../../evals/cross/tests/test_chandrasekhar.py)):

- the limiting mass equals (√(3π)/2) ω₃ (ħc/G)^(3/2) / (μ_e m_u)², with ω₃ from the Lane-Emden function of
  index 3 integrated independently: 1.4563 solar masses for μ_e = 2, and M μ_e² = 5.825 for any μ_e;
- the radius goes to zero as the mass approaches that limit, and the module declines above it;
- at low mass R M^(1/3) equals the closed form of the polytrope of index 3/2 with the non-relativistic
  degenerate pressure, and d ln R / d ln M is −1/3.

## What it leaves out, and what fails

The temperature and the envelope, the Coulomb energy of the nuclei, inverse beta decay and general
relativity are left out. All are computable in the status quo and none is computed here, so the answer is
flagged `approximate` and carries no stated uncertainty. Measured white dwarfs are hot and are expected to
be a few per cent larger than this curve. The eval that will test it,
[cross/white-dwarf-mass-radius](../../evals/cross/white-dwarf-mass-radius/), has no data yet and is skipped,
so this row has no scored cell.
