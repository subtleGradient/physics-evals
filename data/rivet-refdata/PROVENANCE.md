# Reference data shipped with Rivet (owner: pk-qcd)

| file here | what it is | from |
|---|---|---|
| `OPAL_2001_I552446.yoda.gz` | reference histograms of the Rivet analysis of OPAL, Eur. Phys. J. C 20 (2001) 601: four-jet angles at parton level | member `rivet-rivet-4.1.5/analyses/pluginLEP/OPAL_2001_I552446.yoda.gz` of `~/Uploads/13_pythia8318-rivet4.1.5-sources/sources/rivet-4.1.5.tar.gz` (sha256 30de475ca9f04aac0bcc003ded26a2d72fe7dcdace0979e603bcdf6f16a747a2), extracted unmodified |
| `OPAL_2001_I552446.info` | the analysis description: energy 91.2 GeV, Durham algorithm with y_cut = 0.008, parton level; its to-do list says "Get data from HepData when available (so far just read off the plots)" | same directory of the archive, unmodified |

The histograms carry no uncertainties (every error field is zero): the values were read off the
paper's figures by the author of the Rivet analysis. `evals/particle/four-jet-angles` therefore
uses an error model of its own and is not counted.

The jet selection (exclusive Durham jets at y_cut = 0.008, jets above 3 GeV, exactly four) and the
definitions of the four angles were read from `OPAL_2001_I552446.cc` in the same archive (not
vendored: it is program code under Rivet's licence). The definitions are written out in the eval's
`eval.yaml`.

Rivet: C. Bierlich et al., "Robust Independent Validation of Experiment and Theory: Rivet version 3",
SciPost Phys. 8, 026 (2020) (citation from memory, unchecked; the version used is 4.1.5).
