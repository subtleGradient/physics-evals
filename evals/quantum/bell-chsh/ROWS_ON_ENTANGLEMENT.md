# What each existing row says about entanglement, and what that obliges it to answer

Written for the lead by pk-bell on 2026-12-15, from a grep of every `theories/*/README.md` and `theory.yaml`
(for "entangle", "Bell", "nonlocal", "hidden variable", "wave function", "quantum", "photon") and, for the
asymmetric-tensor rows, of the author's repository as uploaded (`~/Uploads/02_asymmetric-tensor-repo`, the
working tree there; line numbers are of that copy). No row was edited. "Obliged" means: by what the row itself
says, which of the Bell evals it must answer, and with what bound.

## The rows that say something

| row | what it says (source) | class | what it must do on quantum/bell-chsh, ghz-mermin, bell-nist-raw |
|---|---|---|---|
| **asymmetric-tensor** (and -isotropic, -tables, which extract the same manuscripts) | The Preprint, table "Formalism / Continuum Tensor Mapping", row "Quantum Entanglement & Decoherence" (`AsymmetricTensor/Asymmetric Tensor Preprint.tex` l.2267): Bell's theorem "relies on combining expectation values from mutually exclusive experimental runs ... mandating a universal Joint Probability Distribution. This is a geometric category error. An entangled emission does not create independent point-particles governed by a static scalar variable (λ); it establishes a continuous loop. ... Dynamically altering a detector boundary (b → b′) redefines the integration limits of the governing partial differential equations. The integration probability space (Λ) is therefore contextual to the boundaries (Λ_ab ≠ Λ_ab′), invalidating the assumption of statistical independence." The correlation is "the sesquilinear inner product of these complex principal eigenvectors against the boundary normals (E(a,b) ∝ v_A† Û v_B)". Lean: `FutureTargets.lean` l.488, "Theorem 121 (Corollary 16.2.5 — Quantum Entanglement & Decoherence)", proves only that two different angles give two different numbers. Our extraction's README and manifest do not mention any of this. | **Says the correlations are real and claims to derive them; denies that a hidden-variable description with setting-independent λ applies.** No value of E or S is computed anywhere: the proportionality has no normalisation, and the Lean theorem is an inequality between two real numbers. | Either (a) compute E(a,b) from "v_A† Û v_B" and answer; or (b) be out of scope, which is the honest state today (the claim is in the roadmap table of Section 16, not in a derivation). The sharp question for its author: in Innsbruck, Delft, NIST and Munich the setting b → b′ is switched while the systems are in flight, space-like separated from the other station. If the "continuous loop" readjusts to the new boundary only by waves of the medium at speed ≤ c, the theory is a local model and **S ≤ 2: it fails bell-chsh by what local-hidden-variables fails by**. If the loop's state depends on both boundaries at once (Λ_ab contextual), the medium carries an influence faster than c, which contradicts the Preprint's own "bounded by the phase limit (c)" (l.1926); or the settings and the emission are correlated from the start, which is superdeterminism. It has to say which. |
| **asymmetric-tensor-fork** (built here) | Nothing. The fork's README lists what it keeps (K1 to K5: the medium, the admittance, one acceleration scale, the redshift law) and changes (F1 to F6); entanglement is in neither list. | not addressed | Out of scope. If it inherits the Preprint's row above, the same question applies. |
| **fluid4d** (built here) | README, P10: "Two electrons are one wave function of both positions ... This is not a flow in space, so the fluid picture of P8 does not extend to it; the postulate is quantum mechanics as it stands." | **Entanglement real, by adopting quantum mechanics as a postulate** (a six-dimensional wave function is exactly the thing Bell's theorem is about). Nothing about it comes from the fluid. | May borrow the status quo's `quantum_foundations` module and be drawn as borrowing; it would add nothing of its own. It must not claim the fluid explains it: P10 says it does not. |
| **fluid3d-river**, **fluid3d-sink** (built here, kept as failures) | Nothing on quantum mechanics. River's README cites Bell (1976) for the Lorentz-ether account of contraction only. All matter is "waves of the fluid with one characteristic speed". | A classical local field theory with one signal speed. | Out of scope as written. Taken as a complete account of matter it is a local realistic theory and is bound by S ≤ 2. |
| **hydrodynamic-pilot-wave** (added this session by pk-interference) | theory.yaml stance: entanglement = local-hidden-variables, "two walkers are correlated only through waves that have travelled between them (Papatryfonos et al. 2022)". | **Asserts local hidden variables.** | Answers bell.chsh by borrowing `local-hidden-variables` and fails with it. The only row besides local-hidden-variables that is forced to fail today. |
| **pilot-wave**, **superdeterminism**, **leggett-nonlocal-realism**, **local-hidden-variables**, **quantum-theory** | see their READMEs | the five positions | built for these evals |

## The rows that say nothing, by kind

| rows | why they have nothing to say | what follows |
|---|---|---|
| ether-rigid, ether-lorentz, ether-lattice, maccullagh-ether, stokes-dragged-ether, vortex-descartes, polarizable-vacuum, classical-fluid, classical-electrodynamics, lorentz-electron-theory, classical-wave-light, thomson-scattering, rayleigh-jeans | Classical media and fields: light is a wave with a finite speed in a medium, matter is given. No quantum of action (MacCullagh's README: "No charge quantum, no ħ"), no state of two particles. | Out of scope. As complete theories they would be local and bound by 2; none claims to be complete about quanta, so none is failed here. `classical-wave-light` has a sharper problem on single photons: any classical wave gives an anticorrelation parameter α ≥ 1 where 0.12 ± 0.01 is measured (Jacques et al. 2007; in the meta of quantum/delayed-choice, not scored). |
| newton, general-relativity, nordstrom, brans-dicke, einstein-aether (both), conformal-gravity, teves, mond, mond-simple-mu, verlinde-emergent, superfluid-dark-matter, defect-count-gravity, the cosmology rows (lambda-cdm, w0wa-cdm, eds, milne, tired-light, chaplygin-gas, rh-ct, starobinsky-inflation) | Theories of gravity or of the expansion; classical fields on or of spacetime. | Out of scope. |
| quantum-mechanics, dirac, bohr, bohr-lean, moseley, standard-model and its variants (sm-*, qed-*, lattice-qcd, abelian-qcd, scalar-gluon, quark-model-no-colour, strong-phenomenology, su5-gut, susy-*, tribimaximal-mixing, koide, multiple-point-principle), string-theory, loop-quantum-gravity, lqg-linear-dispersion, asymptotic-safety, quantum-hydrodynamics | Quantum theories: their state spaces are tensor products and they contain entanglement in the same way as `quantum-theory`. None has a module for these observables. `bohr` is the exception in substance: the old quantum theory has orbits and no state of two particles. | Out of scope on the board unless they borrow `quantum_foundations`; doing so would be a borrowed cell and would add nothing. Not worth doing for the score; worth a stance line (`entanglement: real-nonlocal-correlations`) in each manifest, which is the owner's of each row to add. |
| thermodynamics, stellar-structure, liquid-drop, newton-sound, nn-spin-independent, regge-simple-pole, drude-free-electron, cauchy-dispersion, linear-response-causality, work-function-rule, indivisible-atom, compton-1923, wien-radiation-law, abraham-rigid-electron, classical-orbital-magnetism, classical-particle | One-domain models. | Out of scope. |

## What this means for "forcing them to have their own results"

1. Only two rows on the board today are *forced to fail* by their own words: `local-hidden-variables` and
   `hydrodynamic-pilot-wave`.
2. `asymmetric-tensor` is the row the owner's sentence is about, and it is **not** a denial of the correlations:
   it asserts them and claims a derivation it does not give. As extracted it is out of scope on every Bell
   eval. The evals are ready for it: `bell.chsh` hands over the four directions and two correlations of the
   source and wants one number. A formula for E(a,b) from the tensor, with its normalisation, would be scored
   against Innsbruck, Delft and Munich on the day it is written.
3. A continuum theory cannot have it both ways. A medium with a maximal signal speed c and no dependence of the
   source on future settings is a local realistic theory: the Delft, NIST and Munich experiments were built so
   that nothing travelling at c can carry the setting across. Such a theory must answer S ≤ 2 (and ratio ≤ 1,
   and ⟨xyyx⟩ ≥ +0.41) and fails. To pass it needs one of: an influence faster than its own waves
   (`pilot-wave`'s price), settings correlated with the source (`superdeterminism`'s price), or a state that is
   not a field in space at all (quantum mechanics' price, which `fluid4d` pays in its P10).
4. Suggested for the lead (not done; these are other owners' paths): add `stances.entanglement` to
   asymmetric-tensor (value `not-addressed` would be wrong: its source addresses it; the nearest allowed value
   is `real-nonlocal-correlations` with the quoted sentence, or a new value such as `claimed-not-computed`),
   to fluid4d (`real-nonlocal-correlations`, "P10: quantum mechanics as it stands") and to the fluid3d rows
   (`not-addressed`).
