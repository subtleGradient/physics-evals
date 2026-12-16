# Wish list: what the popular alternatives would need to be tested on their own ground

The board tests a theory only where an eval exists. For the popular alternatives added on
2026-12-15 (`string-theory`, `loop-quantum-gravity`, `lqg-linear-dispersion`, `w0wa-cdm`,
`asymptotic-safety`, `starobinsky-inflation`, `susy-mssm`, `susy-mssm-tree`, `conformal-gravity`) most cells
are either borrowed from the status quo (and so cannot favour anybody) or out of scope. This file lists, per theory, the evals
that would let it shine or fail, and the data each needs. "Here" means already in this repository.

Nothing in this file has been checked against the papers it names; the references are from memory.

| theory | eval that would test it | data needed | status |
|---|---|---|---|
| string-theory | superpartner mass limits against a declared naturalness expectation | ATLAS and CMS simplified-model exclusion limits (HEPData tables: gluino, stop, electroweakino) | not here |
| string-theory | short-range inverse-square law (large extra dimensions) | Eot-Wash Yukawa exclusion curve, strength against range (Kapner et al. 2007; Lee et al. 2020) | not here |
| string-theory | collider limits on the fundamental scale M_D and on Kaluza-Klein gravitons | ATLAS/CMS monojet and dilepton-resonance limits | not here |
| string-theory | swampland bound on the dark-energy equation of state, |V'|/V >= c | DESI DR2 BAO and the supernova compilations (here); needs the conjecture's constant c fixed by its authors first | data here, prediction not sharp |
| string-theory | tensor-to-scalar ratio (large-field inflation is disfavoured) | BICEP/Keck 2018 posterior on r (here only as a Planck limit in `cosmology/planck2018-primordial`) | partly here |
| string-theory | cosmic superstrings: stochastic gravitational-wave background | NANOGrav 15-year and LVK limits on the string tension G mu | not here |
| string-theory, loop-quantum-gravity | black-hole entropy S = A/4 | none exists | no data |
| loop-quantum-gravity | suppression of CMB power at the largest angles (loop quantum cosmology bounce) | Planck 2018 low-multipole TT spectrum, l = 2 to 30, with its covariance | not here |
| loop-quantum-gravity, lqg-linear-dispersion | helicity-dependent dispersion (birefringence), the form Gambini and Pullin derived | polarization of distant gamma-ray bursts and of the Crab nebula (INTEGRAL, IXPE) | not here |
| lqg-linear-dispersion | time of flight at higher energy | LHAASO GRB 221009A photon arrival times (limit on the linear scale of about ten Planck energies) | not here; would turn TENSION into a clear verdict |
| loop-quantum-gravity | black-hole ringdown: echoes, area-quantization lines | LVK GWTC ringdown posteriors | not here |
| w0wa-cdm | the full claim: BAO with a CMB prior and supernovae | a compressed CMB likelihood (shift parameter, acoustic scale, baryon density, with covariance) instead of the acoustic angle alone; DESI DR2 is here | partly here |
| w0wa-cdm | growth of structure, which distinguishes dark-energy models with the same background | redshift-space distortion f sigma_8(z) compilation; DES/KiDS S_8 | not here |
| w0wa-cdm | an out-of-sample test | DESI DR3 when released; the fit here is in sample | future |
| asymptotic-safety | the Higgs mass at the precision of the claim | here (`particle/higgs-mass`); the implementation needs three-loop running and two-loop matching to be fair to a 1 GeV prediction | data here, calculation truncated |
| asymptotic-safety | the top mass (about 171 GeV) and the Abelian gauge coupling from the fixed point (Eichhorn and Held 2018) | PDG top mass (here as a constant); needs an eval `particle/top-mass` that forbids `m_t` | cheap to add |
| starobinsky-inflation | spectral index and tensor ratio | here (`cosmology/planck2018-primordial`); a tighter r from BICEP/Keck 2018 and, later, LiteBIRD or CMB-S4 (the prediction r of about 0.004 is a target of both) | here; sharper data wanted |
| susy-mssm | superpartner searches | as for string-theory, first row | not here |
| susy-mssm | gauge-coupling unification: alpha_s(M_Z) predicted from alpha and sin^2(theta_W) | PDG values (alpha_s and the weak mixing angle; partly here) ; this is where supersymmetric unification shines and the Standard Model alone fails | cheap to add |
| susy-mssm | proton decay | Super-Kamiokande lifetime limits, p -> e+ pi0 and p -> K+ nu | not here |
| susy-mssm | dark matter direct detection | LZ and XENONnT spin-independent limits against mass | not here |
| susy-mssm | electron electric dipole moment | ACME II and JILA limits | not here |
| susy-mssm | Higgs couplings (decoupling limit against light second doublet) | ATLAS+CMS signal strengths per channel | not here |
| conformal-gravity | rotation curves on its author's terms (mass-to-light ratio free per galaxy, his photometry) | the 111-galaxy sample of Mannheim and O'Brien with their adopted distances and scale lengths; SPARC is here and is what the row is scored on | partly here |
| conformal-gravity | the rest of the theory: lensing by the linear potential, clusters, its cosmology without deceleration, the speed and polarizations of its gravitational waves | supernova evals and GW170817 are here; the theory's answers are not implemented (its cosmology and wave sector are contested and were not written from memory) | data here, theory not written |
| f(R) (Hu-Sawicki; not implemented) | screened fifth force | Cepheid against tip-of-the-red-giant-branch distances in screened and unscreened hosts (Jain et al. 2013); cluster abundance; f sigma_8(z) | not here |
| koide (not implemented) | the tau mass from the electron and muon masses | PDG tau mass (here as the constant `m_tau`); needs an eval `particle/tau-mass` that forbids `m_tau`. The relation gives 1776.97 MeV against a measured 1776.93 +- 0.09 (numbers from memory) | cheap to add |

## The three cheapest additions

1. **`particle/tau-mass`** (forbid `m_tau`; inputs: the particle name). One case, data already in
   `data/pdg-2025`. It would put the Koide relation on the board, and every other theory would abstain.
2. **`particle/top-mass`** (forbid `m_t`). One case. Tests the asymptotic-safety claim for the top mass
   and any theory of flavour.
3. **`particle/unification-alpha-s`**: given alpha, the weak mixing angle at M_Z and the particle content,
   predict alpha_s(M_Z) under the hypothesis that the three couplings meet. Supersymmetric unification
   gives a value near the measured one at one loop; the Standard Model's particle content gives about
   0.07. This is the one place where low-energy supersymmetry made a quantitative prediction that
   worked, and it is fair to have it next to the superpartner limits, where it did not.

## A caution about fairness in both directions

A row that borrows general relativity everywhere and passes is not evidence for the theory; the
board draws those cells as identical to the status quo's for that reason. The same holds for the
cosmology cells of `string-theory`, `loop-quantum-gravity` and `asymptotic-safety`: they are flat
Lambda-CDM with the status quo's fitted inputs, borrowed so that no theory is asked to predict numbers
the status quo is allowed to fit. Equally, a row that is out
of scope on most of the board is not evidence against it. For string theory and loop quantum
gravity in particular, the honest summary of this board is: **no eval here can tell them from general
relativity, and the data that could are not in the repository.**
