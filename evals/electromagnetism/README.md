# evals/electromagnetism — charges, currents, fields and light as a wave

The classic experiments of electricity, magnetism and optics asked of every theory: what moving matter
does to light, what a magnet does to a current and to light, how the momentum of a fast electron grows,
what rotation does to a magnet. The working theory is Maxwell's and Lorentz's electrodynamics with special
relativity and, where magnetism needs it, the electron's spin; the status quo contains it. A theory of
everything is asked the same questions and is drawn as out of scope where it has no answer.

Two helpers add evals here (the classic experiments, and the experiments of the history books). Each eval
has one row in the table below; add rows at the end.

| eval | observable | data | cases | counted |
|---|---|---|---|---|
| [fizeau-drag](fizeau-drag/README.md) | `light.drag_coefficient` | Michelson and Morley's repetition of Fizeau's experiment, 1886 (three series, water) | 1 (3 values, common error) | yes |
| [hist-light-speed-from-units](hist-light-speed-from-units/README.md) | `light.speed_from_unit_ratio` | the table of Maxwell's *Treatise*, art. 787: three electrical determinations of the ratio of the units against three optical determinations of the velocity of light | 1 (3 values, full covariance) | yes; errors from the printed replicates (5 %); the answer was known (cells `selected`) |
| [barnett](barnett/README.md) | `magnet.gyromagnetic_g_factor` | Barnett 1915 (steel); Gd, Tb, Dy and FeCo granules from arXiv:2211.02241 | 5 (+5 unscored materials) | yes |
| [kaufmann-1906](kaufmann-1906/README.md) | `electron.speed_from_magnetic_rigidity` | Kaufmann's nine points for radium β rays as re-reduced by Planck (1906) | 1 (9 values) | no: a historical record; no published errors, and the data put the fastest rays above c |
| [hist-cathode-ray-rigidity](hist-cathode-ray-rigidity/README.md) | `cathode_rays.magnetic_rigidity` | J. J. Thomson 1897, first method: W/Q and Hρ of 26 runs in three tubes and three gases | 3 tubes, 26 values (in log10, common error per tube) | yes; errors from the scatter of the paper's four apparatus (a factor 1.7 in m/e); the answer was known (cells `selected`) |
| [hist-cathode-ray-crossed-fields](hist-cathode-ray-crossed-fields/README.md) | `cathode_rays.equal_deflexion_angle` | J. J. Thomson 1897, second method: F, H, l and the deflexion of 7 runs | 1 (7 values, in log10) | no (same paper as the row above; one apparatus with an uncorrected error of a factor two) |
| [sagnac-earth-rotation](sagnac-earth-rotation/README.md) | `light.sagnac_beat_frequency` | GINGERINO ring laser, mean beat over 70 days of 2019 (arXiv:2003.11819) | 1 | yes |
| [charge-neutrality](charge-neutrality/README.md) | `charge.net_charge_of_matter` | acoustic resonator filled with SF₆ (arXiv:1102.2766) | 1 (+3 unscored ions) | yes; a null test with the number of electrons as handle |
| [michelson-morley](michelson-morley/README.md) | `lorentz.light_speed_anisotropy` (the observable of the Lorentz pack) | Michelson and Morley 1887; Morley and Miller 1907: the authors' bounds on the fringe displacement | 2 | no: the Lorentz pack's question on the old instruments, with the authors' verbal bounds as errors; shown as history |
| [faraday-rotation](faraday-rotation/README.md) | `magnetooptic.verdet_constant` | Verdet constants of SF57 (arXiv:1502.06151) and fused silica (arXiv:1908.08120) with the glasses' Sellmeier formulas (refractiveindex.info) | 2 (4 and 7 wavelengths) | yes; the status quo declines, the classical electron theory fails |

The observables and their fields are in [OBSERVABLES.md](OBSERVABLES.md). Numbers typed or copied from
papers are in `data/classic-experiments/`, each with the string as printed, and are checked against the
sources by `python3 data/classic-experiments/check_typed_numbers.py`.

## Standings of the classic-experiment evals (2026-12-15, all theories, with probes)

| eval | passes | fails | declines |
|---|---|---|---|
| fizeau-drag | status-quo, classical-electrodynamics, ether-lorentz, ether-rigid (χ²/dof 0.70) | stokes-dragged-ether (27.6 σ) | every other row |
| barnett | status-quo (χ²/dof 1.22, flagged approximate) | classical-orbital-magnetism (14.7 σ) | every other row |
| kaufmann-1906 (not counted) | none | abraham-rigid-electron (χ²/dof 4.1), status-quo and classical-electrodynamics (9.8) | every other row |
| sagnac-earth-rotation | status-quo, classical-electrodynamics, ether-lorentz, ether-rigid (1.3 σ; could not have failed, see its README) | stokes-dragged-ether (916 σ) | every other row |
| charge-neutrality | status-quo, classical-electrodynamics (0.1 σ; zero by postulate) | none | every other row |
| michelson-morley (not counted) | status-quo and the fifteen rows that borrow its or ether-lorentz's answer; asymmetric-tensor and its fork (flagged asserted-null) | ether-rigid, newton, fluid3d-sink (89 σ) | the rest |
| faraday-rotation | none | lorentz-electron-theory (161 σ; 20 % to 40 % too high) | status-quo, classical-electrodynamics and every other row |

Every cell of a row named in an eval's `selected_for` was known to its author before the eval was run.

## Who is favoured by this pack existing

Maxwell-Lorentz electrodynamics with special relativity, and so the status quo: these are the experiments
that established it, chosen because rivals of their day gave other numbers. The rivals are on the board as
historical rows and are expected to fail where history says they failed. Where the historical data
favoured the theory now held to be wrong, the eval says so and is shown without being counted.

## What could not be built (classic experiments)

- **The Hall effect.** Hall's paper of 1879 is in the owner's files. Its one table gives the current through
  the gold leaf, the field, and the current through a galvanometer joined across the leaf, for five
  settings. Neither the resistance of the galvanometer circuit nor the thickness of the leaf is given, so
  no Hall voltage and no Hall coefficient follow from it, and the sign is stated in words only. What remains
  is the law that the effect is proportional to current times field, which Hall himself calls "hastily and
  roughly" established (his quotients scatter by 8 %); an eval of it would have to take its errors from its
  own residuals and could not fail. A table of measured Hall coefficients of metals would make the real eval
  (sign and size from the density of carriers, with the positive sign of zinc and beryllium as the failure
  of the free-electron answer).
- **The Einstein-de Haas experiment itself**, and Barnett's later precise values: see `barnett/README.md`.
- **Miller's positive ether drift**: see `michelson-morley/README.md`.
- **Bucherer's and later measurements of e/m against speed**, which reversed Kaufmann: not in the files.
- **Fractional-charge searches**: see `charge-neutrality/README.md`.

### Found in the second pass over the historical books and not built (pk-eras2)

- **Faraday's electro-chemical equivalents** (*Experimental Researches*, series VII, §§ 791-819, Gutenberg
  text). Printed, against water = 9: tin 57.9 in one experiment and 58.53 as the mean of four, then 59 with a
  tin anode (the chemical equivalent of his day: 57.9 or 58); lead 100.85 as the mean of three on the
  chloride, 101.29 on the borate, 101.5 and 103.5 with a lead anode (chemical equivalent 103.5), and four
  values that he discards with reasons (93.17 on the oxide; 75.46, 73.45 and 89.04 on the iodide). The
  status quo's answer would be the chemical equivalent returned, as in the two thermal evals on N e. The
  verdict depends on which determinations are kept (lead without the discarded four: 101.8 ± 0.6 against
  103.5, about 3 σ low, which Faraday puts down to gas dissolved in his volta-electrometer), so any rule would
  be chosen with the answer in view. It would be shown, not counted. Not built for lack of time.
- **Michelson's hundred observations of 1879** (Gutenberg text) give one number, the velocity of light in
  air, with his own error. A theory on this board either takes the velocity of light as a constant or gets
  it from the electrical units, which `hist-light-speed-from-units` already asks; the hundred observations
  would be one more optical value on the target side of that eval (its author's to add), not a new question.

## Known weaknesses of the pack

- See each eval's README. Entries below are added by the eval's author.
- `hist-light-speed-from-units` has three numbers with errors of five per cent, and nobody fails it: it separates the theories that connect electricity to light from those that do not.
- The two `hist-cathode-ray-*` evals are tests to a factor of two, because Thomson's four apparatus of 1897 agree to a factor of two; their targets and errors are in decimal logarithms. They separate the electron from the ion by three orders of magnitude and nothing finer.
