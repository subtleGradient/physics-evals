# quantum/delayed-choice-single-photon-2006 (shown, not counted)

**What is asked.** Single photons from one colour centre in diamond enter a two-path interferometer 48 m
long. After a photon has passed the first beam splitter, a random number decides whether the paths are
recombined. Three numbers: how often both detectors fire together when the paths are kept apart
(α, relative to chance); the visibility of the interference when they are recombined; the visibility
when they are not.

**Why this eval.** The owner asked for the double-slit experiment. The uploads hold double-slit data only
as images and figures. This experiment is the same question put more sharply (two paths, one quantum at
a time, which-path or interference chosen after the fact), and its results are printed as numbers.

| number | measured (printed) | quantum theory | classical wave | particle on one path |
|---|---|---|---|---|
| α (paths apart) | 0.12 ± 0.01 | 0 | ≥ 1 | 0 |
| visibility, paths recombined | 0.94 (no error printed) | 1 | 1 | 0 |
| visibility, paths apart | 0 (port probabilities 0.50 ± 0.01) | 0 | 0 | 0 |

Each classical picture gets one column right and the other wrong. That a classical wave has α ≥ 1 is the
paper's own statement (p.2, Eq. 1).

**Error model, and why the eval is not counted.** The measured α is 0.12 and not 0 because the diamond
also emits background light; the visibility is 0.94 and not 1 because the two beams do not overlap
perfectly. The paper says so in words and gives no numbers from which a theory could compute either. So
the eval uses an allowance of 0.1 on each number, set by the builder, and tells 0 from 1 and nothing
finer. An error model chosen by someone who knew the numbers is not counted: `counts: false`.

**Weaknesses.** Three typed numbers; the interference curve is a figure; the allowance is ours; no input
on which an answer should depend, so no probe.

**What a classical continuum model of space has to say.** If light is a wave in the medium and a detector
fires with a probability set by the local intensity, the two detectors fire independently and α ≥ 1: the
model must explain a measured α of 0.12. If light is a localised disturbance that takes one path, it must
explain a visibility of 0.94 that appears when the paths are recombined after the disturbance is already
inside. A model with both a guiding wave and a localised quantum (as in pilot-wave theory) can give all
three numbers; it then has to say what the empty branch of the wave is made of.
