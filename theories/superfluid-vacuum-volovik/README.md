# superfluid-vacuum-volovik

G. E. Volovik's superfluid-vacuum programme, from his review arXiv:gr-qc/0005091v3
(`~/Uploads/05_arxiv-continuum-analogue-torsion/superfluid-vacuum/src__gr-qc_0005091.pdf`, 110 pages).
Written by Claude (context th-outsider), 2026-12-15.

## What the review claims

1. **The vacuum is a quantum liquid.** "The relativistic quantum field theory is the emergent phenomenon
   arising in the low energy corner of the physical fermionic vacuum – the medium, whose nature remains
   unknown" (abstract). For liquids with Fermi points (the class of ³He-A) the low-energy excitations are
   chiral fermions, gauge fields and an effective metric; "even such symmetries as Lorentz symmetry and
   gauge invariance are not fundamental, but gradually appear when the fixed point is approached" (p.4).
2. **The equilibrium vacuum does not gravitate.** A liquid at zero pressure has zero vacuum energy in the
   relevant sense, whatever its zero-point modes: "for the self-sustaining vacuum the absence of the
   external pressure requires that Λ = 0 in equilibrium at T = 0. At nonzero T the vacuum energy ... must be
   of order of the energy density of matter" (p.11). The effective-theory estimate is wrong by "120 orders
   of magnitude" (p.10) because it double-counts what the microscopic wave function already contains.
3. **Gravity should not be quantized again.** "The gravity is the low-frequency, and actually the classical
   output of all the quantum degrees of freedom of the 'Planck condensed matter'. So one should not quantize
   the gravity again" (p.11).
4. **The Einstein action is induced, and only partly.** It comes from integrating out the fermions, as in
   Sakharov's induced gravity (p.12); in ³He-A it is dominated by non-covariant terms, so helium is not a
   full model of gravity.
5. **Beyond the cut-off the spectrum is not relativistic.** E²(p) = c²p² + γp⁴ (p.79), and "quasiparticles
   with high enough energy are superluminal" (p.76).

## What is computed here

Only claim 5 meets a measurement of this repository: `lorentz/vacuum-dispersion-grb`. The linear coefficient
is exactly zero (the spectrum has no odd term); the quadratic one, with the cut-off at the Planck energy and
a coefficient of one (our benchmark: the review gives none for the real vacuum), is about −10⁻²⁰ s/GeV², far
below the data. The cell passes, and it could have failed only if a linear lag had been seen. It is marked
`implied`: Volovik states the spectrum for helium quasiparticles and the vacuum by analogy.

Claim 2 is a statement about the order of magnitude of the cosmological constant (comparable to the matter
density), made in 2000; the cosmology pack fits Ω_Λ and does not score orders of magnitude. **Apart from
the dispersion cell, nothing here tests this programme**, and the programme prints no number that could be
tested: it is on the board for its stances and for what it assumes.

## What this means for the continuum rows of this repository

- **What may be built on.** (a) The argument for a vanishing vacuum energy in equilibrium (claim 2) is a
  thermodynamic property of any self-sustained medium, and a continuum row may adopt it as a postulate with
  Volovik's name on it. It gives Λ = 0 at equilibrium and an order of magnitude otherwise, not a value.
  (b) The acoustic (effective) metric for excitations of a moving liquid (Sec. II; also Unruh and Visser in
  the analogue-gravity folder) is an established result: excitations follow geodesics of a metric built
  from density and flow. `fluid3d-river` and `fluid4d` already stand on it. (c) Emergent Lorentz
  invariance is only as good as the cut-off is high: the tests are `lorentz/*`, and a quartic term at the
  Planck scale passes all of them.
- **What applies against them.** (a) Kinematics is not dynamics. The effective metric is obtained for
  free; Einstein's equations are not: "the Einstein action ... dominates" only in special limits, and in
  ³He-A the induced action is not covariant (claim 4; Secs. II H and XIV). A continuum row that shows
  an effective metric has not yet shown gravity; it must either induce the Einstein action à la Sakharov
  (and then say what sets G) or postulate it. (b) The liquid has a rest frame. At low energy it is hidden,
  but a model that couples matter to the flow (not only to the effective metric) is an Einstein-aether
  theory and meets `dynamics/preferred-frame-gravity` and `lorentz/light-speed-isotropy`. (c) A
  superfluid's own sound is longitudinal and scalar; gravitons must be a different, tensor, collective mode
  (in ³He-A they come from the order parameter, not from the density). A row whose gravity is the density
  or flow of a simple fluid inherits the scalar-wave failure of `fluid3d-river`
  (`lorentz/gw-polarization`). (d) Superluminal excitations above the cut-off (claim 5) mean that horizons
  are not absolute in such a vacuum; a row that takes this on should set
  `faster_than_light_signals: allowed` and say at what energy.
- **For `asymmetric-tensor`.** Nothing in Volovik's programme uses a non-symmetric metric. The effective
  metric of a Fermi-point liquid is symmetric; gauge fields arise as separate collective variables (the
  position of the Fermi point), not as the antisymmetric part of the metric.

## The analogue-gravity papers in the same upload folder

`~/Uploads/05_arxiv-continuum-analogue-torsion/analogue-gravity/` holds Visser's derivation of the acoustic
metric (gr-qc/9712010), the review by Barceló, Liberati and Visser (gr-qc/0505065) and Steinhauer's
observation of Hawking radiation in a Bose–Einstein condensate (arXiv:1510.00621). They are not a theory of
nature and get no row, but they are the closest published relatives of `fluid3d-river` and `fluid4d`:

- **What is established.** "If the fluid is barotropic and inviscid, and the flow is irrotational ... then the
  equation of motion for the velocity potential describing a sound wave is identical to that for a minimally
  coupled massless scalar field propagating in a (3 + 1)-dimensional Lorentzian geometry"; the acoustic
  metric "depends algebraically on the density, flow velocity, and local speed of sound" (Visser, abstract).
  Sonic horizons radiate: Steinhauer measures a Hawking temperature k_B T_H = 0.36 m c_out² (1.2 nK), "slightly
  above the range of predicted approximate maximum values 0.25–0.32 m c_out²" (p.15), and entanglement of the
  pairs. No eval was built from it: the paper prints no error on the temperature, and the prediction needs a
  Bogoliubov calculation for the measured flow profile.
- **The three limits a continuum row must face.** (1) "In the acoustic paradigm we have no analogue for the
  Einstein equations" (Visser, p.20): the metric is kinematics; its dynamics is the fluid's. (2) "In a completely
  general (3+1)-dimensional Lorentzian geometry the metric has 6 degrees of freedom per point ... the acoustic
  metric has, at most, 3 degrees of freedom per point in spacetime. The equation of continuity actually
  reduces this to 2 ... the simple acoustic metric ... can, at best, reproduce some subset of the generic
  metrics of interest in general relativity" (review, PDF p.19); the review speaks of "the impossibility of
  casting the Kerr geometry in acoustic form" (PDF p.34). A continuum row whose medium is a simple fluid
  owes an account of rotating bodies (`gravity/gyroscope-precession`, frame dragging). (3) Viscosity, dispersion or a second
  wave speed break the acoustic Lorentz invariance (Visser, Sec. on viscosity, p.26); in a solid
  "longitudinal modes travel at a different speed (typically faster) than do transverse modes ... this model
  is not particularly useful if one is trying to simulate special relativistic kinematics with its universal
  speed of light" (review, PDF p.73). That last sentence applies to every elastic-solid model of space.

## Who is favoured by this row existing

Nobody on the score: one insensitive pass. The stance table is fuller for it. Zloshchastiev's logarithmic
vacuum, in the same upload folder, does print a testable number and is scored separately as
[`superfluid-vacuum-logarithmic`](../superfluid-vacuum-logarithmic/).
