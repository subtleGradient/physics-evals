# quantum/bell-nist-published — the NIST 2015 result from the counts in the paper (shown, not counted)

**What is asked.** As in [bell-nist-raw](../bell-nist-raw/README.md): one detector per side, click or no click,
nothing post-selected; given the source and the apparatus as published, what is
R = P(++|ab) / [P(+0|ab′) + P(0+|a′b) + P(++|a′b′)]? Local realism requires R ≤ 1.

**Data.** Table I of Shalm et al. prints, for five pulses per trial, N(++|ab) = 6378 and
N_stop = 12127, the sum of that count and the three terms of the bound. So R = 6378 / 5749 = 1.109 ± 0.020
(counting errors). This is the dataset the paper analyses, "where the experiment was most stable and best
aligned", and the one to which the published state, angles, efficiencies and backgrounds belong.

**What the theories score.**

| theory | answer | verdict |
|---|---|---|
| status-quo, quantum-theory (pilot-wave, superdeterminism borrow it) | 1.096 | PASS, 0.7σ |
| local-hidden-variables | 1 | FAIL, 5.4σ on this Gaussian scale (the paper's own test gives p = 5.9 × 10⁻⁹) |

**Why it is not counted.** One number; and the measured ratio was in front of the author before the status
quo's answer was computed. Read together with `bell-nist-raw`: the published parameters predict the published
dataset (1.096 against 1.109 ± 0.020) and over-predict the six other runs (1.02 to 1.11), all of which are
above 1.

**Known weaknesses.** The trials per setting pair are not printed and are taken as equal. The other
aggregations of Table I (1.123, 1.114, 1.081 for one, three, seven pulses) are nested subsets of the same
trials and are not separate cases; the quantum answer is 1.10 for each, and the seven-pulse value is one
standard deviation low.
