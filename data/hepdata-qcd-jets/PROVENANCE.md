# HEPData tables for the jet evals of the particle pack (owner: pk-qcd)

Every file here is a byte-identical copy of a file under `~/Uploads/03_hepdata-gluons-jets-alphas/`
(HEPData's JSON export of one table, licence CC0) or a member extracted unmodified from
`~/Uploads/13_pythia8318-rivet4.1.5-sources/sources/rivet-4.1.5.tar.gz` (Rivet's reference data, which are
HEPData records in YODA form).  Nothing was typed or edited.  The sha256 of each file is in the eval.yaml
that reads it and is verified by `./pe selftest`.

| file here | copied from | used by |
|---|---|---|
| ins315954_L3_1991_Table-1.json | 03_.../ins315954_L3_1991_A-Test-of-QCD-based-on-three-jet-events-from/001_Table-1.json | particle/three-jet-angular |
| ins301659_DELPHI_1991_Table-1.json | 03_.../ins301659_DELPHI_1991_Experimental-study-of-the-triple-gluon-vertex/001_Table-1.json | particle/colour-factors |
| ins333127_ALEPH_1992_Table-1.json | 03_.../ins333127_ALEPH_1992_Evidence-for-the-triple-gluon-vertex-from-mea/001_Table-1.json | particle/colour-factors |
| ins440051_ALEPH_1997_Table-1.json | 03_.../ins440051_ALEPH_1997_A-measurement-of-the-QCD-colour-factors-and-a/001_Table-1.json | particle/colour-factors |
| ins552446_OPAL_2001_Table-1.json | 03_.../ins552446_OPAL_2001_A-simultaneous-measurement-of-the-QCD-colour/001_Table-1.json | particle/colour-factors |
| ins552446_OPAL_2001_record.json | same directory, record.json (its abstract gives +-0.13 where the table gives +-0.25 for the statistical error of C_F) | documentation only |
| ins263579_JADE_1988_Table-2.json | 03_.../ins263579_JADE_1988_Experimental-Investigation-of-the-Energy-Depe/002_Table-2.json | particle/three-jet-rate-running |
| ins283783_OPAL_1990_Table-1.json | 03_.../ins283783_OPAL_1990_A-Study-of-Jet-Production-Rates-and-a-Test-of/001_Table-1.json | particle/three-jet-rate-running |
| ins315954_L3_1991_record.json | same directory, record.json (abstract, journal reference, table captions) | documentation only |

Not used, and why:

- ins317142 (OPAL 1991, distributions of x2 and of the Ellis-Karliner angle at parton level): the record does
  not carry the three-jet selection (jet algorithm, resolution cut, cut on x1) and the paper is not on this
  machine.  A lowest-order spin-1 calculation with a cut on the smallest scaled pair mass reproduces the shape
  only roughly for any cut tried, so the selection cannot be guessed; an eval would have needed a cut from
  memory.  Three of its x values are also misprinted in the record (0.9075 between 0.7725 and 0.8425; 0.8778;
  0.7325 after 0.7025 in steps of 0.035).
- ins282845 (TASSO 1990, orientation of three-jet events) and ins177210 (JADE 1982, four-jet structure): the
  tables in the record are empty.

## Other sources for the strong interaction that were looked at and not used

- `~/Uploads/09_lhapdf-parton-distributions` (CT18NNLO, MSHT20nnlo_as118, NNPDF40_nnlo_as_01180, PDF4LHC21_40;
  320 MB of grids): no eval was built.  The grids are fits, not measurements.  The momentum sum rule is imposed
  on every one of them as a constraint, so checking it tests nothing.  The dependence of a grid on the scale Q
  is next-to-next-to-leading-order QCD evolution by construction, so asking a theory to carry a distribution
  from one scale to another would compare it with QCD, not with data.  What the grids could honestly supply is
  a fitted number at one scale with the spread between fitting groups as its error (for example the fraction
  of the proton's momentum carried by gluons), in the way particle/alpha-s-running uses fitted couplings; no
  theory on the board predicts such a number from first principles, and PDF4LHC21 is a combination of the
  other three, so the four sets are one dataset.  The measured structure functions themselves (HERA, fixed
  target) are not in the upload folder; they are what an eval of scaling violations needs.
- The deep-inelastic and hadron-collider jet records of `03_hepdata-gluons-jets-alphas` (H1, ZEUS, ATLAS, CMS:
  inclusive jet and dijet cross sections, 358 of the 539 tables in the folder's 67 records): not used.  Predicting them needs the
  parton distributions above and next-to-leading-order matrix elements; nothing of that is computed here.
- Quark-jet and gluon-jet multiplicities and fragmentation functions (OPAL, DELPHI, ALEPH, CLEO; 91 tables in
  20 records): the ratio of gluon-jet to quark-jet multiplicity tends to C_A/C_F = 9/4 only asymptotically, and
  the one ratio looked at (OPAL 1991, ins316872: 1.02 +- 0.04 (stat) +0.06 -0 (syst)) is nowhere near it at the Z;
  what is measured depends on the jet definition, and no honest lowest-order answer was found to ask for.
- Direct-photon spectra of Upsilon decays (CLEO, ARGUS, Crystal Ball): the tables with spectra are empty in
  the records; the fitted alpha_s values are single numbers at 5 to 10 GeV that particle/alpha-s-running
  could take as further cases (not added: it is another helper's eval).
