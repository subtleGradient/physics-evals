# lorentz/free-fall-universality

**Question.** Two bodies of different composition fall towards the Earth, or towards the centre of
the Galaxy. By what fraction do their accelerations differ?

    eotvos_parameter = η(A, B) = 2 (a_A − a_B) / (a_A + a_B)

**Why it is in a pack about Lorentz invariance.** It is the third thing a medium theory has to
explain, after "why can nobody detect motion through the medium" and "why is there one speed for
everything". If weight and inertia are two different properties of a defect in a medium, nothing
makes them proportional; the measurements say they are, to 13–15 digits, for nuclear binding
energy, electrostatic energy and the neutron–proton mass difference separately.

## What the theory sees

The composition of each body as mean proton number, mean neutron number and mean atomic mass (in
u) per atom, the source (`"earth"` or `"milky way"`), and the null handle.

| case | body A | body B | measured η |
|---|---|---|---|
| `eotwash2008` | Be (Z 4, N 5, 9.0122 u) | Ti (Z 22, N 25.918, 47.8667 u) | (0.3 ± 1.8) × 10⁻¹³ |
| `eotwash2008-galaxy` | Be | Ti | (−1.0 ± 1.75) × 10⁻⁵, towards the galactic centre |
| `microscope2022` | Ti 90/Al 6/V 4 (Z 21.118, N 24.778, 45.8481 u) | Pt 90/Rh 10 (Z 72.258, N 106.834, 179.0461 u) | (−1.5 ± 2.7) × 10⁻¹⁵ |

The first two are a rotating torsion balance on the ground (Schlamminger et al., arXiv:0712.0607);
the third is the final result of the MICROSCOPE satellite (Touboul et al., arXiv:2209.15487),
statistical 2.3 and systematic 1.5 × 10⁻¹⁵ added in quadrature. Compositions are computed from
natural isotopic abundances and AME2020 masses (IAEA LiveChart table); our beryllium and titanium
reproduce the baryon numbers per atomic mass unit printed in the torsion-balance paper.

**The galactic case** asks the same question in a field of about 2 × 10⁻¹⁰ m/s² (the value implied
by the paper's own numbers: 3.1 × 10⁻¹⁵ m/s² over 7 × 10⁻⁵, times four), the regime in which
galaxies fail to follow Newtonian gravity from their visible matter. The paper fits a differential
acceleration of beryllium and titanium towards the galactic centre, (−2.1 ± 3.1) × 10⁻¹⁵ m/s², and
quotes η = (−4 ± 7) × 10⁻⁵ for the quarter of the solar system's acceleration that it attributes to
dark matter. The eval asks about the whole acceleration, whatever a theory says causes it, and
uses a quarter of the published number. A theory that explains rotation curves with a new force or
a flow of a medium has to make beryllium and titanium follow it alike to 2 × 10⁻⁵.

## What a derivation of zero requires

The handle is `binding_energy_weight_ratio`: the weight of nuclear binding energy divided by its
inertia, 1 in the real world. It is the standard way of reading these experiments (a body's
gravitational mass as its inertial mass plus a sum of energy contributions with their own
couplings), and it is weaker than the kinematic handle of the cavity eval: any theory can multiply
(r − 1) by the difference of binding fractions. What it separates is a theory in which weight and
inertia are *computed from the constituents* from one in which their equality is a sentence.

The honest statuses here are instructive. General relativity does not derive the universality of
free fall; it assumes it (all matter couples to one metric), and the status-quo manifest says
`postulated`. Newton took it from pendulum experiments; his zero responds to nothing and is
flagged `asserted-null`, correctly. A derivation exists only where gravity is built on something
else: for a massless spin-2 field in a Lorentz-invariant quantum theory, universal coupling to
energy-momentum follows from consistency (Weinberg's theorem; see Jenkins, arXiv:0904.0453, Sec. II,
who also explains why a gravity that emerges from a medium does not get this for free). A continuum model that wants `derived` here has to show that the force on a defect
and the resistance of a defect to acceleration are both proportional to its energy, for every
kind of energy.

## Scores (2026-12-15)

| theory | verdict | closeness | chi2/dof | answered | flags |
|---|---|---|---|---|---|
| status-quo | PASS | 100.0% | 0.653/3 | 3/3 |  |
| newton | PASS | 100.0% | 0.653/3 | 3/3 | asserted-null |
| defect-count-gravity | FAIL | 4.1% | 8.45e+22/3 | 3/3 |  |
| asymmetric-tensor | PASS | 100.0% | 0.653/3 | 3/3 | asserted-null |

[`defect-count-gravity`](../../../theories/defect-count-gravity/README.md) is the reference
failure: weight counts nucleons, inertia is the measured mass, η(Be, Ti) = −2.4 × 10⁻³.
`asymmetric-tensor` states the equivalence ("inertial density cancels with gravitational
density"); composition does not enter its statement, and it is flagged.

## Known weaknesses

- **Two pairs of materials.** Four independent composition-dependent couplings are conceivable
  (to baryon number, to neutron excess, to electrostatic and to nuclear binding energy); two
  pairs cannot bound all of them. Lunar laser ranging (gravity pack) is not used here.
- **The galactic case rests on "about a quarter"**, the share of the solar system's acceleration
  that the paper attributes to dark matter (its ref. 10), stated to one digit; the acceleration
  itself is not printed in the paper. A 20% error of the share is a 20% error of the target's scale.
- **Alloys as mass fractions.** The MICROSCOPE paper gives "PtRh(90/10)" and "TiAlV(90/6/4)"
  without saying mass or atom fractions; we assume mass. For atom fractions the mean Z of the
  platinum alloy would change by 3%, which matters only to a theory that fails anyway.
- **The MICROSCOPE systematic** is an upper bound from thermal modelling, added in quadrature as if
  Gaussian.
- **Source = Earth as a whole.** A composition-dependent force of finite range would act
  differently on a torsion balance at the surface and on a satellite in orbit; the eval asks only
  the infinite-range question.
- **Self-gravity is not tested** (the bodies are small): the strong equivalence principle is the
  gravity pack's.
