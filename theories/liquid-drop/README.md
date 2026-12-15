# liquid-drop

The nucleus as a drop of incompressible, uniformly charged liquid with surface tension:
the semi-empirical mass formula of Weizsäcker (1935) and Bethe & Bacher (1936). It is in
this suite as the honest historical success of continuum mechanics in nuclear physics,
and as the baseline that any medium theory of nuclei has to beat with fewer numbers.

## Postulates

1. **Incompressible medium.** A nucleus of A nucleons is a sphere of radius R = r₀A^(1/3).
2. **Volume energy.** Each nucleon in the bulk is bound by a_v.
3. **Surface tension.** The surface costs a_s A^(2/3).
4. **Uniform charge.** The charge Ze is spread uniformly, so the electrostatic energy is
   (3/5)(Ze)²/(4πε₀R). With postulate 1 the Coulomb coefficient is **derived**:
   a_c = (3/5)e²/(4πε₀r₀) = 0.7036 MeV for the fitted r₀. There is no free Coulomb
   coefficient, and the classical self-energy Z² (not Z(Z−1)) is kept.

Two further terms are **not continuum mechanics** and are added as declared postulates:

5. **Asymmetry.** −a_a (N−Z)²/A (two Fermi gases prefer equal numbers).
6. **Pairing.** ±a_p/√A for even–even / odd–odd nuclei.

A single nucleon is not a drop: B = 0 for A = 1 by definition.

## Surface oscillations

The same drop can ring. For a charged incompressible drop with irrotational flow
(Rayleigh 1879; Bohr & Mottelson, *Nuclear Structure* II, appendix 6A) the oscillation of
multipole order λ has

    C_λ = (λ−1)(λ+2) R²S − (3/2π) (λ−1)/(2λ+1) (Ze)²/(4πε₀R),    B_λ = (3/4πλ) A m R²,    ħω_λ = ħ √(C_λ/B_λ),

with the surface tension S given by the fitted surface energy (4πR²S = a_s A^(2/3)) and R by
r₀. (The expressions for C_λ and B_λ are written from memory of the textbook, which is not on
this machine; they satisfy the check C₂ = (E_surface − E_Coulomb/2)/π, the known fission
limit, but should be compared with the source.) So excitation energies are **derived, with no new number**: 2⁺₁ = ħω₂, 3⁻₁ = ħω₃,
the first excited 0⁺ = 2ħω₂ (an incompressible drop has no breathing mode), and the lowest
4⁺ = min(2ħω₂, ħω₄).

## Numbers

Five fitted physical parameters (r₀ on the dev split of `nuclear/charge-radii`; a_v, a_s,
a_a, a_p on the dev split of `nuclear/ame2020-binding-energies`) and six stated model
errors (the rms residual on the dev split of each eval). All are in
[observables.d/nuclear.yaml](observables.d/nuclear.yaml) and are reproduced by
`python3 theories/liquid-drop/derivations/fit.py`.

What the fit shows about the drop picture: the r₀ that fits the charge radii (1.228 fm)
gives a Coulomb coefficient of 0.7036 MeV; letting the Coulomb coefficient float in the
mass fit gives 0.6913 MeV (r₀ = 1.250 fm) and improves the dev rms only from 3.34 to
3.30 MeV. One length serves both observables to 2%.

## Results (2026-12-15, `./pe run -t liquid-drop -e 'nuclear/*'`)

The strict verdict is FAIL on every eval, as for any model at keV precision.

| eval | closeness (holdout) | rms residual dev / holdout | within its own ± (χ²/dof all / holdout) | vagueness |
|---|---|---|---|---|
| nuclear/ame2020-binding-energies | 50.6% (50.8%) | 3.34 / 3.19 MeV | PASS (0.99 / 0.93) | 56% |
| nuclear/charge-radii | 64.6% (65.7%) | 0.12 / 0.10 fm | PASS (0.94 / 0.68) | 52% |
| nuclear/light-nuclei-binding | 20.9% (20.3%) | 11.3 / 11.9 MeV | **FAIL** (12 / 13) | 78% |
| nuclear/mirror-energy-differences | 22.5% (22.3%) | 2.58 / 2.58 MeV | PASS (0.98 / 0.99) | 82% |
| nuclear/separation-energies | 44.8% (45.1%) | 1.55 / 1.23 MeV | PASS (0.86 / 0.66) | 73% |
| nuclear/shell-gaps | 47.0% (47.6%) | 1.91 / 1.88 MeV | PASS (0.99 / 0.98) | 77% |
| nuclear/excitation-energies | 2.4% (4.6%) | factor 3.0 / 2.6 (rms of ln ratio 1.12 / 0.97) | PASS (0.96 / 0.77) | 99% |
| nuclear/np-total-cross-section | abstains | | | |

"PASS within its own ±" means only that the stated error (the dev rms) also covers the
holdout. The vagueness column is the price: on excitation energies the drop passes by
declaring an error of a factor of three, which is saying almost nothing.

## Known failures

- **Light nuclei.** Nothing below A ≈ 16 is a drop; the formula is off by 11 MeV rms and
  its stated error does not cover it. It still answers, because the formula does.
- **Shells.** Second differences of a smooth surface are featureless; the peaks at
  N, Z = 8, 20, 28, 50, 82, 126 are absent.
- **Mirror nuclei.** The classical self-energy Z² overestimates the Coulomb energy
  difference (1.46 MeV for ³H–³He against 0.764 measured); no exchange, no finite size.
- **Radii.** A sharp-surfaced sphere has no diffuseness, no deformation and no isotopic
  structure; light nuclei are far larger than r₀A^(1/3).
- **Spectra.** Surface phonons come out a factor 2.7 too high in the median (irrotational
  flow has too little inertia), equally spaced, and blind to the difference between ²⁴Mg
  (a rotor, E(4⁺)/E(2⁺) = 3.0) and ⁴⁰Ca (1.35).
- **Two nucleons.** A model of nuclei as drops has no theory of a free neutron meeting a
  free proton; it abstains on scattering.
- It does not explain why the medium has two components or pairs them: postulates 5 and 6
  are quantum mechanics put in by hand.
