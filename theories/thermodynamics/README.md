# thermodynamics

> **Turn 5.** `theories/status-quo` is retired. This row no longer borrows from it: the modules it answered with are
> copied into its own `modules/` and `observables.d/` (trimmed to the answers this row gives where a module served
> several rows), its fit scripts into `derivations/`, and the row is charged for them. `observables.d/out_of_scope.yaml`
> is now kept by hand. What follows, written when the row was a generated part of the status quo, is kept as history;
> the current scope and tags are in `theory.yaml` and [docs/BLESSED.md](../../docs/BLESSED.md).


Thermodynamics and statistical mechanics, as one part of the patchwork that
[theories/status-quo](../status-quo/) is. Like the other parts it owns no code: every answer is borrowed
unchanged from the status quo's modules and is shown on the board as such. The directory keeps its first
name; until version 0.2 the row was classical thermodynamics and continuum mechanics only.

## What is claimed

- **First and second laws** for matter in bulk whose equilibrium states are fixed by two variables.
- **Conservation of mass and momentum** for a fluid without dissipation.
- **Boltzmann's weights**: in equilibrium at temperature T a state of energy E has weight exp(-E/kT). For
  energies quadratic in a coordinate this is equipartition, kT/2 each.
- For viscous liquids, **Maxwell's model**: one elastic and one viscous element in series. This is a
  constitutive assumption, not a consequence of the laws above, and it is declared `postulated`.

## What it takes from outside, and says so

- For the black body: the number of modes of the field per unit volume and frequency (Maxwell's
  equations), and that a mode of frequency nu has the energies n h nu (Planck's hypothesis). Neither is
  thermodynamics. With them, Boltzmann's weights give Planck's law; without the second they give an
  infinite emission (row [rayleigh-jeans](../rayleigh-jeans/)). The cell is therefore earned by three
  sectors in one calculation, and this row holds it because the step that fails classically is the
  statistical one. The constants h, k_B and c are copied with the status quo's fragment.
- For sound in air: that air is made of molecules of two atoms whose vibration is frozen at room
  temperature (the status quo's module says "its quantum is many times kT").
- For Brownian motion: that the charge on a drop is a whole number of the charge of an ion in electrolysis.

## What it answers

| observable | answer | status | module of the status quo |
|---|---|---|---|
| `phase.coexistence_slope` | dp/dT = L/(T Δv) (Clausius-Clapeyron) | derived | matter |
| `fluid.sound_speed` | w² = c_p (c_p − c_v)/(c_v T α²) (adiabatic sound, general Mayer relation) | derived | matter |
| `viscoelastic.shear_loss_peak` | f = G∞/(2π η) (loss peak of a Maxwell element) | postulated, approximate | matter |
| `gas.sound_speed` | sqrt(γ p/ρ) with γ = 7/5 from equipartition | derived | history_mechanics |
| `brownian.avogadro_times_charge` | N e from the displacement and the drift of one drop (Einstein 1905, Langevin) | derived | history_thermal |
| `blackbody.radiation` | Planck's law integrated: the Stefan-Boltzmann and Wien constants from h, k, c | derived | history_radiation |

## Last run (2026-12-15, 20:04 PST, no probes; matter, mechanics and electromagnetism packs)

| eval | verdict |
|---|---|
| matter/water-clausius-clapeyron (table; not counted) | PASS, χ²/dof 0.94 |
| matter/water-sound-speed (table; not counted) | PASS, χ²/dof 0.82 |
| matter/glass-maxwell-loss-peak (measured; not counted) | TENSION, χ²/dof 3.2, closeness 82 % |
| matter/brownian-ne-fletcher-1911 (not counted) | PASS, 0.2 sigma |
| mechanics/sound-speed-air | PASS, 0.7 sigma |
| electromagnetism/blackbody-radiation-constants (not counted) | PASS, 1.1 sigma |

One counted cell: sound in air.

## What fails, and what the passes are worth

- The two passes on water are on tables computed from a fitted free energy, in which the identities hold
  by construction. They show that the calculation is right; they are not evidence from nature, and the
  evals are not counted.
- On the glass eval the theory is in tension: the loss peak of real liquids lies up to 50 % away from
  the Maxwell frequency and drifts with temperature. The verdict depends on an error model that the
  eval's author had to supply (see the eval's README).
- The Brownian answer returns an input (N e of electrolysis); the content is the chain, as the status
  quo's note says.
- Every pass here is the status quo's calculation and was known before the eval was written.

## Out of scope

Gravity, spacetime, and the laws of atoms, nuclei, particles and fields: the theory takes the mechanics of
the constituents as given. A white dwarf needs its own gravity as well (row stellar-structure); the
quantized circulation of a condensate is the row quantum-hydrodynamics. The reasons are declared per
observable in `observables.d/out_of_scope.yaml`; the table is in [docs/BLESSED.md](../../docs/BLESSED.md) (formerly docs/PARTS.md).

## Files

`theory.yaml` and this README are written by hand. `observables.d/*.yaml` and `modules/*.py` are
generated by `derivations/sync_from_status_quo.py`, the one script shared by every part (identical copies);
run it with `--all` when the status quo or the list of evals changes.
