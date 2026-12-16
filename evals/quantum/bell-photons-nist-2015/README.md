# quantum/bell-photons-nist-2015

**What is asked.** A source emits photon pairs in the state 0.961|HH⟩ + 0.276|VV⟩. Two stations 185 m apart
each set a polarizer to one of two angles, chosen at random while the photons are in flight, and record
a click or no click in every trial. With the state, the angles, the detection efficiencies (75 %) and the
background rates as inputs: the Clauser–Horne ratio

    R = P(++|ab) / [ P(+0|ab′) + P(0+|a′b) + P(++|a′b′) ].

Any local realistic model has R ≤ 1, with no assumption about undetected photons: a trial without a
click is an outcome like any other.

**Data.** NIST's own counts per setting pair, from the spreadsheets of its public deposit
([data/nist-bell-2015/](../../data/nist-bell-2015/PROVENANCE.md)). For the published run and the paper's
five-pulse aggregate, of 182 million trials: N(++|ab) = 6541, N(+0|ab′) = 2891, N(0+|a′b) = 2899,
N(++|a′b′) = 108, so **R = 1.109 ± 0.020** (counting error): 5.5 standard deviations above 1.

The deposit has five earlier runs from the same two days. Their R (same aggregate) is 1.027 ± 0.018,
1.041 ± 0.024, 1.022 ± 0.018, 1.019 ± 0.018 and 1.045 ± 0.018: all above 1, each by less than 3σ. They are
not scored, because the inputs are the paper's and the paper says the earlier runs had other
configurations and that the last was the best aligned. That choice was made after seeing these numbers;
`eval.yaml` says so.

**What could not be done.** The owner asked for coincidences counted from the raw data. The raw time tags
are not in the supplied folder; the one processed file is a run NIST marks as bad and holds no clicks.
The counts are NIST's.

**Error model.** Counting only. The uncertainty of the inputs is handed to the theory, which may state
the uncertainty of its own answer; a bound does not depend on the inputs. The prior is logarithmic.

**Weaknesses.**
- One number.
- The inputs are design values, and the paper says the realised settings varied from pulse slot to
  pulse slot. A quantum calculation with these inputs is therefore approximate in a way nobody has
  quantified; it passing or failing by one or two sigma means little.
- The run scored is the one the authors published, chosen by them as the best.

**What a classical continuum model of space has to say.** The same as for the atoms: a local medium with
free settings has R ≤ 1 whatever its waves do and however its detectors fire, since this inequality needs
no fair-sampling assumption. A model that describes light as a classical wave in the medium and detection
as a threshold process is a local model of exactly the kind this experiment was built to exclude. It has
to state its R for these inputs.
