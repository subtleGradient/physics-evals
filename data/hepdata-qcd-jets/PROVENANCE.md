# HEPData tables on jets in electron-positron annihilation (colour factors, jet rates)

Ten files copied byte for byte from the owner's upload `~/Uploads/03_hepdata-gluons-jets-alphas/`
(one folder per INSPIRE record, tables in HEPData's JSON layout, plus `record.json` with the abstract).
Nothing was typed by hand and nothing is from memory; journal references are the ones printed in each
`record.json`. The sha256 of every file is in the eval.yaml that uses it.

| file here | folder and file in the upload | what it holds | used by |
|---|---|---|---|
| `ins301659_delphi_1991_Table-1.json` | `ins301659_DELPHI_1991_…/001_Table-1.json` | N_C/C_F and T_R/C_F from four-jet events, one row ("Data from P 474") | particle/colour-factors |
| `ins333127_aleph_1992_Table-1.json` | `ins333127_ALEPH_1992_…/001_Table-1.json` | N_C/C_F and T_F/C_F from four-jet events, one row | particle/colour-factors |
| `ins440051_aleph_1997_Table-1.json` | `ins440051_ALEPH_1997_…/001_Table-1.json` | "Fit A": coupling, C_A/C_F, n_f T_F/C_F, a column "NF" = 5.67, T_F/C_F | particle/colour-factors |
| `ins511099_delphi_2000_Table-7.json` | `ins511099_DELPHI_2000_…/007_Table-7.json` | C_A/C_F from scaling violations of gluon and quark jets ("Data from P 23 (C=PREPRINT)") | particle/colour-factors |
| `ins552446_opal_2001_Table-1.json` | `ins552446_OPAL_2001_…/001_Table-1.json` | alpha_s, C_A, C_F from four-jet events ("Data from P 19 (C=PREPRINT)") | particle/colour-factors |
| `ins552446_opal_2001_record.json` | `ins552446_OPAL_2001_…/record.json` | the record, with the paper's abstract | particle/colour-factors |
| `ins263579_jade_1988_Table-2.json` | `ins263579_JADE_1988_…/002_Table-2.json` | three-jet fraction at 22, 30, 34.6, 38, 44 GeV for eight values of y_cut ("Data from T 2,F 2") | particle/three-jet-rate-energy |
| `ins299833_opal_1991_Table-1.json` | `ins299833_OPAL_1991_…/001_Table-1.json` | jet fractions at the Z, E0 recombination scheme, fourteen values of y_cut ("Data from T 1,F 1") | particle/three-jet-rate-energy |
| `ins298078_l3_1990_Table-1.json` | `ins298078_L3_1990_…/001_Table-1.json` | jet fractions at the Z, thirteen values of y_cut ("Data from T 1") | particle/three-jet-rate-energy |
| `ins283783_opal_1990_Table-1.json` | `ins283783_OPAL_1990_…/001_Table-1.json` | jet fractions at the Z from OPAL's first data ("Data from T 1") | particle/three-jet-rate-energy (shown, not scored) |

Notes for whoever re-reads these.

- **OPAL 2001, C_F.** The table prints a statistical error of 0.25 on C_F. The abstract in
  `record.json` prints "CF = 1.34 +/- 0.13 (stat.) +/- 0.22 (syst.)" and "CA = 3.02 +/- 0.25 (stat.)".
  The eval uses 0.13 and says so.
- **ALEPH 1997, the column "NF".** Value 5.67 with its error hidden; 1.63/5.67 = 0.29, the value in the
  column headed T_F/C_F. Not understood and not used.
- **JADE 1988.** One unlabelled error per number. The record's comment: "The net effect of corrections
  for detector resolution, acceptance, and initial state radiation is small". The record lists the
  energies as 22.0 to 44.0 GeV; the abstract speaks of 22 to 46.7 GeV, so the last point is an average
  over a range of energies whose limits are not in the record.
- **Units.** JADE, OPAL 1991 and L3 print percent; OPAL 1990 prints fractions.
- **Not vendored, and why.** The OPAL 1991 record ins317142 (three-jet energy fractions and the
  Ellis-Karliner angle, the gluon-spin measurement) has the points but not the event selection; three of
  its x values are also out of sequence (0.7325, 0.9075, 0.8778 where the spacing requires 0.7375, 0.8075,
  0.8775). No eval uses it until the paper is on the machine.
