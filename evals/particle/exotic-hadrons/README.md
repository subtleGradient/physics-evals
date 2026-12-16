# particle/exotic-hadrons (a slot: no row answers yet)

**What is asked.** The mass of each of eleven hadrons whose decays show at least four or five
quarks: the χ_c1(3872), the doubly charmed T_cc(3875)⁺, the charged charmonium-like
T_cc̄1(3900)⁺ and T_cc̄(4020)⁺ (once called Z_c), four hidden-charm pentaquarks P_cc̄(4312, 4380,
4440, 4457)⁺, two with strangeness P_cc̄s(4338, 4459)⁰, and the all-charm T_ccc̄c̄(6900)⁰. A theory
is told the minimal quark content, the charge, the measured quantum numbers ("?" where the PDG has
none), which of the listed states of that content is meant (counted from the lightest), and the
masses and quantum numbers of 25 ordinary hadrons it might want as building blocks.

**Why this is what a theory can be asked.** The HEPData records in the upload folder
(`04_hepdata-exotic-hadrons-glueballs`) are invariant-mass spectra and production rates: the
J/ψπ± spectrum at 4.26 GeV with the Z_c(3900) peak, the J/ψp spectrum with the three narrow
pentaquarks, the D⁰D⁰π⁺ spectrum with the T_cc. Turning a spectrum into "a state at a mass"
needs a line shape and a background, which is the experiments' reduction and is kept: the eval
uses the PDG's masses. Asking for a production rate would need a theory of hadron production
in b decays or proton collisions, which no row has. Mass, from quark content and quantum numbers,
is the one number every kind of theory of these states (hadron molecules, compact tetraquarks,
lattice QCD, or a different account of matter altogether) claims to give.

**Data.** Everything is read by [data/pdg-exotics/extract.py](../../../data/pdg-exotics/extract.py)
from the PDG's 2025 database and mass table; nothing is typed except the quark content and
charge of each state, which the database does not hold (it even has the charge of two of them
wrong) and which were read off the final states named in the PDG 2026 listings, with the
strings checked by `check_valence.py` (15 of 15 found).

**An observation, not a theory** (`checks/threshold_table.py`; the threshold is chosen *using*
the measured mass, so this is a description of the data and predicts nothing):

| state | mass (MeV) | nearest threshold of two ordinary hadrons with its quarks | mass − threshold (MeV) |
|---|---|---|---|
| χ_c1(3872) | 3871.64 ± 0.06 | D⁰ D̄*⁰, 3871.69 | −0.05 |
| T_cc(3875)⁺ | 3874.74 ± 0.10 | D⁰ D*⁺, 3875.10 | −0.36 |
| T_cc̄1(3900)⁺ | 3887.1 ± 2.6 | D⁺ D̄*⁰, 3876.51 | +10.6 |
| T_cc̄(4020)⁺ | 4024.1 ± 1.9 | D*⁺ D̄*⁰, 4017.11 | +7.0 |
| P_cc̄(4312)⁺ | 4311.9 +7.0 −0.9 | Σ_c⁺ D̄⁰, 4317.49 | −5.6 |
| P_cc̄s(4338)⁰ | 4338.2 ± 0.8 | Ξ_c⁺ D⁻, 4337.37 | +0.8 |
| P_cc̄(4380)⁺ | 4380 ± 30 | Σ_c(2520)⁺ D̄⁰, 4382.24 | −2.2 |
| P_cc̄(4440)⁺ | 4440 +4 −5 | Σ_c⁺ D̄*⁰, 4459.50 | −19.2 |
| P_cc̄(4457)⁺ | 4457.3 +4.0 −1.8 | Σ_c⁺ D̄*⁰, 4459.50 | −2.2 |
| P_cc̄s(4459)⁰ | 4458.8 +6.0 −3.1 | Ξ_c′⁺ D⁻, 4447.86 | +10.9 |
| T_ccc̄c̄(6900)⁰ | 6914 ± 11 | J/ψ J/ψ, 6193.80 | +720 |

Ten of the eleven lie within 20 MeV of a threshold and six within 6 MeV. With 25 hadrons there
are several thresholds per quark content, 50 to 150 MeV apart, so one near miss would mean
little; ten is far more than that spacing would give by accident (not quantified here). That is
the regularity a theory has to explain. It does not
say which thresholds carry a state (D D̄ and Λ_c D̄ do not), nor on which side the state sits.

**Results (2026-12-15).** No row answers. The status quo declines: QCD permits four- and
five-quark colour singlets, which is a statement about existence; the masses are a lattice
problem with open decay channels, and nothing of that kind is run or typed here. The 1964 quark
model (`quark-model-no-colour`) has no observable for this; taken literally it says these states
do not exist, which a mass eval cannot score. A row that answered with "threshold minus a few
MeV" for hand-picked thresholds would be the table above with a theory's name on it; none was
built.

**What is honest to claim.** Nothing about any theory. The eval records that hadrons outside
the quark–antiquark and three-quark scheme exist and where, and that no theory on this board,
the status quo included, predicts their masses. That is a gap in the board, stated as one.

**Who is favoured by this eval existing.** Nobody yet. When a row answers: the table of
ordinary hadrons among the inputs makes life easy for theories that build these states out of
hadrons, and the ordinal (which presumes the listed states are the lightest that exist) favours
theories that predict few states.

**Known weaknesses.** Near-threshold "masses" depend on the assumed line shape by more than
their errors (first entry of `theory_laden`). The errors span a factor of 500; one case
(χ_c1(3872), ±0.06 MeV) will dominate any χ². Quantum numbers are missing for seven of the
eleven. Widths, which discriminate between pictures better than masses do, are not asked. The
2025 database is one edition behind the listings in the upload folder (two more all-charm states
and a P_cc̄s(4459) mass 7 MeV higher).

**Selftest (2026-12-15).** noise: FAIL, closeness 5%. oracle: PASS at 100% and flagged
`lookup-like`. Mutation detected (χ²/dof 25). Provenance verified (3 files).
