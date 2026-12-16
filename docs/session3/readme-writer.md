# readme-writer: the README after the third session

Helper readme-writer, 2026-12-15 PST (2026-12-16 UTC). Paths touched: `README.md` and this file. Nothing was run
against any eval. The first draft was written from the files named below, read between 20:57 and 21:00 PST, and from
the committed board of 04:36 UTC (commit aae0b62), which is not the final run.

## What changed in README.md

1. "The idea in five lines", item 5: the cost axis is the description length (the compressed size of everything a
   row runs, borrowed code included; the row is run from a copy that holds exactly the charged text). "Bits told"
   is gone.
2. "The board": the order of the page as `harness/html.py` of the worktree writes it (words, findings, one chart,
   badges, one row per main theory, claims, board); what each of the three pictures shows; one line each for the five
   eras, cross-sector, imported, description kbit. The two Pareto panels are gone.
3. "What is on it": fourteen packs (from `ls evals` and the pack READMEs), the parts of the status quo as they are
   now, historical rivals, outsider and programme rows, the fifteen engineering rows with three findings, the
   comparison row of the fork, fixtures.
4. "What the board says about unification": rewritten from /home/model/session3_results.md (the block
   "FINALS RECEIVED 20:18-20:58 PST"), the fluid4d and fork READMEs and evals/cross/README.md.
5. "Where to look": CLAIMS, ENGINEERING, PARTS, ERAS, REPORT-3, REPORT-3b, tests/test_gaming.py, journal/0008,
   WHAT_IT_WOULD_TAKE, GAPS, QUESTIONS_FOR_THE_AUTHOR.
6. "Requirements": `.venv-eng`, `tools/pre_run_sync.sh`.

Length: 10,253 bytes before, about 19,600 after (the table of links is 3,700 of them). The brief asked for the present length plus a third; what the brief
lists does not fit in that. If it has to be shorter, the cheapest cuts are the clauses on what was added to the eight
old packs and the list of main rows.

## Placeholders, and the field of scoreboard/scoreboard.json each comes from

| placeholder | field | value on the board of 04:36 UTC (not final) |
|---|---|---|
| `<<rows_total>>` | number of entries of `theories` whose name does not start with `_cheat_` (the page's "show all N rows") | 151 |
| `<<evals_total>>` | `len(evals)` | 146 |
| `<<evals_counted>>` (twice) | number of entries of `evals` with `counts` true | 102 |
| `<<sq_firm>>` | `theories[status-quo].counted_PASS` | 70 |
| `<<sq_firm_before_1930>>` | sum of `theories[status-quo].eras[e].PASS` over e = "before 1800", "1800-1899", "1900-1929" | 13 (eras still by `year` on that board) |
| `<<counted_before_1930>>` | sum of `theories[status-quo].eras[e].evals` over the same three eras | 15 (the same caveat) |
| `<<fluid4d_counted_fails>>` | number of `cells["fluid4d::<eval>"]` with verdict FAIL on counted evals | 5 |
| `<<fork_counted_fails>>` | the same for `asymmetric-tensor-fork` | 12 |

## Statements without a placeholder that the final run must confirm

The script below prints each next to what the text says.

- "Three counted evals now need two sectors in one calculation", "the status quo passes all three", "each of its
  parts alone is out of scope on them": `theories[status-quo].eras["cross-sector"]` (`evals`, `PASS`) and the parts'
  cells on cosmology/cmb-spectrum-firas, cross/big-g-matter-wave, cross/primordial-helium. On the board of 04:36 the
  column counts four: quantum/collapse-radiation-gran-sasso was still tagged with gravity. Its eval.yaml now says
  `sectors: [quantum]` (the lead's ruling), so the final run should count three.
- "fluid4d has no firm pass of its own", the fork "has no firm pass of its own that the status quo lacks":
  `theories[<row>].versus_reference.distinct_firm_pass` = 0.
- "7.6σ": `cells["fluid4d::dynamics/saturn-external-field-quadrupole"].sigma`; "8.4σ": the same cell of the fork.
- "the author's printed law passes, by the calculation in the fork's README": there is no cell for it. The frozen row
  `asymmetric-tensor` had no result on that eval at 04:36. If the final run gives it one, the sentence can cite the cell.
- "fail every local model that answers them": the rows whose claims say `entanglement: denied`. At 04:36 fluid4d, the
  two fork rows, local-hidden-variables, semiclassical-radiation and _patchwork fail all four; hydrino-gutcp,
  light-corpuscles and superdeterminism decline.
- "_patchwork answers the same evals, fails the same tests and has the shorter description": 41 and 41 answered, the
  same five counted FAILs, 124 and 127 kbit on the board of 04:36; 46 and 46, the same five, 131.6 and 144.8 kbit in
  the spot run from stages of 21:25 to 21:30 PST (theories/fluid4d/README.md, "The control").
- "None of the added rows has a firm pass of its own that the status quo lacks": at 04:36 the only rows with one
  are mond and starobinsky-inflation, both from earlier sessions.

## Where each number in the text was read (tonight, in a file)

| in the README | read in |
|---|---|
| fourteen packs; fifteen engineering rows | `ls evals`, `ls -d theories/eng-*` |
| adapter of 30 to 200 lines | docs/ENGINEERING.md, first list |
| 3.8σ; 2.8σ for the 0.06 eV neutrino; 0.7σ like for like | docs/ENGINEERING.md, "Findings", first item; /home/model/session3_results.md, th-engineering (a) |
| 5.1σ and 3.9σ on the distance ladder | docs/ENGINEERING.md, "Findings", second item; session3_results.md, th-engineering (b) |
| samarium-146 52%, platinum-190 31% | docs/ENGINEERING.md, table row eng-radioactivedecay (session3_results.md has +51.5% and +30.8%) |
| classic experiments from 1729 to 1923 | evals/electromagnetism/README.md, the table |
| discs at redshift 0.6 to 2.6 | evals/galaxies/README.md, row kmos3d-peak-speed |
| a 2010 table of the hydrogen lines belongs to 1885 | evals/atomic/hydrogen-levels/eval.yaml (`year: 2010`, `discovered: 1885`) |
| seven postulates instead of eleven; six parameters instead of eighteen; nothing fitted at run time | session3_results.md, "fluid-2 + fluid-3" |
| 7.6σ | theories/fluid4d/README.md, first screen |
| 8.4σ | theories/asymmetric-tensor-fork/README.md, F1 |
| seventeen questions | 17 numbered rows in theories/asymmetric-tensor-fork/docs/QUESTIONS_FOR_THE_AUTHOR.md (the brief said fifteen; the lead confirmed seventeen) |
| about half of the board cannot be reached without importing another theory whole | fork README ("about half of the board"), GAPS.md (49 of 105 in class D), WHAT_IT_WOULD_TAKE.md (51 of 90 need quantum mechanics, a charge or the Standard Model) |
| about 4 GB for .venv-eng | `du -sh .venv-eng` tonight: 3.9 GiB apparent size, 4.3 GB on disk. docs/ENGINEERING.md says 3.7 GB |
| some hundreds of megabytes for results/ | `du -sh results` tonight: 446 MB (not a clean full run, so no figure is given) |

Why none of the three cross-sector evals can tell a unified theory from the status quo is taken from
evals/cross/README.md ("Both evals are single measurements. Both can be passed by any theory in which gravity couples to
everything alike and the early universe was hot"; "a union can borrow the finished calculation from the status quo; the
board then draws that cell as the status quo's"), from docs/session3/pk-decisive.md ("The status quo's pass consists of
two textbook results") and from the pk-cross lines of session3_results.md ("NOT HONEST: that either tells a unified
theory from the status quo").

## Links in the README that did not exist when the draft was committed

- journal/0008-eras-engineering-and-a-charge-that-runs.md (the lead is writing it)
- tests/test_gaming.py (in the worktree /tmp/pe-dev, to be merged)

## The script (run from the root of the repository; `--fill` replaces the placeholders in README.md)

```python
import json, re, sys, os
b = json.load(open('scoreboard/scoreboard.json'))
rows = {r['theory']: r for r in b['theories']}
cells = b['cells']
counted = {e['id'] for e in b['evals'] if e.get('counts', True)}
sq = rows['status-quo']
early = ['before 1800', '1800-1899', '1900-1929']
def fails(t):
    return sorted(k.split('::')[1] for k, v in cells.items()
                  if k.startswith(t + '::') and k.split('::')[1] in counted and v.get('verdict') == 'FAIL')
fill = {
    'rows_total': sum(1 for t in rows if not t.startswith('_cheat_')),
    'evals_total': len(b['evals']),
    'evals_counted': len(counted),
    'sq_firm': sq['counted_PASS'],
    'sq_firm_before_1930': sum(sq['eras'][e]['PASS'] for e in early),
    'counted_before_1930': sum(sq['eras'][e]['evals'] for e in early),
    'fluid4d_counted_fails': len(fails('fluid4d')),
    'fork_counted_fails': len(fails('asymmetric-tensor-fork')),
}
for k, v in fill.items():
    print(f'<<{k}>> = {v}')
print('--- facts the text states without a placeholder')
cs = sq['eras'].get('cross-sector', {})
print('cross-sector counted evals:', cs.get('evals'), 'status quo firm:', cs.get('PASS'), '(text: three, all passed)')
dom = {'gravity': 's', 'cosmology': 's', 'electromagnetism': 'f', 'quantum': 'f', 'nuclear': 'f', 'particle': 'f', 'thermal': 't'}
parts = [t for t, r in rows.items() if r['kind'] == 'status-quo-part']
for e in b['evals']:
    if e.get('counts', True) and len({dom[s] for s in e.get('sectors', [])}) >= 2:
        answering = [t for t in parts if (cells.get(t + '::' + e['id']) or {}).get('verdict') not in (None, 'ABSTAIN')]
        print('  ', e['id'], e['sectors'], 'status quo:', (cells.get('status-quo::' + e['id']) or {}).get('verdict'), 'parts that answer:', answering)
for t in ('fluid4d', 'asymmetric-tensor-fork'):
    print(t, 'own firm passes the status quo lacks:', rows[t]['versus_reference']['distinct_firm_pass'], '(text: none); counted FAILs:', fails(t))
print('_patchwork counted FAILs:', fails('_patchwork'), 'answered', rows['_patchwork']['evals_answered'], 'kbit', round(rows['_patchwork']['complexity']['description_bits'] / 1000))
print('fluid4d answered', rows['fluid4d']['evals_answered'], 'kbit', round(rows['fluid4d']['complexity']['description_bits'] / 1000))
for t in ('fluid4d', 'asymmetric-tensor-fork', 'asymmetric-tensor', 'mond'):
    c = cells.get(t + '::dynamics/saturn-external-field-quadrupole')
    print('Cassini quadrupole,', t, ':', c and (c['verdict'], c.get('sigma') and round(c['sigma'], 1)), '(text: fluid4d 7.6 sigma FAIL; original passes where the fork fails)')
bell = ['quantum/bell-atoms-munich-2016', 'quantum/bell-photons-innsbruck-1998', 'quantum/bell-photons-nist-2015', 'quantum/ghz-four-photons-2003']
for t, r in rows.items():
    if (r.get('claims') or {}).get('entanglement') == 'denied':
        print('local row', t, [(cells.get(t + '::' + e) or {}).get('verdict') for e in bell])
print('rows with an own firm pass the status quo lacks:', [t for t, r in rows.items() if r['kind'] not in ('status-quo', 'fixture', 'status-quo-part', 'engineering') and (r.get('versus_reference') or {}).get('distinct_firm_pass', 0) > 0], '(text: none of the rows added in the third session)')
if '--fill' in sys.argv:
    text = open('README.md').read()
    for k, v in fill.items():
        text = text.replace(f'<<{k}>>', str(v))
    left = re.findall(r'<<[^>]+>>', text)
    assert not left, left
    open('README.md', 'w').write(text)
    print('README.md filled')
```
