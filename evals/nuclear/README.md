# evals/nuclear: binding, sizes and levels of nuclei, and the neutron-proton cross section

Questions about nuclei given only the numbers of protons and neutrons: binding and separation energies, charge radii,
neutron skins, excitation energies, shell gaps, mirror differences, and the total neutron-proton cross section.

| eval | observable | what is asked (the eval's own title) | year | scored numbers | counted |
|---|---|---|---|---|---|
| [ame2020-binding-energies](ame2020-binding-energies/README.md) | `nucleus.binding_energy` | Nuclear binding energies, A >= 17 (AME2020) | 2020 | 2477 | yes |
| [charge-radii](charge-radii/README.md) | `nucleus.charge_radius` | Nuclear rms charge radii (IAEA LiveChart / Angeli-Marinova 2013) | 2013 | 907 | yes |
| [excitation-energies](excitation-energies/README.md) | `nucleus.excitation_energy` | Lowest 2+, 4+, 3- and excited 0+ states of the N = Z even-even nuclei, 8Be to 64Ge (ENSDF) | 2026 | 47 | yes |
| [light-nuclei-binding](light-nuclei-binding/README.md) | `nucleus.binding_energy` | Binding energies of the light nuclei, A <= 16 (AME2020) | 2020 | 71 | yes |
| [mirror-energy-differences](mirror-energy-differences/README.md) | `nucleus.mirror_binding_difference` | Binding-energy differences of mirror nuclei (AME2020) | 2020 | 112 | no |
| [neutron-skin](neutron-skin/README.md) | `nucleus.neutron_skin` | Neutron-skin thickness of 208Pb and 48Ca (PREX, CREX) | 2022 | 2 | no |
| [np-total-cross-section](np-total-cross-section/README.md) | `nn.np_total_cross_section` | Neutron-proton total cross section, 1-350 MeV (Nijmegen PWA93 summary of the data) | 1993 | 24 | yes |
| [separation-energies](separation-energies/README.md) | `nucleus.separation_energies` | One-neutron and one-proton separation energies (AME2020) | 2020 | 4736 | no |
| [shell-gaps](shell-gaps/README.md) | `nucleus.shell_gaps` | Two-nucleon gaps, the second differences of the mass surface (AME2020) | 2020 | 3978 | no |

9 evals, 5 of them counted, with 3526 scored numbers in the counted ones.

This table was written from the `eval.yaml` files on 2026-12-15 (fixer-2, session 3): the title, the observable, the
year and the key `counts` are each eval's own; "scored numbers" is the number of values the harness compares, read from
the last results of a row that answers every case. Why an eval is not counted is in its `counts_note`. What each
observable takes and returns is in [OBSERVABLES.md](OBSERVABLES.md); the year and sectors of every eval are in
[../ERAS.md](../ERAS.md). The pack has no standings table here: the board (`index.html`) is the current one.

`tools/check_pack_readmes.py` fails if an eval directory of the pack is not named in this file.
