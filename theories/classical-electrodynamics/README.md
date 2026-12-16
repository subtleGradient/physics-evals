# classical-electrodynamics

Maxwell's equations, the Lorentz force and special relativity, taken alone. A part of the status quo
(`kind: status-quo-part`): every answer is the status quo's, borrowed unchanged and declared, so the row
shows how much of the board this one theory covers and where it stops.

## Postulates

1. Maxwell's equations for the electromagnetic field, with charges and currents as sources.
2. The Lorentz force on a charge.
3. The principle of relativity with one invariant speed, that of light: the Lorentz transformation, and
   the relativistic momentum and energy of a particle.
4. Charges are data: the theory is told that the electron carries −e, the proton +e, and that charge adds.

## What it answers

| pack | observables | borrowed from |
|---|---|---|
| electromagnetism | drag of light by moving water, speed of a fast electron against its magnetic rigidity, Sagnac beat of a ring on the rotating Earth, net charge of matter, the ether-drift null, light's speed from the ratio of units, cathode rays | `status-quo` modules `classic_em.py`, `lorentz.py`, `eras_electromagnetism.py` |
| lorentz | isotropy of light and of the electron's inertia, the two-laser Doppler test, vacuum dispersion | `status-quo` module `lorentz.py` |

## Where it stops, and where it is wrong

- **No spin.** Asked for the gyromagnetic ratio of a magnet, this theory says 1 (currents of orbiting
  charges), and the measurement says 2 for iron and gadolinium. The row does not borrow the status quo's
  answer, which uses spin; the wrong classical answer is shown under `classical-orbital-magnetism`.
- **Faraday rotation.** The row declines, as the status quo does. The classical electron theory does have
  an answer, Becquerel's formula, which is 20 % to 40 % too high; it is shown under `lorentz-electron-theory`.
- **No quantum.** Atoms, spectra, the photoelectric effect, blackbody radiation, the stability of matter:
  out of scope, and historically the places where it failed.
- **No gravity.** Free fall and gravitational waves, which sit in the status quo's Lorentz module, are not
  borrowed.
- **Kaufmann's data of 1906** (shown, not counted) lie 10 % above its curve; see that eval for why this is
  read as a fault of the data.

## What is not claimed

Nothing here is computed by this row. It is a cut through the status quo, made by hand in
`observables.d/borrowed.yaml` and `modules/borrowed.py`; when the status quo gains an electromagnetic
observable the two files have to be extended by hand (there is no sync script for this part yet).

## Status-quo modules of the third session that this row does not cover

The row is cut by hand. It borrows `classic_em.py` (without the Barnett cell), `eras_electromagnetism.py`
and the special-relativistic cells of `lorentz.py`. Of the modules the status quo gained in the third
session it leaves out:

- `eras_devices.py` (condenser circuits, coupled circuits, the cyclotron). This is the quasi-static limit of
  Maxwell's equations with the Lorentz force, so it belongs here and nowhere else among the parts; it has
  not been borrowed yet, and the four evals of the `devices` pack (none counted) are therefore answered by
  no part of the status quo. One borrow line and four manifest entries would add them.
- `quantum_lab.py`, `quantum_foundations.py`, `zenodo_quantum.py`, `eras2_quantum.py`, `radiation.py`,
  `atomic_xray.py`, `leptons.py`, `qcd.py`: quantum physics. The photoelectric effect and the Compton shift
  are where this theory fails, not where it is silent; the failing classical answers are shown by rows of
  their own (`classical-wave-light`), not here.
- `eras_thermal.py` (black-body radiation to the electron's charge): needs Planck's quanta.
- `classic_mechanics.py`, `eras_mechanics.py`, `libs_mechanics.py`, `modified_gravity_tests.py`,
  `outsider_tests.py`: gravity and mechanics; rows general-relativity and lambda-cdm.
- `eras2_thermal.py`, `libs_fluids.py`, `materials.py`: heat, viscous flow and the optics of particular
  materials. (The Kramers-Kronig relation of `materials.py` follows from causality of the linear response
  and is the row linear-response-causality.)
