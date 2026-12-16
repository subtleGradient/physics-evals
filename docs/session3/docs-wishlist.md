# docs-wishlist: how docs/DATA_WISHLIST.md was merged (session 3)

Written 2026-12-16 (UTC). Brief: merge every data and harness wish of the session into one ranked document.
No eval was run and no theory, eval or harness file was touched. Paths: docs/DATA_WISHLIST.md (replaced; the
earlier versions are in git, first 0025975, last 34170ac) and this file.

## Sources read

- docs/session3/*.md: the sections headed "Data wish list", "Not built, and why", "Data the owner could
  supply", "Surveyed and not built", "Harness wish" of all nineteen files.
- /home/model/session3_wishes.md, session3_results.md, session3_todo.md (the lead's notes).
- theories/fluid4d/docs/WHAT_IT_WOULD_TAKE.md (the list after "what would decide the rest").
- theories/asymmetric-tensor-fork/docs/QUESTIONS_FOR_THE_AUTHOR.md (all seventeen questions and "Data that
  would decide what is open"); GAPS.md only by search for the white-dwarf slot.
- docs/CLAIMS.md: the lines with "from memory" (75) and the count of "our reading" (170).
- The counts_note of every eval.yaml with counts: false, read for the ones that name missing data.
- The earlier docs/DATA_WISHLIST.md in full.

## What was checked, and how

- "Not on this machine": a list of file names under ~/Uploads (without the Lean and mathematics folders and
  the collaborator's repository) and under data/ was searched by pattern. The patterns with no hit are
  listed at the end of the wish list. The text of PDFs was not searched.
- "Satisfied": an eval is named as satisfying an old wish only if git shows its eval.yaml was added after
  the first version of the wish list (commit 0025975).
- "Used" for an uploads folder: its name appears in a file under data/, evals/ or theories/. For the
  folders with no hit, arXiv numbers and record numbers of their files were searched as well (none found
  for 04_hepdata-exotic-hadrons-glueballs, 11_arxiv-subatomic-data-papers, 22_google-patents).
- The two copies of folder 31 were compared with diff: they differ only in header lines with a contact address.

## Corrections this merge made to the helpers' wishes

- Five papers that docs/session3/claims-existing.md asks for are on this machine by arXiv number
  (1611.02269, 1507.01019, 0912.0208, astro-ph/0505266, astro-ph/0403694), and so are reviews that cover
  MOND's external field effect, loop quantum cosmology and the string dimension count. They are listed in
  section 3 as reading jobs. That each file is the paper named is inferred from its number and folder; I did
  not open the PDFs.
- The lattice glueball papers that pk-hadrons wished for are in Uploads/11_arxiv-subatomic-data-papers,
  a folder no helper was given.
- th-qg's table lists TeV-photon limits and scalar gravitational-wave polarization as missing; both have
  evals now (lorentz/vacuum-dispersion-lhaaso, lorentz/gw-polarization), so they are not repeated.
- pk-quantum says no collapse row was written; rows csl and csl-adler exist now.
- The earlier list said the deuterium value of Cooke et al. was typed; the provenance file says it is quoted
  from the Planck paper. The wish list now says second-hand.
- The counts_note of matter/bec-vortex-dipole and matter/glass-maxwell-loss-peak wait for a pack with
  three measured evals; three counted refractivity evals exist. Reported to the lead as a note.

## What is from memory

Every name, journal reference and arXiv number of a paper that is not on this machine, as carried over from
the helpers' notes and the earlier list. I added none of my own except the description "Planck Legacy
Archive power-spectrum files". No measured number in the wish list is from memory: the few numbers quoted
(10.9σ, 4.7σ, 2.1 to 4.6 against 5.25, 1.31 solar masses, one in 24, 586 galaxies, 95 torques) are copied
from the files named beside them.

## Not done

- The ranking of the top ten is a judgement (rows separated, sectors crossed, whether anything else on the
  board can decide the question). It was not discussed with the reviewers.
- GAPS.md of the fork (45 kB) was not read line by line.
- No wish was checked against the internet; the machine cannot reach it.
