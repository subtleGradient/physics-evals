"""Bell and GHZ tests: not answered since 0.3.

P = https://github.com/lilalittle/asymmetric-tensor/blob/1e07bee2e765b237301ef8e69491dc4f3957f010/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex

The author asserts that the correlations of an entangled pair come from "a continuous loop" whose integration limits
are redefined by either detector, and calls Bell's theorem "a geometric category error" (P#L2267, in the section he
labels "a theoretical roadmap", P#L2215).  No formula that yields a number is printed.

Version 0.2 answered these evals anyway: it read the manuscripts' deterministic eigenstates (P#L1893-L1926) and the
speed limit c of every wave (P#L839-L844) as a local model, and gave Bell's linear correlation, the numbers of
theories/local-hidden-variables.  That answer contradicts the one claim the author makes here, and its numbers are
another theory's; it was removed on 2026-12-20 (docs/DECOMPOSITION.md: a row narrows to what its core concept covers).
The 0.2 module is kept in git history (and its reasoning in README.md, "The Bell tests").
"""
from pe_theory import Abstain, observable

LOOP = ("todo: a formula for the correlation of an entangled pair from the author's 'continuous loop' (Preprint L2267, a roadmap "
        "entry), and how a change of one detector reaches the other across a space-like separation when every wave of the "
        "medium travels at c")


@observable("bell.correlations")
def bell_correlations(inputs, ctx):
    raise Abstain(LOOP)


@observable("bell.ch_ratio")
def bell_ch_ratio(inputs, ctx):
    raise Abstain(LOOP)


@observable("bell.correlation_scan")
def bell_correlation_scan(inputs, ctx):
    raise Abstain(LOOP)


@observable("ghz.fourth_correlation")
def ghz_fourth_correlation(inputs, ctx):
    raise Abstain(LOOP)
