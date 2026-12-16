# HEPData tables for the jet evals of the particle pack (owner: pk-qcd)

Every file here is a byte-identical copy of a file under `~/Uploads/03_hepdata-gluons-jets-alphas/`
(HEPData's JSON export of one table, licence CC0) or a member extracted unmodified from
`~/Uploads/13_pythia8318-rivet4.1.5-sources/sources/rivet-4.1.5.tar.gz` (Rivet's reference data, which are
HEPData records in YODA form).  Nothing was typed or edited.  The sha256 of each file is in the eval.yaml
that reads it and is verified by `./pe selftest`.

| file here | copied from | used by |
|---|---|---|
| ins315954_L3_1991_Table-1.json | 03_.../ins315954_L3_1991_A-Test-of-QCD-based-on-three-jet-events-from/001_Table-1.json | particle/three-jet-angular |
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
