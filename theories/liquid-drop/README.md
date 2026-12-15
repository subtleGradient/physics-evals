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

## Numbers

Five fitted physical parameters (r₀ on the dev split of `nuclear/charge-radii`; a_v, a_s,
a_a, a_p on the dev split of `nuclear/ame2020-binding-energies`) and five stated model
errors (the rms residual on the dev split of each eval). All are in
[observables.d/nuclear.yaml](observables.d/nuclear.yaml) and are reproduced by
`python3 theories/liquid-drop/derivations/fit.py`.

What the fit shows about the drop picture: the r₀ that fits the charge radii (1.228 fm)
gives a Coulomb coefficient of 0.7036 MeV; letting the Coulomb coefficient float in the
mass fit gives 0.6913 MeV (r₀ = 1.250 fm) and improves the dev rms only from 3.34 to
3.30 MeV. One length serves both observables to 2%.

## Results (2026-12-15, `./pe run -t liquid-drop -e 'nuclear/*'`)

| eval | strict | closeness (holdout) | rms residual dev / holdout | within its own ± |
|---|---|---|---|---|
| nuclear/ame2020-binding-energies | FAIL | 50.6% (50.8%) | 3.34 / 3.19 MeV | PASS, χ²/dof 0.99, vagueness 56% |
| nuclear/charge-radii | FAIL | 64.6% (65.7%) | 0.12 / 0.10 fm | PASS, 0.94, vagueness 52% |
| nuclear/light-nuclei-binding | FAIL | 20.9% (20.3%) | 11.3 / 11.9 MeV | FAIL, χ²/dof 12 |
| nuclear/mirror-energy-differences | FAIL | 22.5% (22.3%) | 2.58 / 2.58 MeV | PASS, 0.98, vagueness 82% |
| nuclear/separation-energies | FAIL | 44.8% (45.1%) | 1.67 / 1.22 MeV | PASS, 0.67, vagueness 75% |
| nuclear/shell-gaps | FAIL | 47.0% (47.2%) | 1.95 / 1.88 MeV | PASS, 0.89, vagueness 78% |

## Known failures

- **Light nuclei.** Nothing below A ≈ 16 is a drop; the formula is off by 11 MeV rms and
  its stated error does not cover it. It still answers, because the formula does.
- **Shells.** Second differences of a smooth surface are featureless; the peaks at
  N, Z = 8, 20, 28, 50, 82, 126 are absent.
- **Mirror nuclei.** The classical self-energy Z² overestimates the Coulomb energy
  difference (1.46 MeV for ³H–³He against 0.764 measured); no exchange, no finite size.
- **Radii.** A sharp-surfaced sphere has no diffuseness, no deformation and no isotopic
  structure; light nuclei are far larger than r₀A^(1/3).
- It does not explain why the medium has two components or pairs them: terms 5 and 6
  are quantum mechanics put in by hand.
