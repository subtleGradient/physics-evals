# evals/devices — the physics of electrical engineering, radio and computing

Circuits, resonance, tubes and machines asked of every theory, from the measurements printed in the
engineering literature and the patents of their day. The working theory is circuit theory (the quasi-static
limit of Maxwell's equations) with the Lorentz force, and later the electron theory of solids; the status
quo contains them. A theory of everything is asked the same questions and is drawn as out of scope where
it has no answer.

A pack enters the means only when it has at least three counted evals; until then all of it is a preview.

| eval | observable | data | cases | counted |
|---|---|---|---|---|
| [hist-condenser-discharge-wavelength](hist-condenser-discharge-wavelength/README.md) | `circuit.discharge_wavelength` | Pierce 1910, Table XII: one Leyden jar, eight inductances, wave lengths by the wave meter | 1 (8 values, common factor free) | no (the author's ± 1 % is the scatter of these rows about the formula under test, so the pass could not have failed; shown as history) |
| [hist-coupled-circuit-wavelengths](hist-coupled-circuit-wavelengths/README.md) | `circuit.coupled_wavelengths` | Pierce 1910, Table XIII: two coupled condenser circuits, eleven settings, both wave lengths | 11 (21 values) | no (the errors of the bridge inductances are not printed) |
| [hist-tesla-oscillator-frequency](hist-tesla-oscillator-frequency/README.md) | `circuit.natural_frequency` | Tesla's patent 645,576: capacity, inductance and frequency of his primary circuit, in words | 1 | no (a patent; rounding of words as the error) |
| [hist-cyclotron-resonance](hist-cyclotron-resonance/README.md) | `cyclotron.resonant_wavelength` | Lawrence's patent 1,948,384: two magnetic fields and the wave length of the oscillator | 2 | no (a patent; rounding of print as the error) |

The observables and their fields are in [OBSERVABLES.md](OBSERVABLES.md). Numbers typed from books and
patents are in `data/hist-*/`, each with the string as printed and a `check_typed_numbers.py`.

## Standings (2026-12-15)

| | condenser discharge | coupled circuits | Tesla's oscillator | cyclotron |
|---|---|---|---|---|
| status-quo (circuit theory, Lorentz force) | PASS, χ²/dof 0.78 (not counted) | FAIL, χ²/dof 19 (ideal formula 1 to 5 % off; flagged approximate; not counted) | PASS, 1.0 σ (not counted) | PASS, 0.3 σ (not counted) |
| every other theory in the repository | out of scope | out of scope | out of scope | out of scope |

## What the patents are good for

Sixty-four patents are on this machine, from Morse's telegraph to the integrated circuit. A patent claims
a construction; it does not report a measurement, and it has no reason to print an error. Read for
numbers, they give three kinds of thing.

- **Design values of a working apparatus**, occasionally with the performance that went with them. Tesla's
  645,576 gives the capacity, inductance and frequency of his oscillator; Lawrence's 1,948,384 gives the two
  magnetic fields at which his ions came through and the wave length of his oscillator. These make evals of
  one or two cases each, shown and not counted, because nothing says how the numbers were obtained or how
  good they are, and because the inventor may have computed one of them from the others.
- **Ranges and orders of magnitude** (Edison's lamp: "from one hundred to five hundred ohms"; the
  Bardeen-Brattain transistor: bias voltages; Shockley: microamperes controlling milliamperes). These say
  that a device existed and roughly how it behaved. No theory on the board is decided by them.
- **Claims.** The rest.

The measurements that physics can be held to are in the engineering treatises that followed the patents
(here Pierce's *Principles of Wireless Telegraphy*, 1910, with its tables of observed and calculated wave
lengths). The evals of this pack that come nearest to being counted are from there.

## Who is favoured by this pack existing

Circuit theory and the Lorentz force, and so the status quo. No rival of theirs is on the board: nobody
proposed another law for the discharge of a condenser. The pack shows which theories reach the workbench at
all, and, in the coupled-circuit eval, how far an ideal formula is from a real pair of coils.

## What is not here, and why

- **The vacuum tube** (the three-halves power law, thermionic emission): van der Bijl's book of 1920 is on
  this machine only as OCR text without page images, and old OCR is not to be trusted for numbers.
- **The transistor and the diode law, Johnson noise:** no source here prints measured characteristics as
  numbers; the patents describe.
- **Computers:** the ENIAC reports give counts, pulse rates and failure statistics; nothing in them is a
  prediction of physics.
- **The wave length of a straight antenna:** Pierce prints Conrad's and his own measurements (4.2 times
  the half length, against 4 and 5.06 from two theories). A fair status-quo answer needs an antenna
  calculation that was not built in this session.

## Known weaknesses of the pack

- See each eval's README. Entries below are added by the eval's author.
- No counted eval among the `hist-*` four (the condenser discharge was counted until the review of session 3: its error is the scatter about the formula under test). The pack is a preview.
