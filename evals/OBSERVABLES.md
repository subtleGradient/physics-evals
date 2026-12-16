# Observable registry

An eval binds an **observable** (a named question with fixed input and output
fields) to a dataset. A theory implements an observable once and is then tested by
every eval that uses it. Field names carry their units.

Each pack keeps its own registry; add a row there in the same commit as the first
eval that uses a new observable.

| pack | registry | what it asks |
|---|---|---|
| gravity | [gravity/OBSERVABLES.md](gravity/OBSERVABLES.md) | orbits, light, clocks, gyroscopes and shadows around one body |
| dynamics | [dynamics/OBSERVABLES.md](dynamics/OBSERVABLES.md) | gravity that moves: wave speed, orbital decay of binaries, self-gravitating bodies, preferred frames, anomalous accelerations |
| lorentz | [lorentz/OBSERVABLES.md](lorentz/OBSERVABLES.md) | the null tests: isotropy, time dilation, dispersion, free fall, wave polarization |
| cosmology | [cosmology/OBSERVABLES.md](cosmology/OBSERVABLES.md) | distances and expansion rate against redshift |
| galaxies | [galaxies/OBSERVABLES.md](galaxies/OBSERVABLES.md) | rotation, acceleration and lensing from the visible matter |
| atomic | [atomic/OBSERVABLES.md](atomic/OBSERVABLES.md) | levels and ionization energies of one- and two-electron atoms; constants asked as predictions; heavier atoms: the valence levels and doublets of sodium, ionization energies of Li-like and B-like atoms, the Lande g-factors of mercury, the Franck-Hertz spacing |
| nuclear | [nuclear/OBSERVABLES.md](nuclear/OBSERVABLES.md) | binding energies, radii, separation energies, nucleon scattering |
| particle | [particle/OBSERVABLES.md](particle/OBSERVABLES.md) | cross sections, the running coupling, electroweak relations |
| matter | [matter/OBSERVABLES.md](matter/OBSERVABLES.md) | ordinary matter in bulk: phase coexistence and sound in a fluid from its measured thermodynamic response; the shear relaxation of viscous liquids; a vortex pair in a trapped superfluid; optical constants as measured: the refractivity of helium gas from the atom, the index of liquid argon, krypton and xenon from the gas and the densities, the dispersion of the condensed phases from that of the gas, the refractivity of a gas in the vacuum ultraviolet from longer wavelengths |
| cross | [cross/OBSERVABLES.md](cross/OBSERVABLES.md) | questions that need two sectors in one calculation: Newton's constant read by a matter-wave interferometer; the primordial helium abundance; the radius of a white dwarf from its mass (a slot; no data yet) |
| mechanics | [mechanics/OBSERVABLES.md](mechanics/OBSERVABLES.md) | the tables of Newton's Principia: distances from periods, the Moon test, the speed of sound in air |
| electromagnetism | [electromagnetism/OBSERVABLES.md](electromagnetism/OBSERVABLES.md) | table-top electricity, magnetism and light from the original papers: magnetization by rotation, the photoelectric slope, light in moving water, the Compton shift, the triboelectric series |
| radiation | [radiation/OBSERVABLES.md](radiation/OBSERVABLES.md) | radiation and matter: the Compton edge, the pair-escape peaks and the annihilation line from raw detector spectra; K X-ray lines against Z; alpha-decay half-lives; the Compton cross section (a calculation, not counted) |
| quantum | [quantum/OBSERVABLES.md](quantum/OBSERVABLES.md) | foundations of quantum mechanics: correlations of entangled pairs measured far apart (Bell tests with atoms and photons), from counts; the fourth GHZ correlation of four photons; one photon in a two-path interferometer with delayed choice |

`./pe list` prints every eval with its observable.
