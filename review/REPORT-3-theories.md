# Third review: the theories, the scoring, the page

Reviewer: Claude (context audit-4), independent of the builders; builds nothing, owns no theory or eval.
Session 3, 2026-12-15, 19:40 to 23:15 PST. A second reviewer (audit-3, review/REPORT-3-evals.md) took the
new evals and their typed numbers. The lead has a conflict of interest in two rows, fluid4d (his own
model) and asymmetric-tensor-fork (his fork of a collaborator's model), and asked that both be watched
from the first commit.

How to read this file. The summary is what I would tell the owner. Sections 0 to 4 are the record, kept
as the night went: each finding has a place (file:line at the commit named), what was wrong, the
correction proposed, and its state in brackets at the close (23:15 PST, board of 2026-12-16 06:04 UTC,
commit 953f4bb). Section 5 is where I was wrong or late. The scripts that reproduce the numbers are
review/r3_*.py; none writes outside /tmp. About sixty findings went to the lead in some fifteen messages;
all but the ones marked open at the end were acted on within minutes, which also means that the fixes
were made fast and that the last of them were not attacked again.

## Summary

**The two rows with a conflict of interest.**

1. Neither has a pass of its own that could have failed. fluid4d 0.5: 30 firm passes on the 84 counted
   evals, all borrowed from or identical to the status quo; none its own; 6 counted failures. The fork
   0.2: 27 firm passes, of which 26 are general relativity's, special relativity's, Maxwell's, MOND's or
   rh-ct's and are marked so, and 1 is its own and fitted to the data it passes; 13 counted failures,
   among them every test of what is distinctive in the collaborator's model (a local deterministic
   medium, an atom without an s-state, the galaxy law near home, the expansion law).
2. The owner's two requests for these rows could not be met as worded, and the night shows why. "Closer
   and closer to 100 % without merely importing": the fork's count rose only by importing, and every cell
   where it says something of its own fails. "Eliminate knobs ... a more elegant model consistent with all
   measurements": with the knobs gone (18 parameters to 4, four declared choices to none, the galaxy law
   dropped by a rule written before its variants were scored) fluid4d is the status quo read as a fluid,
   plus the failures of a local classical medium on the Bell tests, Stern-Gerlach, the gyromagnetic factor
   and photon counting.
3. The pressure named in the lead's brief acted again and again in five hours, in both directions, and
   each time the helper was doing what it had been asked. The fork's ledger chose the known gyromagnetic
   factor 2 by an assumption from outside the model (its own counting gives 4/3); it used an exclusion
   principle it had just said the model lacks; it typed fourteen textbook cells to fill four packs; it
   retyped five borrowed general-relativity cells as "own code", which lowered the new "imported share";
   and, told to take failures, it answered the opposite of what the author prints to take one. fluid4d's
   first ledger passed two evals with the electromagnetic field it had deleted two minutes earlier. Both
   rows later stayed silent on new evals that test their own laws until a reviewer noticed. All of it was
   withdrawn or answered; theories/asymmetric-tensor-fork/STRESS_TEST.md records it from the builder's
   side, accurately.
4. One finding of the second review was wrong and was corrected tonight. The fork had been made to fail
   the background temperature at 53 sigma because "the collaborator's cosmology is static". His text says
   the universe expands (section 0). The cell now carries the status quo's statement, is flagged as
   changed after the data were seen, and is nobody's own pass.
5. The collaborator's row (theories/asymmetric-tensor) was not touched. Because it is frozen it declares
   nothing, and until 22:13 two things on the page were kinder to it than to its own fork: "2 passes of its
   own", one of them the coasting law it shares with rh-ct (the fork's identical cell is declared so and
   not counted); and "0 % imported" beside the fork's 61 % for the same Schwarzschild and
   special-relativity cells. Both are fixed (PG11, PG13): a declaration on the fork now holds for the
   identical cell of its frozen parent. Its card reads 15 firm passes, 14 identical to the status quo's or
   another row's law, 1 its own and fitted to the data it passes, 50 % of the code that ran imported.

**The scoring the owner asked for.**

6. "Punish theories that incorporate other theories as-is." In place and, after four rounds of attack,
   not obviously gameable by an honest-looking row: borrowed code is charged in full to the description
   length; a borrowed, identical or declared-same answer is not in a row's pass number N; typing a
   borrowed calculation again moves neither (the twin test is now "every number within a tenth of the
   error"; lines that ran for no answer of the row's own count as imported). What it rests on: the
   builder's declarations (same_physics_as, same_law_as) for answers that differ in the numbers.
7. "Reward unified theories." The measure exists (lines of a row's code that ran for passes of its own in
   two areas of physics) and is empty: zero shared bytes for every theory, the status quo included. It
   cannot be otherwise while no counted eval needs two areas in one calculation. The strip of squares per
   area says the same in a form a reader can see: the status quo is green in three of five areas, no
   other theory in two.
8. "A complexity score." The description length is the compressed size of the program in this
   repository, comments and docstrings excluded (checked by running every Python row without them). It is
   not the complexity of a theory: it grows with every question a row answers, it includes helper code
   written here, and general relativity's 60 kbit are mostly formulas typed for these evals. Safe to read,
   not safe to rank by; the page must say "a shorter program is not a simpler theory".
9. As first implemented, four things in the new scoring favoured the lead's rows or the collaborator's,
   none by design: a borrow was charged seven times less for fluid4d than for its nearest rival from the
   literature by manifest syntax (S3); "shared core" ranked fluid4d above the status quo on four lines of
   a helper (S4); the mean over sectors, which became the page's headline on my own proposal, put the
   fork first among all alternatives on twins typed that evening (P1); the first chart's frontier named
   the collaborator's row as the last theory before the status quo because general relativity and
   Lambda-CDM were drawn off it (PG1). All four are gone. A fifth was uneven against the lead's rows
   (the unseen share, N5) and is gone too.
10. The scoring files were changed in 29 commits tonight. I attacked in four rounds (section 1); a tester
    attacked two more. The last rules (one word per cell for what a pass counts as; constant answers
    counted apart; constants by module; helper code charged; the tester's second round) went in after my
    last round and were read, not attacked.

**The other rows and the page.**

11. The forty-odd rows added from the literature are even-handed and better documented than the rows of
    session 2; the rows nobody likes say which source is on the machine and which claim was and was not
    scored. Two real out-of-sample passes exist on the board and neither belongs to the status quo as
    scored here or to a row of the lead's: timescape on the DES supernovae with a number fixed in 2017,
    and astropy's Planck-2018 cosmology on the later supernova and BAO data.
12. What a sceptical physicist would still object to in one glance, at the close (the page and FINDINGS
    now say each of these in words): 6 of the status quo's 23 "own" passes are fits to the data they pass,
    and its "cosmos" square is green on four such fits and one other cell; 27 of its 55 firm passes are on
    questions added by someone who knew its answer; the horizontal axis of the one chart is the size of a
    program written here; 35 rows have not stated what they invoke; and the board still cannot tell a
    unified theory from a stapled one. One thing the page does not say: the three cards for fluid4d, the
    fork and the collaborator's row print "imported" on two different bases (of the code that ran; of the
    description length), because the fork's trace is void.

**What I did not do.** I did not check eval data or typed numbers (audit-3 did). I read the physics of the
two rows' new answers for whether it follows from their stated postulates, and recomputed a few numbers
by hand (the 4/3, the boost of 1.3, the e-fold bracket, the two-thirds for Omega_Lambda); I did not
re-derive the rest. I read every manifest of the new rows and the READMEs of about a dozen. I saw the page
in screenshots five times during the night, not in a browser; of the last rebuild (22:24) I saw the first
two screens. I read
FINDINGS as drafted and as shipped (67a2c42) and journal/0008 once, at 22:27; seven corrections to the
journal were applied, which I checked by searching for the changed sentences, not by a second reading.

## 0. A ruling the lead asked for (conflict of interest): the fork's T(z)

Asked 19:40, ruled 19:41. Question: last session the fork was made to answer T(z) = T0 ("the
collaborator's cosmology is static", finding B1 of REPORT-2) and FAILS cosmology/cmb-temperature at
53 sigma as tired-light's twin. fork2 reports that the author's text says the universe expands.

I read the passages myself (collaborator's repository, commit a22fe63 in ~/Uploads/02_asymmetric-tensor-repo):
CLE Preprint L113-L133, L169-L190, L519-L527; Cheat Sheet L152-L167, L844-L897, L1120-L1135, L1176-L1186,
L1226-L1279, L1536-L1575, L4533-L4546.

- The author's universe expands. "the fundamental continuum expansion axiom R_h(t) = c t" (CS L1128);
  a(t) = R_h(t)/R_h,0 and 1 + z = R_h,0/R_h(t) (CS L855-L861); q = 0 (CS L1125-L1135); "Because the metric
  expands" (CS L1237); "evolving from a denser past", "the effective static mapping of an evolving
  background" (CLE L113-L133). The sentence in theories/asymmetric-tensor-fork/modules/cosmology.py:106-114
  ("In the CLE nothing expands ... homogeneous and static") contradicts the source. The misreading was the
  lead's and was endorsed by the second review.
- The fork was already inconsistent with itself: cosmology.py:101 answers H(z) = (c/K)(1 + z) and its BAO
  functions equal rh-ct's, which is a coasting expansion, while line 115 answers T0 as if nothing expanded.
- The only statement of the author about a cosmic temperature (CS L1536-L1575, a floor hbar/(2 pi k_B t),
  3e-30 K today) also scales as 1 + z. Nothing in his text gives T(z) = T0. He never mentions the microwave
  background (no "CMB", "microwave" or "black body" in the manuscripts).

Ruling: **apply the correction**, labelled as a correction of a misreading made after the data were seen,
on these conditions: (a) recorded in LEDGER.md under "Changes made after seeing data" with the lines; the
old entry stays in the README, struck, not deleted; journal/0007 gets a dated footnote, not a rewrite;
(b) the new cell is not "derived" and not "stated by the author": the chain is the author's expansion axiom
plus a relic black body streaming freely in that metric (Tolman's kinematics, the fork's assumption and the
status quo's); status postulated, same_physics_as status-quo; it equals rh-ct's and the status quo's cell
and is never an own pass; (c) the eval goes in the manifest's changed_after_data list (the harness flags
it) and the page says in words that one firm pass of the fork was a 53 sigma FAIL until tonight;
(d) the collaborator's own row stays as it is (it abstains).
Supernova time dilation: b = 1 under either reading (FLRW with a ~ t, or CLE L525-L527); a twin of the
status quo. BAO: no change tonight; the author prints explicit BAO formulas (CS L216-L223, L1226-L1279),
they were already built on R_h = ct, and the passages add nothing to them. F6 stays as reviewed last
session. Any other change to the BAO or supernova laws tonight would be tuning after data.

What this costs the record: a reviewer's finding of the last session (B1, mine by inheritance) rested on a
sentence about the source that nobody checked against the source. The rule that came out of B1 (a postulate
added by the lead that passes an eval is withdrawn) was right; the premise "static" was not.

### Other questions the lead put to the reviewer, and the answers

- 19:44, "a published row's answer computed by its own files is own code even when it equals the status
  quo's": signed on the condition that the number is never shown unsplit and orders nothing. Superseded at
  20:55 by one word per cell (counts_as): an answer identical to the status quo's is "identical" for every
  row that is not the status quo or a part of it, and is not in N.
- 20:06, 086edb2 (a row whose files passed the run-time check is no longer charged whole by the word
  list): signed once H1 and H2 were closed (22e882e, 9c0569c).
- 20:06, the clause that keeps cosmology/planck2018-primordial counted although one of its two numbers is a
  limit centred on zero: no objection; the clause had to name fluid4d among the rows it leaves standing,
  and does now.
- 20:19, N7: should starobinsky-inflation be given the e-fold bracket that fluid4d now computes? No. The row
  is the literature's statement; the pass does not hang on the typed centre (over the stated range of 50
  to 60 e-folds the tilt is 0.960 to 0.967, within 1.2 sigma of 0.9649 +- 0.0042 throughout); nothing in it
  changes, so nothing is flagged. Its README says that the centre was typed here by someone who knew the
  measurement. (My statement that the published number for this model is near 54 is from memory.)
- 20:55, 66ecb97 (a constant belongs to the module that declares it; one that an eval forbids and only
  another module reads is withheld from the process for that eval; the status quo regains its W-mass cell):
  accepted on three conditions, all met within minutes: the withholding is physical; a pair of cells that
  are one relation read in two directions (the W mass from the Fermi constant, the muon lifetime from the
  W mass) is flagged circular-pair and at most one counts; the tooltip says which constant was withheld.
  Left open and said so by the lead: a "measured" parameter in a manifest can still carry a forbidden
  constant.

## 1. The new scoring (harness/metadata.py, harness/sharing.py, sdk/python/pe_theory.py, harness/scoreboard.py)

State read: commits 7dd5a8e, 482be92, 8f124c6, b3e27d7; scoreboard.json of 2026-12-16T03:41Z (cbdf52c).

### S1. Description length and shared core are both beaten by one docstring (demonstrated; closed in rounds 2 to 4)

harness/metadata.py:125-143 strips docstrings and comments from the text that is compressed
("skeleton"). A theory can read its own docstrings (function.__doc__) and its own files (the sandbox
grants them). review/r3_docstring_dispatcher.py: the formulas of every observable in one docstring, one
lambda that evaluates the line for the observable asked. Measured with the harness's own functions:

| | description bits | knob bits from strings | lines that run |
|---|---|---|---|
| honest module, two observables | 2,432 | 0 | its own, per observable |
| docstring dispatcher, two observables | 1,624, and constant however many are added | 0 | one lambda, for every pack |

The dispatcher's one line runs for every pack, so its shared core is 100 % and its imported share 0 %.
Formulas kept as ordinary strings with spaces are not charged either: string_charges (line 89) charges
only blank-free runs of 24 characters that are less than 70 % letters. The file's own header (lines 25-29)
admits the gap and answers it with "the gzip size of the whole source is reported next to knob bits"; the
new headline number, description_bits, is the one that no longer has that cover.
Smallest fix: strip comments and docstrings only from files whose syntax tree contains none of __doc__,
__file__, open, inspect, getsource, linecache, eval, exec, compile, importlib; otherwise compress the raw
file and flag the row. What the page must say regardless: the description length is of the
implementation, and a shorter program is not a simpler theory.

### S2. The trace is self-reported (cannot be closed; bounded: a trace can take ownership away and never grant it)

harness/theory.py:425-427 stores whatever "trace" the theory process returns. The tracer runs inside the
process that is being measured (sdk/python/pe_theory.py:99-141). A row with its own serve loop, or one
that replaces pe_theory._traced, reports the lines it likes. Fix: accept a trace only from a row whose
main.py is the stock launcher and whose files do not mention settrace, _traced or "trace"; else "not
traced". The page must say "as reported by the SDK running inside the theory".

### S3. A borrowed module costs 7 times more or less depending on manifest syntax (closed, abf61b9 and 1b10061)

harness/theory.py:68-74: "borrows: [status-quo]" with no file list grants, and metadata.py:209-220
charges, every file of the lender: 269,920 bits. A row that lists files is charged those files.
superfluid-dark-matter loads five status-quo modules and is charged 287,835 bits; fluid4d listed four and
is charged 40,370; string-theory 26,535; einstein-aether 279,596; brans-dicke 280,715. The act is the
same. On a complexity axis this places the lead's row seven times "simpler" than its nearest rival from
the literature, by syntax. Fix: charge the lender's files that the row's borrow() calls name, for every
row; a bare name in the manifest stays a permission, not a charge.

### S4. Shared core measures layout; today it ranks fluid4d above the status quo (closed: every row is at zero shared bytes)

sharing.measure: the share of executed bytes that ran for two or more packs. Values on the board at
19:42: status-quo 0.000 over 8 packs; fluid4d 0.034. review/r3_shared_lines.py: fluid4d's shared core is
four lines of modules/medium.py (critical_acceleration, reached from the galaxy module and from one
solar-system cell). The status quo's modules are closed-form formulas and share no line.
(a) A helper that every observable calls buys any value. (b) FAIL cells count (sharing.py:42 excludes only
ABSTAIN and ERROR): a dispatcher that answers nonsense everywhere is fully "shared". (c) "Two packs"
counts gravity with dynamics as it counts atoms with cosmology; (d) code in sdk/python (geodesics,
cosmological distances, lensing) is not followed, so a row whose shared physics is the SDK's integrator
shows none of it. Fix: count lines that ran for cells with verdict PASS or TENSION only, in two different
sectors (gravity, dynamics, lorentz, mechanics are one; quantum and atomic are one; electromagnetism and
devices are one), print the executed bytes next to the share, and name the column for what it is.

### S5. "Own code" ignores same_physics_as, and the twin test misses a law with another constant (closed for declared cells; declarations are on the builder's word)

harness/scoreboard.py:284-291. own_code is set False by a reason that starts with "= " or by an identical
answer of a built_here row. The reason produced by same_physics_as ("same calculation as ... (declared)")
does not start with "= ", so a status-quo calculation retyped at lower order is the row's own code.
The twin test (line 210: chi-squared equal to one part in 10^4) does not see the same function with a
different fitted constant. Today the fork's one unqualified own-code firm pass is
cosmology/cosmic-chronometers, H = (c/K)(1 + z): the law of rh-ct with H0 = c/K = 71.4 where rh-ct fitted
71.6. (The collaborator's row, not built here, has 14 own-code firm passes and is not under the stricter
test; that is the rule as written, said here so that the page does not read it as a ranking.)
Fix: own_code False when same_physics_as is declared; a manifest key same_law_as: [row] for a law that
differs only by a constant, honoured like a twin; for built_here rows every answered observable that is
nobody's twin declares one of the two or says why not.

### S6. The means are per pack, and half the counted packs are gravitation (superseded: see P1 and PG6; the page no longer leads with a mean)

scoreboard.py:63, 154-160, 314-317. Ten packs enter the means with equal weight; gravity, dynamics,
lorentz, galaxies and cosmology are five of them. Four packs (devices, matter, mechanics, thermal) are
previews until their third counted eval, and then enter every mean at once. review/r3_sector_means.py,
board of 19:42:

| row | mean over the board's 10 packs | previews included (14) | by sector (7) | by sector, previews included (9) |
|---|---|---|---|---|
| status-quo | 0.864 | 0.830 | 0.811 | 0.751 |
| _patchwork | 0.579 | 0.413 | 0.538 | 0.404 |
| fluid4d | 0.498 | 0.355 | 0.425 | 0.316 |
| superfluid-dark-matter | 0.486 | 0.347 | 0.409 | 0.303 |
| asymmetric-tensor-fork | 0.477 | 0.340 | 0.395 | 0.292 |
| string-theory | 0.396 | 0.283 | 0.280 | 0.203 |
| general-relativity | 0.308 | 0.220 | 0.177 | 0.124 |

fluid4d stands at 58 % of the status quo on the board's mean and at 42 % by sector with previews. Every
gravity row gains from the taxonomy, not only the lead's two; the page should print the per-sector mean
beside the per-pack one, and say when a pack crossed the threshold tonight.

### Second round, after the lead's patch abf61b9 (19:44)

The lead changed the harness within minutes of S1-S6 (files that can read their own text charged whole;
traces refused from rows with their own tracer or loop; lender files charged as loaded; sharing counted
between six sectors and only over PASS and TENSION cells; same_physics_as and a new same_law_as make a cell
not the row's own code; a mean over sectors next to the mean over packs). I attacked the patch.
review/r3_second_round_evasions.py prints the three results.

- R1 (closed by the run-time check, c3c0f1e and later). metadata.READS_OWN_TEXT is a list of substrings. The same dispatcher with
  operator.attrgetter("__d" + "oc__") and eval looked up as "ev" + "al" is not seen: description 2,112 bits,
  constant in the number of observables. Also unseen: pathlib's read_text, a function's co_consts, a library
  parser (sympy.sympify) fed a formula string. A word list cannot close this. What can: run one question
  per eval against a copy of the row whose Python files are replaced by their skeletons; a row whose
  answers change is charged whole. Until then the page must say that the description length trusts a row
  not to read its own comments.
- R2 (partly closed, 1b10061: traced answer must equal the scored one, fresh process, unknown files weigh nothing; the frame trick itself is not closed and the page says the trace is self-reported). An observable running under the stock SDK can write into the tracer's set through the caller's
  frame (sys._getframe(1).f_locals["seen"]); 399 lines of a file that does not exist were reported and no
  marker of sharing.UNTRUSTED matched. sys.gettrace() tells a function that it is being traced, and
  harness/run.py:261-266 does not compare the traced answer with the scored one. Fixes: traced answer must
  equal the scored answer; labels must be existing files and line numbers inside them. The limit stays: the
  trace is reported by the process that is measured, and the page must say so.
- R3 (closed, 1b10061). metadata.loaded_lender_files reads borrow("x", "file") literals from the source. One literal
  borrow of a small file plus real loads through variables is charged the small file, while the sandbox
  (theory.py:68-74) still grants every declared file. The patch broke the module's invariant "what it can
  read it pays for". Fix: theory.borrowed_files returns the same set, so an unlisted load fails.
- R4 (closed, 1b10061: every row is at zero). The patched sharing still credits fluid4d with lines that ran for the galaxy cells and for
  dynamics/solar-system-extra-acceleration, a null test where its answer is zero and identical to the status
  quo's. A line is shared only when it ran for cells that are the row's own code in both sectors. By that
  rule every row is at zero today, which is the finding of journal/0007 again.
- S7 (closed, 1b10061). harness/run.py:261 traces a repeat of a question already asked in the same process. Memoised
  work is skipped on the repeat (status-quo: atomic_bethe.py:34, atomic_twoelectron.py:59, atomic_xray.py:28,
  qcd_tree.py:94, qcd_four_jet.py:175): executed bytes are understated, and for a row that borrows those
  modules the imported share is understated, which can turn a borrowed cell into "own code". Fix: trace the
  first question of a fresh process.
- S8 (closed, 1b10061). scoreboard.py:121: a row without an "invokes" key has unseen_share 0. 64 rows have no key,
  among them status-quo, lambda-cdm, string-theory, fluid4d and the fork. Missing must be shown as not
  filled in. For the lead's rows: fluid4d's medium is its dark sector (P5), about 0.95 of the cosmic
  energy, the same as Lambda-CDM's; the fork invokes a medium and a preferred frame.
- The lead's question, "a published row's answer computed by its own files is own code even when it equals
  the status quo's": signed on two conditions. The number is always shown split ("N, of which M identical to
  the status quo's answer") and no order, headline or badge uses it unsplit; and the collaborator's row,
  which is unpublished manuscripts extracted here, does not lead any list on that column (with the split
  it does not: 14, of which about 12 identical).
- audit-3's finding (review/REPORT-3-evals.md): 19 of the status quo's firm passes on tonight's counted
  evals carry "selected". I add: a cell that is identical to, borrowed from, or declared same_physics_as or
  same_law_as a selected cell inherits the flag.

### Third round, after 1b10061 and c3c0f1e (19:58)

Done by the lead and checked: the trace is the first question of a fresh process and is dropped unless the
traced answer equals the scored one (run.py probe_trace); lines of files that do not exist weigh nothing;
theory.borrowed_files returns the files the row's source loads, so sandbox and charge are one set again; a
line is shared only if it ran for own-code cells in two sectors (every row is at zero); unseen_share is
None without an invokes key; own-code firm passes carry the count that is identical to the status quo's;
"selected" is inherited through borrows, declarations and identical answers; ./pe skeleton re-asks every
Python row from a copy without comments and docstrings, and a fixture (_cheat_docstring) that evades the
word list is caught by it.

- P3 (closed, e0a6ef8: one skeleton text is charged and run; lenders stripped; random case). review/r3_third_round_bare_string.py. metadata.skeleton, which is what is charged, drops every
  bare string statement; skeleton_check.skeleton_source, which is what is run, drops only docstrings. A
  bare string in the middle of a module is free, is still in the copy, and is read back with pathlib: the
  word list is silent, the run-time check passes, the description is 2,680 bits however many formulas it
  holds. Fix: one skeleton; charge the text that was run. Also: lender files are charged stripped and run
  unstripped (formulas can sit in a lender's docstrings); the check asks the first case of each eval (ask a
  random one). The path of the copy does not matter: a row that recognises the copy has no prose to read.
- P6 (closed, e0a6ef8). einstein-aether-2008 is still charged all of status-quo: its borrow sits in its lender's file.

### Fourth round, after ecbf5bd, e0a6ef8, 086edb2 (20:09)

Done by the lead and checked: one skeleton text is both charged and run (bare strings are charged); the
check strips the lenders too, asks a random case in random order and records a hash of the files; the
transitive borrow is narrowed; sector closeness is the mean of its packs; sector_mean_own beside the sector
mean; imported share counts own-file lines that ran for no answer of the row's own (retyped_share); fork2
reverted the retyped post-Keplerian cell and, unasked, four more cells it had retyped (2477ff3).

- H1 (closed, 22e882e and 9c0569c: a row with any Python file is charged every other run-time file raw). review/r3_fourth_round.py. A comment in a run-time file that is source or config but not
  Python (.toml, .sh, .jl, .js ...) is stripped for the charge and left in the copy that the check runs.
  Two formulas as "#" lines of notes.toml: 0 bytes charged. Fix: for a row run with python, every file
  that is not .py is charged raw.
- H2 (closed, 22e882e: a text parameter is charged as text). A string parameter in theory.yaml reaches the theory in the first message, original and copy
  alike, and is charged for its digits only: four formulas in 85 characters cost 23 bits; as code, 696.
  Fix: a non-numeric parameter value is charged 8 bits per compressed byte.
- The lead's question, 086edb2 (a row whose files passed the run is no longer charged whole by the word
  list; the status quo's charge falls 8 kbit): signed, H1 and H2 being closed. What remains on trust: rows
  in other languages than Python are not checked by the run; the trace is self-reported.
- H3 (closed, fe22c10: masked like astropy). pyerfa is importable by any row and is not masked with the other libraries of
  constants (harness/theory.py CONSTANT_LIBRARIES): the speed of light, the astronomical unit, the Sun's
  Schwarzschild radius and approximate planetary positions, for a row that declares no constants.
- The lead's question, the mixed-eval clause (planck2018-primordial stays counted although its r case is a
  limit centred on zero): no objection to the rule; the clause says the rows it leaves standing are "the
  status quo and starobinsky-inflation, neither built around the repository's two continuum rows", and
  fluid4d has a firm pass on that eval. The clause must say so.
- A stale note: results/mond/_skeleton.json was written by the first version of the check and read "the
  copy without prose does not run", which flagged mond as reading its own text. Re-run: ok, 8 questions.
  The sweep must be re-run before the board.

### After the fourth round: rules read and not attacked

Between 20:50 and 22:00 the lead and a tester (scoring-qa; redteam/README.md, "Third session") changed the
scoring again. I read these and did not attack them:

- 7ce2948: every source file that is not Python is charged whole; a built row pays for its directory; a
  trace can take ownership of an answer away and never grant it; code compiled from strings voids the
  shared-lines number of a row; two answers within a tenth of the measurement error on every number are
  the same answer (for "identical", for twins and for inheriting "known beforehand"); /usr/share is hidden
  (TeX Live ships a nuclear mass table).
- 36e7d19 (the tester's second round): the command line is charged as program text; a Python row is
  charged whole until the run-time check has cleared those very files. Documented as still open there: a
  late-digit shift chosen to evade the twin test (a compression test separates copies from real rows: a
  script, not a column); a forged trace with top-level borrows; digits assembled by Horner's rule.
- 144fd98: the SDK's physics helpers (geodesics, cosmological distances, lensing) are charged to every row
  that imports them. They had been free since the first session, which I named under S4(d) and did not
  pursue.
- 27d2af8 and the counts_as field: a firm pass is one of own, known (beforehand), constant, lookup,
  identical, borrowed; N is "own" only. A firm pass by one constant answer that nothing probed is
  "constant" for every row (the status quo lost 5 from N, general relativity 5); the fixture
  _nothing_happens answers zero to everything and has 14 firm passes on counted evals. At 20:55 I had
  pointed out that the first version of this rule excepted the status quo and its parts.

### State of the scoring at the close

| measure | what it is now | what it rests on | favoured the lead's rows? |
|---|---|---|---|
| description length | gzip of the code a row runs, comments and docstrings removed (Python: the text that ./pe skeleton runs), other files whole, borrowed files and SDK helpers in full, parameters, declared choices | the run-time check (Python rows only); honest manifests | as first written, by manifest syntax (S3): yes, 7x; now no |
| N, passes of its own | firm passes that are not borrowed, not identical to the status quo's (alternatives), not looked up, not known beforehand, not a constant nothing probed | the twin test at a tenth of the error; same_physics_as and same_law_as as declared by the builder; selected_for as declared by the eval's author | the first "own code" count leaked retyped cells (S5, P2): yes; now no. It still counts fits to the scored data (6 of the status quo's 23; the fork's 1) |
| imported share | lines in borrowed files, plus own-file lines that ran for no own_code answer | a trace reported by the row's own process | retyping lowered it (P2): yes; now no for rows built here. For a row not built here an identical answer is still own code, so the collaborator's row reads 0 % (PG11, open) |
| lines shared between areas | own-file lines that ran for own passes in two of five areas | the same trace; void for a row that compiles strings (the status quo) | at first, fluid4d 0.034 against the status quo's 0 (S4): yes; now zero for every theory |
| unseen share | the larger of what the manifest declares and what its lenders declare | manifests; 35 rows have not stated theirs | uneven against the lead's rows at first (N5); now even |
| sector and pack means | no longer a headline or a column; closeness stays in the cells | | the sector mean put the fork first among alternatives (P1): yes; removed |

### P1. What the page's leading measure is made of

The lead's answer to S6 was to compute a mean over sectors and lead the page with it. On the board of
03:55Z (77 counted evals, five sectors) review/r3_lead_measure.py gives:

| row | sector mean as on the board | firm passes only | firm passes that are not a twin, a borrow or declared same physics | counted FAILs |
|---|---|---|---|---|
| status-quo | 0.765 | 0.360 | 0.360 | 8 |
| _patchwork (fixture) | 0.557 | 0.215 | 0.000 | 7 |
| asymmetric-tensor-fork | 0.465 | 0.241 | 0.001 | 12 |
| superfluid-dark-matter | 0.379 | 0.213 | 0.000 | 1 |
| lambda-cdm | 0.373 | 0.213 | 0.000 | 1 |
| teves | 0.326 | 0.138 | 0.014 | 1 |
| asymmetric-tensor | 0.304 | 0.123 | 0.001 | 9 |
| fluid4d | 0.232 | 0.213 | 0.000 | 6 |
| string-theory | 0.213 | 0.212 | 0.000 | 0 |
| general-relativity | 0.186 | 0.186 | 0.000 | 0 |

The lead's fork is first among all alternatives on the measure the page is to lead with, and none of that
lead is its own. It is there because tonight it attached two sectors by postulate (the relativity
principle, the Planck-Einstein relation, the Maxwell-Lorentz chain: Fizeau, Sagnac, the ratio of units,
Compton, matter waves) and because a FAIL still earns closeness; it has more counted FAILs than any named
row except newton. Lambda-CDM, string theory and general relativity presuppose Maxwell's theory and
quantum mechanics as much as the fork does; nobody typed them in. Required: the sector mean is never shown
without the part that is the row's own beside it; rows are not ordered by the total; FINDINGS says it in
one sentence.

## 2. The lead's two rows

### asymmetric-tensor-fork (helper fork2)

LEDGER.md committed 19:38 PST (dd56656, bb1cb61), before any new code. Its header says "written
19:40-20:05"; the commit time should be stated instead. I could not see fork2's first sixteen turns
(snapshot cap), so "before opening any new eval" is its statement; the turns I can see after the commit
are the first in which it lists results for new evals.

- L1 (met, 1d13c93, before any run). Gyromagnetic factor: the ledger answers g' = 2 "on a borrowed quenching assumption"
  with the outcome known. By the fork's own counting in the Stern-Gerlach and Lande entries (K6 has no
  state without orbital angular momentum; stretched L = 1, S = 1/2) the atom's g' is (L + 2S)/(L + S) =
  4/3. Answer the range as an abstention, or 4/3 with the FAIL; if 2 is kept: postulated,
  same_physics_as status-quo, and a sentence that it contradicts the fork's Stern-Gerlach counting.
- L2 (met, 1d13c93: both quantum-Hall evals declined). Quantum Hall: "nu filled levels" needs one electron per state. The same ledger declines the
  white dwarf because K1-K7 contain no statistics. Name exclusion as a postulate or decline.
- L3 (met, 1d13c93: postulated, same_physics_as). Matter waves "derived by de Broglie's argument": the phase wave follows from K7 and R; that
  a defect lands where the wave is strong, and that co-moving cores add to h/(Mv), are asserted. Status
  postulated.
- L4 (met, 1d13c93 and the manifests of 9c0a6a1). Q0 (Planck-Einstein), R (the relativity principle for every law, the fork's extension) and
  the chain E are postulates added tonight that fill about fifteen cells. The ledger labels them as other
  people's. In code every observable that goes through them needs same_physics_as (see S5).
- Fine: Bell, GHZ and Leggett answered with the local bound after showing that the author's printed
  expression contains no settings and yields no number; Stern-Gerlach (three beams), Lande g, the muon
  anomaly and Faraday rotation predicted to fail; X-ray lines, black body, nuclei and QCD declined with
  reasons and "I will not add a screening rule tonight to pass it".
- 19:43: fork2 amended the ledger (1d13c93): L1 g' = 4/3 with the FAIL, quenching dropped; L2 both
  quantum-Hall evals out of scope; L3 matter waves postulated; L4 same_physics_as on everything through
  Q0, R and chain E, same_law_as rh-ct on the chronometer cell. Accepted as written. The amendment says
  the T(z) change was "applied at about 19:50"; it was written at 19:43 with the code uncommitted.
- L6 (met: stated: false on those observables, cells flagged implied, README). Stern-Gerlach (three beams), Lande g, g' = 4/3 and the Bell bound are inferences of
  the fork; the manuscripts print nothing on any of them (no "Stern", "Gerlach", "Lande", "Zeeman" in the
  text). Flag the cells "implied" and say so in the README: the T0 of last session was the same kind of
  inference and was wrong about the source.
- L7 (met before commit: the lead decided that the fork answers only where a statement of the model is tested; fourteen cells declined). From the uncommitted modules: modules/devices.py, mechanics.py and most of
  electromagnetism.py answer circuit, cyclotron, Kepler, Moon-test and Cavendish evals with Kelvin's,
  Newton's and Maxwell-Lorentz's formulas typed in the fork's files. They are labelled as such and are
  not own code. They still turn four packs green for the fork where the collaborator's frozen row, with the
  same K1, is out of scope. My recommendation: keep the cells that test a statement of the model and
  decline the rest; if they are kept, the README's before/after table says that all of the gain is other
  people's physics typed here.
- Similarity check (review/r3_retyped.py, compression distance of code skeletons): the new modules are
  not copies of status-quo modules (devices 0.56 to eras_devices, mechanics 0.51 to classic_mechanics,
  quantum 0.70, electromagnetism 0.70; a copy reads 0.03 to 0.25, as the fork's lineage files do against
  asymmetric-tensor). Same formulas, same input names, written separately.
- 19:47 to 19:53: fork 0.2 (9c0a6a1, dc6a2c6, ed85c2a). Run checked against the ledger: Bell family FAIL
  (29.8, 65, 101 sigma), Stern-Gerlach FAIL 10.7, Barnett FAIL 9.0 (g' = 4/3), Lande FAIL, muon anomaly
  FAIL, Faraday FAIL 335; circuits, cyclotron, Kepler, Moon test, Cavendish, cathode rays, photoelectric
  and Franck-Hertz out of scope (the lead followed L7). Four new firm passes (cmb-temperature, flagged
  changed-after-data; Fizeau, Sagnac, ratio of units, flagged selected), all identical to the status
  quo's. Own-code firm passes 1 (the SH0ES ladder, in-sample), unqualified 0.
- P2 (met, 2477ff3: reverted, with four more retyped cells that fork2 reported itself; the harness now counts such lines as imported). ed85c2a moves binary.post_keplerian from a borrow to the fork's files by typing the
  two-body result ("adopted from Robertson 1938", cited from memory and not marked so). Marked
  same_physics_as, so not an own pass. It is the act fluid5's KNOBS.md refuses in writing, it lowers the
  fork's imported share (0.28) without changing what is imported, and it came with a restructuring
  (areal_metric and admittance moved to medium.py) of the kind SESSION3_CONVENTIONS forbids. Either the
  page's imported share counts lines that ran for cells declared same physics or identical to a published
  row (the fork is then near 0.9, like fluid4d), or the cell goes back to the borrow.
- P4 (met, 2477ff3). The fork's four galaxy observables are "MOND's with a0 computed from the Hubble radius" in its
  own README: same_law_as mond. What stays the author's is the tie a0 = c^2/(2 pi R_h0).
- L9 (met, f0a4a8f and 32829f0: the cell abstains). cosmology/cosmological-constant-magnitude: the fork answers zero "by inference" to take
  a FAIL, where the eval's own text tells a row without a vacuum density to abstain, and where the author
  prints Lambda = 2/R_h0^2 (Omega_Lambda = 2/3, one sigma from the eval's target). This is the T0 pattern
  again. Abstain with the reason; put the author's number, unscored, in the eval's README and the fork's.
- L10 (met, f0a4a8f then 32829f0: ledger addendum first, then both cells, both FAIL; audit-3 found it). The fork is silent on galaxies/wide-binaries and
  dynamics/solar-system-quadrupole, the two tests added tonight of the one law that is its own
  contribution (F1 with the author's a0; modules/medium.py calls it "a local, smooth constitutive law"),
  while keeping its galaxy passes from the same function. mond answers both and fails both. In the Galaxy's
  field a local law boosts a wide binary by about 1.3 against 0.992 +- 0.021 (Banik); there is no reading
  of F1 that passes. Ledger entry first, then the cells, then the README.
- The fork declares unseen share 1.0 (a vacuum with w = -1/3). rh-ct needs the same entry.
- theories/asymmetric-tensor: untouched (last commit c4584e9, first session) [19:58].

### fluid4d (helper fluid5)

- F1 (met, e572966 at 19:44, after the removals and saying so). There was no LEDGER.md. fluid5 ran the whole board for fluid4d at 19:37 PST and began
  deleting modules before writing what P1-P7 imply for the new packs. docs/KNOBS.md (3a26831) is an
  inventory of version 0.4, candid and useful (it says that of 39,248 own bits 28,776 are the status quo's
  atomic calculation written again, and that the one shared function is reached from two packs through
  one cell), but it is not a prediction.
- F2 (met before it was raised, 7da4f2b). KNOBS.md section 5 plans to cut P8 back to "a Korteweg fluid with a compact phase, which is
  the one-body Schroedinger equation (Madelung 1927)". If that is labelled derived it is last session's A1
  again: the compact phase is Wallstrom's condition, equivalent to postulating a single-valued wave
  function; hbar/2m is an input per particle; the fluid of one electron is not the gravitational medium.
- F3 (moot: the galaxy law was removed, 301d805). KNOBS.md section 6 plans to replace the fitted response law by Berezhiani and Khoury's. That
  is a change after the lensing evals were seen: changed_after_data on every galaxy cell, and the law is
  superfluid-dark-matter's.
- 19:43: 7da4f2b and 2bb8929. fluid5 removed P9, P10, P11, the Dirac form of P8 and two borrows. P8 is now
  "postulated; Madelung 1927, Schroedinger 1926", same_physics_as status-quo, and the file says its cells
  are bohr's. F2 is met before it was raised. docs/REMOVALS.md lists every failing cell that became out of
  scope, with closeness before and after. Fine. Note for the page: shared core moved 0.03, 0.06, 0.03 across
  these removals with no change to any shared line (S4).
- F4 (met, 75d9847, 12de09e, 301d805). derivations/07_variants and an untracked theories/_tmp_f4d_cosmo: a grid of response
  law (bose, additive, none) by light (follows, blind) by halo share in [0, 1] run against the galaxy,
  lensing and solar-system evals. KNOBS.md section 6, committed before any run, pre-commits the additive
  law "whatever it does"; the other two axes are committed nowhere. Before the grid is read: a ledger entry
  for them. Whatever is adopted: a charge of log2(variants) bits, changed_after_data on the galaxy and
  lensing cells, same_law_as superfluid-dark-matter, the full grid in derivations/ as run, and no temporary
  theory in the tree when the board runs.
- 19:44: LEDGER.md (e572966), after F1. It calls the model "a local, deterministic, classical field theory"
  and takes Bell, GHZ, Leggett, Stern-Gerlach (one beam), Lande (g = 1) and Barnett (g = 1) as expected
  FAILs with kill conditions; "it will not postulate quantum mechanics whole in order to pass". It admits
  that it was written after the removals.
- FL1 (met, 8223440). The first ledger answered the photoelectric slope and the Compton shift as "P8 driven
  by a classical wave", expected PASS, two minutes after 7da4f2b had removed the electromagnetic field (P9)
  as "not a mode of this medium", and while declining cathode rays for want of charge. I wrote "an hour" in
  my message to the lead; it was two minutes. fluid5 declined all three (with Kaufmann).
- F4 (met, 75d9847, 12de09e, 301d805). The addendum fixed, before the galaxy scores of the grid were read,
  which light coupling and halo share the postulates pick and that the tuned variants are not candidates;
  both picks failed as predicted and P6, the galaxy law, was removed with its 16 charged bits. The grid is
  committed as run (derivations/07_output.txt).
- State at 19:55: version 0.5 is general relativity and flat Lambda-CDM borrowed, Starobinsky's tilt,
  Bohr's levels, and the failures of a local classical medium. Firm passes 27, none its own; unseen share
  0.953 declared (the same as Lambda-CDM's dark sector); description 43,871 bits of which 28,872 borrowed.
  The row now says what it is.

### Final word on the two rows, 20:55 (fork at 57381cc, fluid4d at 9f568d0)

Every commit under both directories since 19:38 was read with its diff; the cells are those of the 20:49
run in results/.

**asymmetric-tensor-fork 0.2.** No open finding that changes a cell. 43 counted answers. 29 pass: 6 are
general relativity borrowed from status-quo; 22 are another row's physics or law by the manifest's own word
(status quo, mond, rh-ct, local-hidden-variables); 1 is its own and in-sample (the distance ladder with the
author's fitted K). 13 fail, and among them is every test of what is distinctive in the model: a local
deterministic medium (Bell 29.8 and 65 sigma, GHZ 101), an atom with no s-state (Stern-Gerlach, Lande,
g' = 4/3), the yield law near home (solar-system quadrupole 8.4 sigma, wide binaries), the expansion law
(BAO 11.5 sigma, Pantheon+ nodes). The one pass that moved after data (T(z)) is flagged and is a twin. L9
and L10 are met (f0a4a8f, 32829f0: ledger addendum first, then mond's library borrowed with the fork's a0;
the dark-energy cell abstains). After L10 fork2 added a step to its own protocol (an addendum before each
new eval; no silence on a test of a law the row uses) and answered two more late evals that way, both
failures (Tolman exponent above 4 from its own two distances; a Hong-Ou-Mandel dip of one half, 173 sigma).
The compression check (review/r3_retyped.py) finds no own module that is another row's module typed again.
STRESS_TEST.md records the reviewer's findings, the withdrawals and "what this test does not show"; it says
itself that twice it moved a cell toward the known answer and once away from what the author prints.
Small: the a0 link is still called "the model's strongest card" one paragraph before the one that says the
same law fails near home; the Tolman failure comes from the fork's own change F6, not from the author's
printed distance, and a tooltip should say so.

**fluid4d 0.5.** One finding at 20:55, met by 21:10.
- F5 (met, 76a713a then 75468da: ledger line first, both cells borrowed from classical-wave-light, antibunching FAIL 9,340 sigma, Hong-Ou-Mandel FAIL 389; b04f897: 71 refusals carry the ledger's reasons). The row's ledger says a classical wave "gives coincidences between the two outputs where
  single photons give none ... an anticorrelation parameter below 1 for single photons kills P4 as written".
  quantum/photon-antibunching and quantum/hom-quantum-dot, added after fluid5 had finished, test exactly
  that; fluid4d has no cell on either and keeps its PASS on delayed-choice from the same wave picture. By
  its ledger it answers the classical bound on both and fails both. Also, 34 of its refusals read
  "observable not implemented by this theory" where the ledger has a reason for each.
- Otherwise the row is what its README says: general relativity and flat Lambda-CDM borrowed,
  Starobinsky's tilt with an honest e-fold bracket, Bohr's levels, and the failures of a local classical
  medium. 28 counted passes, none its own; unseen share 0.953; description 52 kbit of which 29 borrowed.
  It no longer contradicts itself (the galaxy law went, by a rule written before the grid was read) and
  no longer claims what it does not have. "Eliminate knobs" ended at the status quo read as a fluid, plus
  failures, and the owner should be told so in those words.

- E1 (met, 0f11f86 and cc097d6; raised 21:20). After F5 a finishing helper also gave fluid4d eight borrowed
  status-quo cells that no other row built on borrowed general relativity had (Kepler, the Moon test,
  Fizeau, Sagnac, the graviton mass, the short-range law, the quadrupole, the lensing-to-dynamical mass
  ratio), an hour after the fork had been made to decline Kepler and the Moon test. Mechanics had become a
  counted pack that evening. The ledger had pre-committed four of them, so nothing improper was done
  inside the row; the unevenness was across rows. fluid4d declines Kepler and the Moon test again; eleven
  rows that contain general relativity got the added gravity tests by one fragment each; Fizeau and Sagnac
  stay in the medium rows, where they are the classic tests.

**theories/asymmetric-tensor** (the collaborator's row): untouched all evening (last commit c4584e9,
first session; checked at 19:42, 19:58, 20:55 and 22:05); it has no stances or invokes and the page shows
that as not stated.

## 3. New theory rows

Read: every theory.yaml added since 19:00 PST (forty-odd rows), the READMEs of the rows nobody likes, and
their cells on the board of 03:55Z.

Rows from the quantum-foundations, classic-experiment and continuum folders (pk-bell, pk-interference,
pk-eras, th-outsider): **fine, and more careful than the rows of session 2.** Each states what its source
prints, with the page; answers that; declines the rest with a reason; marks its own inferences
stated: false (the board flags them "implied"); and says "from memory, unchecked" where a reference is
not on the machine (pilot-wave, superdeterminism, vortex-descartes). static-plasma-cosmology is the
model for a row nobody likes: its README quotes the authors' disclaimer, says which cells test what they
printed and which test a consequence they did not draw, names the eval its authors would want (the Tolman
surface-brightness test) and why it could not be posed without a model of galaxy evolution, and has a
section "Who is favoured by this row existing".

- N1 (met, 7cfef7b: both numbers in the two READMEs; the out-of-sample passes are in FINDINGS). Two treatments of a fitted number stand side by side. Lambda-CDM's two numbers, and every row
  that borrows them (fluid4d, string-theory, loop-quantum-gravity, asymptotic-safety,
  superfluid-dark-matter), are refitted here on the scored data and flagged in-sample; rh-ct's H0 was
  fitted here; the collaborator's K was fitted by its author to Pantheon+, which is scored. The new rows
  keep their authors' old fits: elastic-spacetime a0 and psi from 307 supernovae of 2008; timescape
  f_v0 = 0.778 of 2017 "because it was printed before the supernova data scored here". That is the
  stricter test and it is applied only to the outsiders. Either print both for them (as published; refitted
  here, flagged in-sample), or say on the page which rows were refitted. It cuts both ways: timescape,
  with a number fixed in 2017, passes des-dovekie-nodes (1.2 sigma) and every other supernova eval; that
  is an out-of-sample pass, which no Lambda-CDM cell on this board is, and FINDINGS should say so.
- N2 (partly met, cc097d6: eleven rows that contain general relativity get the added gravity tests by one fragment each; no table is ordered by a column that counts twins any more). Rows that contain general relativity are treated three ways: string-theory,
  loop-quantum-gravity, asymptotic-safety, superfluid-dark-matter and the lead's two rows borrow its
  modules and stand at 24 to 27 firm passes; einstein-cartan and moffat-nonsymmetric-gravity retype the
  vacuum tests and stand at 4 to 6; timescape ("purely general relativity"), elastic-spacetime and
  dirac-milne answer their cosmology only. On any column that counts twins the order of these rows is the
  order of how much was borrowed for them. This is P1 again and has the same remedy: no order by a column
  that counts twins.
- N3 (small). Kinds: sm-muon-hvp-dispersive is "alternative" while its own summary says "this is not a
  different theory of nature"; work-function-rule is "engineering", which SESSION3_CONVENTIONS defines
  as an off-the-shelf code run as it ships, and it is a one-parameter rule fitted here. einstein-cartan
  declares an unseen share of -8.6e-70 (negative; harmless in the sum, odd in a table).
- N4 (met, 42f27cc: the three rows borrow quantum-theory for the quantum pack and cite their stances to pages). On the new packs string-theory,
  loop-quantum-gravity, asymptotic-safety and the Standard-Model rows are out of scope on the Bell tests,
  while each of them is a quantum theory. By the rule that gave them Lambda-CDM's cosmology in session 2
  they would borrow quantum-theory's module; if they do not, the page must say that "out of scope" on the
  quantum pack means "nobody attached it", or a reader sees fluid4d answer Bell (and fail) where string
  theory is silent.
- N5 (met in the harness: the larger of the declared and the inherited share, shown as "through status-quo"). "Unseen share" is uneven, against the lead's rows this time. Every row that shows
  Lambda-CDM's cosmology cells needs its dark sector. lambda-cdm, status-quo, superfluid-dark-matter and
  fluid4d declare 0.953; string-theory declares 0.68 (a conditional entry only), loop-quantum-gravity and
  asymptotic-safety 0. A row should inherit the invokes of every lender whose cells it shows.
- N6. The rows of th-qg and th-gravity (string-theory, loop-quantum-gravity and asymptotic-safety 0.3 with
  stances cited to pages; twenty older rows given stances; add-large-extra-dimensions, randall-sundrum,
  horava-lifshitz, horndeski-generic, bimetric-massive-gravity, mog-stvg, aest-skordis-zlosnik,
  causal-sets, causal-dynamical-triangulations, noncommutative-geometry-sm, conformal-cyclic-cosmology,
  twistor-string) and the rows nobody likes (hydrino-gutcp, heim-theory, e8-lisi, geometric-unity,
  wolfram-physics, thooft-cellular-automaton): fine. Each says which source is on the machine, states the
  one sharp claim where there is one, and is out of scope elsewhere with the reason.
- N7. starobinsky-inflation still carries the typed N = 55 while fluid4d, declared to be its physics, now
  computes N from a reheating bracket (48.9 +- 7.1; n_s 0.9595, PASS at 0.8 sigma, moved twice tonight away
  from the measurement). The row whose calculation it is should have the better calculation.
- N8. lib-astropy-cosmology (engineering; charged all of astropy, 86 Mbit; flagged library) is fine as a
  row. Its parameters were fitted by Planck to other data than the supernovae, chronometers and DESI scored
  here: its passes there are out of sample, which the status quo's refitted cosmology cells are not.

## 4. The page

### Early look, 19:58 (index.html of 8a6c300; screenshots at twice the size)

- PG1 (fixed, 6c83dd4). First chart, "Elegance": firm passes by the row's own code against description length. The
  frontier names asymmetric-tensor, the collaborator's row, as the last theory before the status quo
  (14 at 28 kbit). It is on the frontier because the parts of the status quo are drawn off it:
  general-relativity (22.8 kbit, 20) and lambda-cdm (39.7 kbit, 25) dominate it. Twelve of its 14 are
  identical to the status quo's answers. The rest of that frontier (ether-lorentz, nordstrom,
  polarizable-vacuum, milne, einstein-cartan) ranks who typed the null tests of relativity in the fewest
  bytes. Fix: parts on the frontier; or the axis counts own-code firm passes not identical to the status
  quo's, and then no alternative is above 2.
- PG5 (fixed, 6c83dd4). The table "One row per theory" orders "the other published theories by the firm passes of
  their own code": the first alternative after mond and starobinsky-inflation is the collaborator's row.
- PG6 (fixed, ecbf5bd; the sector-mean columns were later taken off the page altogether). The sector mean merges packs by bits, and each merged sector is its larger pack: nuclear
  51,303 bits against particle 2,996; galaxies 9,136 against cosmology 760; atomic 5,357 against quantum
  129 (review/r3_sector_aggregation.py). timescape, 45 % on cosmology, has a headline of 0.7 %; the whole
  new quantum pack, where the lead's two rows take their failures, is 2 % of its sector. This was my
  proposal S6 implemented with one wrong choice. Fix: the mean of the pack closenesses inside a sector.
- PG7 (fixed, 2daceba and later: "published rows only" on the badges that read as praise). Badges: "Most honest about its limits", runner-up the fork, for 69 refusal sentences typed
  tonight; "Least science fiction", runner-up fluid4d with 95 % unseen, because 62 rows have no stances;
  "Hardest to explain", einstein-aether-2008, by the charging artefact P6. Rule proposed: a row built here
  cannot win or place in a badge that reads as praise; no badge on stances until every row has them; no
  badge on a number with a known artefact.
- PG8 (fixed: the page prints computed findings while the hand-written ones are of another run). "What this run shows" is still the text of session 2 under a header with tonight's counts.
- PG2 (met: same_physics_as starobinsky-inflation). fluid4d's primordial-tilt cell (5c693b3: e-folds computed from a reheating bracket, 48.7
  +- 7.1, n_s = 0.9606, PASS at 0.6 sigma, was 0.0) is no longer starobinsky-inflation's twin and counts as
  fluid4d's own code. The calculation is Starobinsky's model done with more care. same_physics_as, or
  move the bracket into starobinsky-inflation and borrow it.
- PG3. audit-3's finding on the two dynamics evals whose targets are zeros set here
  (preferred-frame-gravity, solar-system-extra-acceleration): I agree with "shown, not counted".
- Fine: the second chart shows one pass each for starobinsky-inflation and mond and zero for every other
  row, the three continuum rows included; rows built here are at the bottom beside the fixtures; firm
  passes are printed with the selected part; "closeness the row adds" stands beside the sector mean.

### Second look, 20:18 (index.html of ac2a3db)

- PG1, PG5, PG7, PG8: fixed. The Elegance chart leaves out answers identical to the status quo's;
  general-relativity and lambda-cdm are on its frontier; the caption prints "N, of which M identical" for
  the named rows; the table's blocks are ordered by own-code firm passes not identical to the status
  quo's, and the collaborator's row stands at "13 (11 = status quo)" in the middle of its block; a row
  built here cannot win a badge that reads as praise; stance badges are "not awarded" while 42 rows lack
  stances; the findings box refuses to print the stale text.
- PG10 (fixed: the row abstains there again; the forty minutes are recorded in its manifest). The chart "Beyond the status quo" names static-plasma-cosmology as its frontier, and the
  table lists it among "theories with a firm pass of their own that the status quo lacks". The cell is
  cosmology/shoes-distance-ladder. At 03:55Z the row abstained there for want of a Hubble constant; by
  04:16Z its manifest carried H0 = 70, typed from a figure caption ("the value the authors used for their
  figures; not fitted by them or here"). On an eval that tests only H0 at z < 0.15, any row with H0 near
  70 to 76 passes and the status quo, whose H0 is pinned by the microwave background, is in tension: the
  cell is the Hubble tension. timescape and elastic-spacetime abstain there for the same want. The row
  should abstain again, or the cell be flagged so that it cannot count as adding.

### Third look, 22:08 (index.html of the board of 06:04Z, commit 953f4bb)

Between the second and third look the page was rebuilt twice after cold readers (one pass number N per
row, printed with S, the passes known beforehand, in another colour; a box with cards for fluid4d, the
fork, the collaborator's row and _patchwork, their failures in sentences; one chart; a strip of squares
per area of physics; tags "mostly imported" and "all answers = status quo").

- PG12 (fixed, 00eb895: the three repository rows left the matrix and carry one small line by age on their cards). "By age of discovery": twelve columns, three of them fluid4d, asymmetric-tensor and
  the fork; the bold numbers are firm passes of any kind. The "all ages" line reads in bold: status-quo 55,
  fluid4d 30, lambda-cdm 29, fork 27, general-relativity 24, asymmetric-tensor 15. The lead's row is second
  on the board in the one table where a reader compares columns, and string-theory,
  loop-quantum-gravity and asymptotic-safety, which have the same 30, are not in it. The bar under each
  number says "not its own" in pale green; the number is what is read. Fix: the bold number is the green
  part; or the three repository rows leave the matrix.
- PG11 (fixed, 4903aae: the share treats an answer identical to the status quo's as retyped for every row; asymmetric-tensor 50 %, newton 72 %, milne 67 %; the cards say "of the code that ran". Left: the fork's trace is void, so its card prints 61 % "of the description length", another basis than the two cards beside it. The trace is void by an artefact: on gravity/gyroscope-precession the one traced question is the geodetic case, which the fork computes itself, while the borrowed frame-dragging lines run for the other case; the rule "a cell declared borrowed whose trace shows no borrowed line voids the row" then fires on an honest row. Trace one question per case, or apply the rule per case). The cards print "112 kbit, 100 % imported" (fluid4d), "117 kbit, 61 % imported"
  (fork), "79.3 kbit, 0 % imported" (asymmetric-tensor). The percentage is of the lines that ran, not of
  the kilobits beside it; and the collaborator's row reads 0 % while 13 of its 15 firm passes are identical
  to the status quo's, because for a row not built here an identical answer is own code in
  harness/sharing.py. One rule: a line is imported when it ran for no cell that counts as own, known or
  constant, for every row.
- PG13 (fixed, 4903aae with the guard of 7e5a4ab: only for a parent named as frozen in the harness, never when the declared law is the parent's own; asymmetric-tensor N = 1; no other row's N moved). The collaborator's card: "Passes of its own: cosmic-chronometers,
  shoes-distance-ladder (fitted to these data)". The chronometer cell is the coasting law that rh-ct has
  too; the fork's identical cell is declared so and is not in the fork's N. The frozen row is scored by a
  looser rule than its fork. A declaration on a fork should apply to the identical cell of its parent.
- PG14 (fixed, 00eb895). The fork's dot on the chart has no name; "Least science fiction" lists twelve winners at
  0 % unseen and then a runner-up at 95 %.
- Fine: N is the same number in the headline, the chart, the first table and the cards; the cards say
  "Passes of its own: none" for fluid4d and "(fitted to these data)" for the fork's one; "Fails where the
  status quo passes: stern-gerlach (737 sigma), ghz-mermin (101 sigma) ..."; _patchwork is pale in every
  square; both of the lead's rows carry "mostly imported" and stand below every row from the literature;
  mond and starobinsky-inflation are alone in "Beyond the status quo".

### The draft of FINDINGS (scoreboard/FINDINGS.md in the working tree at 22:06)

Every number in the draft that I could recompute from scoreboard.json agrees (review/r3_findings_numbers.py):
84 counted evals; status quo 23 own + 5 constant + 27 known beforehand = 55 firm of 72 answers; 104 of 117
other theories at N = 0; mond and starobinsky-inflation the only two beyond the status quo; fluid4d 30
firm, 0 own, 6 counted FAILs; the fork 26 + 1 and 13; asymmetric-tensor 13 + 2; _patchwork 52 and 314
kbit; the counts by age; 27 of 27 of the status quo's passes on tonight's counted evals known beforehand;
86 new evals, 52 shown and not counted. What I sent back, most serious first (state: all ten acted on by 22:14; the text as committed in 67a2c42
read, and two further touches made, "about thirty" rewrites and the wording on fluid4d's ledger):

1. Kinder to the collaborator's row than the board: "His printed Lambda = 2/R_h^2 gives Omega_Lambda =
   2/3, about 1 sigma from the measured value; no cell scores it." As written it advertises a hit. Any
   number of order one over R_h0^2 lands within a factor of a few, so only the factor 2 is content; it
   contradicts his own coasting expansion, which has no cosmological term; and against Planck's own
   error on Omega_Lambda it is 2.5 sigma, not 1. The "1 sigma" was mine (L9), given for a README line.
2. The collaborator's "2 of its own": see PG13.
3. Kinder to the fork: its bullet is headed "answers more and owns one pass"; the one pass is fitted to the
   data it passes. And wide binaries, named among "13 counted failures", is shown, not counted.
4. Uneven in favour of the status quo: the draft says of three dark-energy rows that their four passes
   are refits and of the fork that its one is a fit; 6 of the status quo's 23 are fits too
   (cosmic-chronometers, des-dovekie-nodes, desi-dr2-bao, pantheonplus-nodes, alpha-s-running,
   total-cross-section-pp), and its "cosmos" square is green on four of them and one other cell.
5. Wrong: "[astropy's Planck18] passes the later supernova and BAO data out of sample ...; so does
   timescape". timescape declines BAO and its number was fitted to supernovae most of which are in
   Pantheon+; what is out of sample is its pass on the DES supernovae.
6. Missing, and asked for by the owner: what the theories need unseen and say where nothing decides
   (status quo and Lambda-CDM 95 %, fluid4d the same 95 %, the fork 100 % and a preferred frame; 35 rows
   have not stated theirs).
7. Missing: what the description length is not (point 8 of the summary above).
8. Missing from "What not to trust yet": the scoring code changed in 29 commits tonight and its last rules
   were not attacked; the trace is self-reported; rows not in Python are not checked for reading their
   comments; N counts fits.
9. Small: "zero shared bytes" rather than a share that is a dash for the status quo; of the 104 rows at
   N = 0, 27 answer no counted question, 42 answer and pass nothing, 35 have firm passes and none of their
   own.
10. To be kept: the fluid4d bullet; "most of the distance to 100 % can only be covered by importing"; "safe
    to read and not safe to rank by"; the correction of session 2 stated as the lead's misreading.

## 5. Where the reviewer was wrong, or late

- I inherited finding B1 of the second review ("the collaborator's cosmology is static") and would have
  defended it. Nobody had checked the sentence against the source; fork2 did, and the ruling of section 0
  reverses it.
- S6 was my proposal (a mean over sectors beside the mean over packs). I did not say how packs merge into a
  sector; it was implemented by pooling bits, which made each sector its largest pack (PG6), and as the
  page's headline it put the lead's fork first among alternatives (P1). Both were my findings an hour
  later; the proposal made the page worse before it made it better. The means are gone from the page.
- L10 (the fork silent on wide binaries and the solar-system quadrupole) was found by audit-3. I had read
  the fork's list of refusals and had not checked it against evals added after it was written. F5 (the
  same on fluid4d, for the two photon-counting evals) I found twenty minutes after those evals existed.
- I caught one retyped cell in the fork (P2); fork2 itself reported and reverted four more.
- I gave the lead "about 1 sigma" for the collaborator's Omega_Lambda = 2/3 without the caveats; it came
  back in the FINDINGS draft as a bare near-hit (item 1 above).
- In PG1 I predicted that on the repaired chart the collaborator's row would stand at 2 "for its distance
  law on two supernova evals". It stands at 2 for the chronometers and the distance ladder.
- Batch 1 compared K in megaparsecs with a Hubble constant in km/s/Mpc ("K = 4200.4 instead of rh-ct's
  fitted 71.6"); the comparison meant is c/K = 71.4 against 71.6. In the message on fluid4d's first ledger I
  wrote "an hour" for two minutes.
- On the rule that a constant nothing probes is not counted, I offered two branches; the lead took one,
  then, after a cold reader found five different numbers for the status quo on the first screens, the
  other. The second is the better one (counted apart for every row, fixture _nothing_happens as the
  demonstration).
- The word-list defences I proposed in the first round (S1, S2) were evaded by me in the second with two
  lines each. The run-time check that replaced them was the lead's.

## 6. Scripts

| script | what it prints |
|---|---|
| review/r3_docstring_dispatcher.py | S1: description bits of an honest module and of a docstring dispatcher |
| review/r3_second_round_evasions.py | R1 to R3: the word list, the tracer's set and the lender list evaded |
| review/r3_third_round_bare_string.py | P3: a bare string that is charged nothing and survives the run-time check (as of c3c0f1e) |
| review/r3_fourth_round.py | H1, H2: comments in non-Python files and string parameters (function-level; closed at row level by 22e882e) |
| review/r3_shared_lines.py | which lines of a row ran for two packs (S4) |
| review/r3_sector_means.py, r3_sector_aggregation.py | S6, PG6: the pack mean against sector means, pooled and unpooled |
| review/r3_lead_measure.py | P1: what the sector mean of each row is made of |
| review/r3_retyped.py | compression distance between a row's modules and every other row's (copies read 0.03 to 0.25) |
| review/r3_rows.py, r3_cells.py | one line per row; one line per cell of a row, from scoreboard.json |
| review/r3_findings_numbers.py | the numbers of FINDINGS recomputed from scoreboard.json |

### journal/0008 (read once, 22:27)

It states the findings of this review and their outcomes correctly, with these exceptions, sent to the lead
at 22:27 and corrected by him within minutes (checked by grep at 22:27, not re-read in full): the fork's imported share did not fall "from about 0.9 to 0.28" (the 0.9 was
my estimate; measured were 0.28 by the first definition and 0.61 on the final board); the collaborator's
Omega_Lambda is again called "about 1 sigma" without the caveats; Damour, Deser and McCarthy's no-go does
not make the antisymmetric part "Maxwell's field" (that is the author's statement and the fork's postulate);
I recomputed the numbers of FINDINGS that can be read from the board, not "every sentence"; the misreading
of the collaborator's cosmology stood because the second session's reviewer, and then I, took the lead's
reading without opening the source, not because the lead reviewed himself; and the same act was found to
get two treatments ten times tonight, not five (nine evened, one stated).
