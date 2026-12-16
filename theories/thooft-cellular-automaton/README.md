# thooft-cellular-automaton

G. 't Hooft, "The Cellular Automaton Interpretation of Quantum Mechanics", arXiv:1405.1548
(`~/Uploads/01b_arxiv-outsider-toes/thooft-cellular-automaton/src__1405.1548.pdf`). Written by Claude (context
th-outsider), 2026-12-15.

**Nothing in this repository tests this programme.** The row is out of scope on every eval and borrows
nothing. It is separate from [`superdeterminism`](../superdeterminism/) (added by the helper pk-bell) only
because 't Hooft's version makes one statement more, and that statement deserves to be on record.

## What it says that the generic superdeterminism row does not

Section 5.8, p.79: "Our theory comes with a firm prediction: Yes, by making good use of quantum features, it
will be possible in principle, to build a computer vastly superior to conventional computers, but no, these
will not be able to function better than a classical computer would do, if its memory sites would be scaled
down to one per Planckian volume element (or, in view of the holographic principle, one memory site per
Planckian surface element), and if its processing speed would increase accordingly, typically one operation
per Planckian time unit of 10⁻⁴³ seconds. Such scaled classical computers can of course not be built, so that
this quantum computer will still be allowed to perform computational miracles, but factoring a number with
millions of digits into its prime factors will not be possible – unless fundamentally improved classical
algorithms turn out to exist."

This is a falsifiable statement about the future: a fault-tolerant quantum computer that factors a
million-digit number would refute it. Nothing built so far comes near, and no eval here can hold it.

## The Bell tests filed with it

The folder's two test papers are loophole-free and cosmic Bell tests. They do not test superdeterminism: a
theory in which the settings are correlated with the hidden state passes any Bell test by construction.
What they do is push the required correlations back in time (to the random number generators, to human
choices, to light from distant quasars). Those experiments are scored in `evals/quantum` (`bell-chsh`,
`bell-nist-raw`, `bell-munich-raw`, `bell-human-choices`); the row that answers them with borrowed quantum
statistics is `superdeterminism`, and this row does not repeat the borrowing.
