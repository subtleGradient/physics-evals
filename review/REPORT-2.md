# Independent review 2 (second session): the neutrino eval, the journal's numbers, the fork

Reviewer: review-2, a context that built none of the repository. 2026-12-16 00:54–01:05 UTC (15 Dec 16:54–17:05 PST).
Tree reviewed: HEAD 97a2d89 (working copy clean; scoreboard/scoreboard.json generated 2026-12-16T00:52:56Z, header commit 7e1bf22).
Everything below was read from the files named; nothing was re-run except `./pe selftest -e particle/neutrino-oscillation`
and `./pe run -t tribimaximal -t sm-massless-neutrinos -e particle/neutrino-oscillation --no-probes` (both reproduce the board:
126.0σ and 38.1σ, closeness 5.4% and 31.3%; the filtered run rewrote scoreboard/scoreboard.json, which I restored with git checkout).

## Findings, ranked

**1. The θ₂₃ error model is not the paper's.** `evals/particle/neutrino-oscillation/eval.yaml:25-27,37-39`, `README.md:10-11`.
The eval takes sin²θ₂₃ = 0.470 ± 0.017 as Gaussian. NuFIT's own 3σ range for the same entry is 0.435 → 0.585 (Table 1), i.e. +0.115
above the best fit, seven times 0.017: the Δχ² profile is bimodal across the octants, and the other analysis variant in the same table
puts the best fit in the upper octant at 0.561. A theory predicting sin²θ₂₃ = 0.561 would be failed here at 5.4σ although the paper does
not exclude it at 3σ; maximal mixing (0.5) is at 1.8σ either way. For the other four numbers 3 × σ reproduces the printed 3σ range to
±0.002, so the Gaussian model is fine there. Fix: σ(θ₂₃) = (0.585 − 0.470)/3 = 0.038 (or an asymmetric ±), and say under "what the eval
cannot do" that the octant is undetermined. eval.yaml:52 names the ordering as the choice that moves θ₂₃ (0.470 → 0.550); the variant
choice moves it more (0.470 → 0.561) and is not named.

**2. A flavour model can never be counted on this eval.** The two cases (splittings, angles) are one eval; a theory that predicts the
angles and abstains on the masses, which is what every flavour model does, gets PARTIAL at best (SCORING.md: not a pass). So the
sentence "it passed on two of them for a decade" (eval.yaml:62-63; theories/tribimaximal/theory.yaml:6-7) describes something the eval cannot show. Two evals,
or `counts` per case, would fix it.

**3. Restated cells still earn full closeness.** The status quo's particle-pack closeness rose from 96.48% to 96.53% with the restated
neutrino cell (scoreboard.json, packs.particle, old vs new). "Not counted as a pass" (README.md:21, eval.yaml status_quo_note) is true of the
verdict only; the graded score credits a restatement as a prediction. Say so, or weight restated cells zero in closeness.

**4. Typed numbers (task 1): all 18 identical to the PDF**, from the variant and ordering the file names ("IC24 with SK atmospheric
data", Normal Ordering (best fit), bfp ± 1σ); build.py:9 uses max(plus, minus) as the header says. Two misquotes:
- the page: the table and its caption are on the page numbered –6– (PDF page 8), not p.5 — `data/nufit-6.0/table1.yaml:2,8`,
  `eval.yaml:44`, `README.md:7`, `build.py:19`;
- `eval.yaml:52` "the inverted ordering is disfavoured by Δχ² = 6.1 in that variant and by 0.6 in the other": in the IC19 variant the
  inverted ordering is the best fit and the normal ordering is the one at Δχ² = 0.6 (Table 1 headers; PROVENANCE.md has it right).
Rows 61–68 of review/typed_numbers_checked.md; the lead's five from-memory rows now carry my verdict (memory against memory for
mog, conformal-gravity, Gambini–Pullin/Amelino-Camelia; Abdo 2009 read from its PDF).

**5. theories/tribimaximal/README.md:5 says 39σ on θ₁₃; the board, the eval README and the journal say 38σ** (0.02215/0.00058 = 38.2).
Otherwise both calibrated failures say what they do: sm-massless answers 0 for the splittings and abstains on the angles with a reason
(modules/neutrino.py), tribimaximal returns 1/3, 1/2, 0 and abstains on the masses; both scopes are declared; the HPS citation
(Phys. Lett. B 530, 167, hep-ph/0202074) agrees with my memory and is labelled from memory in both files.

**6. journal/0009 numbers against the committed scoreboard (task 3).** Off, all because the journal quotes the run at 1308ecc (48
counted evals) and the committed board has 49: line 20 general-relativity "54% of the counted evals in scope" → 53% (26/49);
line 20 standard-model "46%" → 47% (23/49); line 23 string-theory "all 43 answers" → 44; line 70 status quo "90% for 1375 bits"
→ 1425 knob bits. Line 26 "tension at 3.3σ on GRB 090510" is the single-burst residual from the LQG README; the cell is TENSION at
χ²/dof 2.1, pooled 2.1σ, marginal ("PASS if errors were 10% larger"), which the journal does not say. Everything else checked is
right: fork 14 → 20 counted passes, worse 8 → 0, better 2 → 3 (none unqualified), closeness 45% → 45% (0.449 → 0.454), 62% in scope
(30/49) against 90% (44/49); general-relativity 51%; standard-model 39%; fluid4d 28 of 31 identical, 2 better, 1 same; frontier
33%/0 bits, 45%/40–45, 49%/50, 63%/76; mog lensing 14.7σ; conformal-gravity rotation curves median 2.01; no real theory has an
unqualified better (only `_cheat_smooth_table`).

**7. What the fork's "14 → 20, 8 → 0" is made of** (journal line 38; scoreboard.json cells). Of the 8 counted cells where the original
was worse than the status quo, 4 are fixed by borrowing the status quo's code (des-dovekie-nodes, desi-dr2-bao, pantheonplus-nodes,
gyroscope-precession; flagged), 2 by declaring the particle pack out of scope (alpha-s-running, electron-anomaly), 1 by a reading
the author prints the opposite of (gw-polarization, `implied`), 1 by the fork's own law (sparc-rotation-curves, marginal). Of the
6 new firm counted passes, 1 is the fork's own (kids-lensing-rar). The journal and the fork README header should say this in one line.

**8. Changes that throw out the core (task 4), theories/asymmetric-tensor-fork/README.md:**
- line 39 (BAO) and 41–43: the author's distance law is replaced by flat ΛCDM with the status quo's Ω_m = 0.295 — a dark-matter
  density — in a model whose galactic sector exists to replace dark matter; "H₀ = c/K is his" keeps one number. The fork is MOND in
  galaxies and ΛCDM in cosmology, which is a contradiction inside the fork, not the model's core.
- line 44 (gw-polarization): the author prints "longitudinal"; the fork's "G ≈ Inc(S)" reading makes the symmetric sector linearized
  GR and removes the one prediction that distinguished the medium picture. Reversing the author's stated word to pass the eval is
  replacement, honestly flagged.
- line 33 (rotation curves): the ν adopted is Milgrom's standard μ(x) = x/√(1+x²); the galactic sector is MOND with a₀ = c²/(2πR_h0)
  (the README's last section says so). What is kept is the value of a₀, not the model's two-zone law.
- lines 50–51: the model's core claim is one tensor for gravity and electromagnetism; declaring particles and atoms out of scope drops
  half of that claim. Honest, but the "why it keeps the core" cell argues about the board, not the model.
- line 37 (lensing): dropping n_cyl is defensible (the author's ring diverges), but it was his lensing mechanism.

**9. First screen (task 5).** scoreboard.html header and scoreboard.json say "commit 7e1bf22"; that commit has no
evals/particle/neutrino-oscillation (git ls-tree), so the board names a tree it was not made from. scoreboard/history.jsonl's last
record is bb1de60 with 67 evals: the final run was not `--record`ed. README.md:62 "string theory and loop quantum gravity ... at most
one cell of their own" matches the board. The frontier text lists the non-dominated theories without string-theory, which ties the
status quo's point exactly; fine, but a reader sees the label "string-theory" at 90%.

## Checked and found right
Knob bits of borrowers: the status quo's gravity/cosmology/dynamics modules carry < 10 literal bits (harness/metadata.file_literals),
so loop-quantum-gravity at 50 bits and the fork at 45 are not under-charged for borrowed code. Selftest of the eval passes (noise
9%, oracle caught at 53 bits to match 31). data/nufit-6.0/check.py finds 18/18. PROVENANCE.md's sha256 matches the PDF.

## Not checked
The paper's correlation matrix (not on this machine; the eval says so). The fork's derivations/choose_interpolation.out and
bao_readings.out. Any cell outside galaxies, cosmology, lorentz/gw, gravity/gyroscope and the neutrino eval. The HTML rendering
itself beyond scoreboard/board.png.
