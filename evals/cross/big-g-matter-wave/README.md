# cross/big-g-matter-wave

**Asked.** Macroscopic test bodies (torsion balances, a beam balance, pendulums) give a value of the constant of
gravitation. A source mass of 516 kg of tungsten is then moved near two clouds of free-falling rubidium-87 atoms, and
its pull is read as the phase of a light-pulse matter-wave interferometer. What value of the constant does the atom
experiment read? Observable `matterwave.newton_constant`, one output, one measured case.

**Why it is in the cross pack.** The calculation needs two pillars at once: the gravitational potential of a source
(gravity) inside the wave equation of a single atom that is in a superposition of two paths (quantum). General relativity
alone has no matter waves. Quantum mechanics alone has no source of gravity. A row that holds the two side by side has to
say how the one enters the other before it can answer.

**Data.** Rosi et al. (arXiv:1412.7954, Nature 2014), the Florence gradiometer, data of July 2013: G = 6.67191(99) ×
10⁻¹¹ m³ kg⁻¹ s⁻². The macroscopic reference is Table II of Schlamminger, Gundlach and Newman (arXiv:1505.01774): 16
independent measurements from 1980 to 2008. Both typed in [data/big-g/g_measurements.yaml](../../../data/big-g/g_measurements.yaml),
pages in [PROVENANCE.md](../../../data/big-g/PROVENANCE.md). The typed table reproduces the paper's own Table III (a
constant fitted to all 17 values: 6.67413, χ² = 335 for 16 degrees of freedom; ours 6.674130 and 334.6), which is the
check in [tests/test_big_g.py](../tests/test_big_g.py).

**The reference and the error, fixed before any theory was run.** The 16 macroscopic values do not agree with each other
(χ² = 330 for 15 degrees of freedom). The reference handed to theories is their random-effects mean, and the error of the
target carries their scatter:

| quantity | value (10⁻¹¹ m³ kg⁻¹ s⁻²) |
|---|---|
| random-effects mean of the 16 macroscopic values | 6.67394 ± 0.00022 |
| between-experiment scatter τ (DerSimonian–Laird) | 0.00079 (119 ppm) |
| atom interferometer, as published | 6.67191 ± 0.00099 |
| error used: published ⊕ τ ⊕ error of the mean | 0.00129 (193 ppm) |

The measured ratio of atoms to bulk is 0.99970 ± 0.00019. The answer "the same G" is 1.6 σ from the measurement with
this error, and 2.2 σ with the published error alone against the plain weighted mean. It passes the 3 σ rule either way;
the floor was not needed for that and was added because the scatter among G experiments is a fact about such experiments.

**What the eval can and cannot show.**

- It can fail a theory in which a matter wave does not feel the source mass at all (answer 0), and a theory in which
  atoms read out by interference gravitate differently from bulk matter by more than about 6 parts in 10⁴.
- It cannot tell apart two theories that both couple gravity to everything alike: both answer "the same G". The cheapest
  answer passes. The cell is evidence that a row's gravity and its quantum mechanics are connected, not that the row is right.
- It is one measurement with one species. There is no holdout.
- Composition dependence is tested ten orders of magnitude more sharply with bulk bodies
  ([lorentz/free-fall-universality](../../lorentz/free-fall-universality/)). What is new here is the probe: one atom on
  two paths at once.

**Theory-laden.** See `theory_laden` in [eval.yaml](eval.yaml): the published G is the output of a reduction that
already assumes the standard phase (action over ħ in a Newtonian potential); the reference mean is a choice; three
groups contribute more than one of the 16 values.

**Scores (2026-12-15, own run without the board).**

| theory | verdict | why |
|---|---|---|
| status-quo | PASS, 1.6 σ (χ² 2.5 for one datum, closeness 95 %) | answers the macroscopic G: the phase is the action over ħ in the Newtonian potential with the atom's weight equal to its inertia, and ħ and the mass cancel ([module](../../../theories/status-quo/modules/matter_wave_gravity.py)). The jitter probe sees the answer follow the macroscopic value with elasticity 1; the four unscored questions are answered |
| every other row | not answered yet | |

The 1.6 σ is the measurement: the atom value is the lowest of the 17 in the table.

**Who can earn this cell.** Every row that answers "the same G" gives the status quo's number, and the board draws such
a cell as a twin of the status quo's. So only the status quo can earn a counted cross-sector pass here. The cell shows
whether a row's gravity and its quantum mechanics are connected; it does not show unification. Rows that should decline:
general relativity alone (no matter waves), quantum mechanics alone (no source of gravity), any classical theory of gravity.

**No rival row fails it, and none was invented.** The uploads were searched (outsider theories, quantum-gravity programmes,
modified gravity, alternative cosmologies: 74 papers) for a published claim that atoms read by interference gravitate
differently from bulk matter; none was found. The review of collapse models in the uploads (arXiv:1204.4325) discusses
matter-wave interferometry, but for loss of coherence, not for a different phase. A row in which matter waves do not
feel gravity would fail at the bottom of the scale, and nobody has published one since neutron interferometry in 1975.

**Not built: the absolute phase, and free fall of atoms against a corner cube.** The same experiment measures a phase of
0.547870(63) rad, and predicting that number from the source masses would be the fuller calculation. It was not built: the
Nature paper does not print the Raman wavelength (the rubidium line is not in the NIST files on this machine), and the
positions of the cylinders are given to the millimetre only; and it would be the same measurement again, so uncounted.
The sharper comparison of falling atoms with a falling macroscopic body exists on this machine only as a point in a
figure (Will, arXiv:1403.7377, Fig. 1, "matter waves"), which was not read by eye. Both are on the
[data wish list](../../../docs/DATA_WISHLIST.md).

**Not built: Pound–Rebka.** The gamma-ray redshift in a tower was considered for this pack and dropped twice over. The only
source on this machine is a dissertation that prints the error bar on the prediction; and by the reviewer's ruling a
clock redshift needs gravity alone in its calculation (the nucleus is the instrument), so it would not be a crossing.
