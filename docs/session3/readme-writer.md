# readme-writer: the README after the third session

Helper readme-writer, 2026-12-15 PST (2026-12-16 UTC). Paths touched: `README.md` and this file. Nothing was run
against any eval. The text was written from the files named below, read between 20:57 and 21:45 PST, and from the
lead's message of 21:43 PST about the page after two cold readers (commit d61e08e; rendering in /tmp/page2). The
numbers of the final run were placeholders until 22:20 PST, when the lead declared scoreboard/scoreboard.json final.

## What changed in README.md

1. "The idea in five lines", item 5: the cost axis is the description length (the compressed size of everything a
   row runs, borrowed code included; the row is run from a copy that holds exactly the charged text). "Bits told"
   is gone.
2. "The board": the five words the page uses for an answer (firm pass, fail, neither, out of scope, its own), defined
   once and used everywhere; the order of the page (the table of five rows and the findings, the words, the chart,
   badges, one row per main theory, claims, board); what each of the three pictures shows; the columns of the
   one-row table in their order, closeness last. The two Pareto panels are gone.
3. "What is on it": fourteen packs (from `ls evals` and the pack READMEs), the parts of the status quo as they are
   now, historical rivals, outsider and programme rows, the fifteen engineering rows with three findings, the
   comparison row of the fork, fixtures.
4. "What the board says about unification": rewritten to agree with scoreboard/FINDINGS.md as it stood in the working
   tree at 21:42 PST (where the two differ, FINDINGS wins), with /home/model/session3_results.md, the fluid4d and
   fork READMEs and evals/cross/README.md behind it.
5. "Where to look": CLAIMS, ENGINEERING, PARTS, ERAS, REPORT-3, REPORT-3b, tests/test_gaming.py, journal/0008,
   WHAT_IT_WOULD_TAKE, GAPS, QUESTIONS_FOR_THE_AUTHOR.
6. "Requirements": `.venv-eng`, `tools/pre_run_sync.sh`.

Length: 10,253 bytes before, about 22,000 after (the table of links is 3,800 of them). The brief asked for the
present length plus a third; what the brief and the two revisions ask for does not fit in that. If it has to be
shorter, the cheapest cuts are the clauses on what was added to the eight old packs, the list of main rows and the
column "= status quo / differs".

## Placeholders, and where each comes from in scoreboard/scoreboard.json

The README carried these placeholders until the final run. They were filled at 22:20 PST from the final
scoreboard/scoreboard.json (generated 2026-12-16 06:15 UTC, after the full run with probes) by the script at the end
of this file. The firm passes, fails and kbit are computed with the page's own functions (`harness/html.py`:
`_tally`, `_told`, `_bits`), so that the README and the table at the top of the page cannot differ.

| placeholder | field | final value |
|---|---|---|
| `<<rows_total>>` | number of entries of `theories` whose name does not start with `_cheat_` (the page's "show all N rows") | 160 |
| `<<evals_total>>` | `len(evals)` | 158 |
| `<<evals_counted>>` | number of entries of `evals` with `counts` true | 105 |
| `<<sq_firm>>`, `<<sq_fails>>` | counted evals on which `cells["status-quo::<eval>"]` is a firm pass, and a FAIL (`_tally`; equal to `theories[status-quo].counted_PASS` and `.counted_FAIL`) | 72, 11 |
| `<<gr_firm>>`, `<<lcdm_firm>>`, `<<sm_firm>>` | `_tally` of `general-relativity`, `lambda-cdm`, `standard-model` | 32, 38, 37 |
| `<<sq_firm_before_1930>>` | sum of `theories[status-quo].eras[e].PASS` over e = "before 1800", "1800-1899", "1900-1929" | 20 |
| `<<counted_before_1930>>` | sum of `theories[status-quo].eras[e].evals` over the same three eras | 35 |
| `<<fluid4d_firm>>` (three times), `<<fluid4d_fails>>` | `_tally` of `fluid4d` | 36, 5 |
| `<<patchwork_firm>>` | `_tally` of `_patchwork` | 37 |
| `<<fluid4d_kbit>>`, `<<patchwork_kbit>>` | `theories[<row>].complexity.description_bits` (plus `runtime_fit_bits`) over 1000, printed as the page prints it | 145, 132 |
| `<<fork_firm>>`, `<<fork_fails>>` | `_tally` of `asymmetric-tensor-fork` | 33, 13 |

## Statements without a placeholder, checked against the final board

The script prints each next to what the text says; its output at 22:20 PST agreed with every one.

- "Three counted evals now need two sectors of physics in one calculation", "the status quo passes all three, helium
  with an approximation that is marked on the cell", "each of its parts alone is out of scope on them":
  `theories[status-quo].eras["cross-sector"]` (3 evals, 3 firm) and the cells of cosmology/cmb-spectrum-firas,
  cross/big-g-matter-wave, cross/primordial-helium (flag `approximate` on the last; no part answers any of the three).
- "Five are on atoms ..., five on nuclei, alpha decay and hadrons ... and one on the weak lensing of galaxies", "on the
  lensing cell mond passes": the status quo's eleven FAIL cells by pack (atomic 5; nuclear 2, radiation 1, particle 2;
  galaxies 1) and `cells["mond::galaxies/kids-lensing-rar"]` (PASS). The wording is FINDINGS.md's.
- "no firm pass of its own" for fluid4d and for the fork: `theories[<row>].versus_reference.distinct_firm_pass` = 0.
- "7.6σ" and "8.4σ": `cells["<row>::dynamics/saturn-external-field-quadrupole"].sigma` for fluid4d and the fork.
- "where the author's printed law would pass": there is no cell for it (the frozen row `asymmetric-tensor` is out
  of scope on that eval); the statement is the fork README's (F1) and FINDINGS.md's.
- "which no local model passes": the rows whose claims say `entanglement: denied`. fluid4d, the two fork rows,
  local-hidden-variables, semiclassical-radiation and _patchwork fail all four; hydrino-gutcp, light-corpuscles and
  superdeterminism are out of scope on them.
- "The control does slightly better on both axes": 37 firm passes for 132 kbit against 36 for 145; 46 counted evals
  answered by each.
- "7 postulates (11 on the last board) and 6 parameters (18)": FINDINGS.md and session3_results.md; not a field of
  the board.
- "Of its 33 firm passes, 32 are ... Newton's, Maxwell's, Lorentz's, Bohr's or Einstein's answers; the other is the
  distance ladder, to which the author fitted the model's one number", "five declared departures, two of them imports
  from the MOND literature": FINDINGS.md (final) and the lead's message of 22:20 PST; the first was asked for by
  audit-evals-a at 21:57. Not fields of the board.
- "None of the added rows has a firm pass of its own": the only rows with one are mond and starobinsky-inflation,
  both from earlier sessions.

## Where each number in the text was read (tonight, in a file)

| in the README | read in |
|---|---|
| fourteen packs; fifteen engineering rows | `ls evals`, `ls -d theories/eng-*` |
| adapter of 30 to 200 lines | docs/ENGINEERING.md, first list |
| 3.8σ; 2.8σ for the 0.06 eV neutrino; 0.7σ like for like | docs/ENGINEERING.md, "Findings", first item; session3_results.md, th-engineering (a); FINDINGS.md |
| 5.1σ and 3.9σ on the distance ladder | docs/ENGINEERING.md, "Findings", second item; session3_results.md, th-engineering (b) |
| samarium-146 52%, platinum-190 31% | docs/ENGINEERING.md, table row eng-radioactivedecay (session3_results.md has +51.5% and +30.8%) |
| classic experiments from 1729 to 1923 | evals/electromagnetism/README.md, the table |
| discs at redshift 0.6 to 2.6 | evals/galaxies/README.md, row kmos3d-peak-speed |
| a 2010 table of the hydrogen lines belongs to 1885 | evals/atomic/hydrogen-levels/eval.yaml (`year: 2010`, `discovered: 1885`) |
| 7 postulates (11), 6 parameters (18) | scoreboard/FINDINGS.md; session3_results.md |
| 7.6σ; 8.4σ | theories/fluid4d/README.md, first screen; theories/asymmetric-tensor-fork/README.md, F1; the cells |
| eighteen questions | 18 numbered rows in theories/asymmetric-tensor-fork/docs/QUESTIONS_FOR_THE_AUTHOR.md at 22:19 PST (17 at 20:58; the brief said fifteen) |
| about half of the board cannot be reached without importing another theory whole | fork README ("about half of the board"), GAPS.md (49 of 105 in class D), WHAT_IT_WOULD_TAKE.md (51 of 90 need quantum mechanics, a charge or the Standard Model) |
| about 4 GB for .venv-eng | `du -sh .venv-eng` tonight: 3.9 GiB apparent size, 4.3 GB on disk. docs/ENGINEERING.md says 3.7 GB |
| about 500 MB for results/ | `du -sh results` at 22:20 PST, after the final full run with probes: 507 MB |

Why none of the three cross-sector evals can tell a unified theory from the status quo is taken from
FINDINGS.md ("any theory with universal gravity and a hot early universe passes them"), from evals/cross/README.md
("a union can borrow the finished calculation from the status quo; the board then draws that cell as the status
quo's"; "No published theory on this machine says atoms gravitate differently, so no row fails") and from the
pk-cross lines of session3_results.md ("NOT HONEST: that either tells a unified theory from the status quo").

## Links

Every link target of the README exists in the working tree at 22:20 PST (journal/0008 was the last to appear).

## The script

Run from the root of the repository: `python3 <this script> [scoreboard.json] [--fill]`. Without `--fill` it only
prints; with it, it replaces the placeholders in README.md.

```python
import json, re, sys
sys.path.insert(0, '.')
from harness import html                      # the page's own counting, so the README and the page cannot differ
b = json.load(open(sys.argv[1] if len(sys.argv) > 1 and not sys.argv[1].startswith('--') else 'scoreboard/scoreboard.json'))
rows = {r['theory']: r for r in b['theories']}
cells = b['cells']
counted = [e['id'] for e in b['evals'] if e.get('counts', True)]
sq = rows['status-quo']
early = ['before 1800', '1800-1899', '1900-1929']
tally = lambda name: html._tally(b, name)['all']          # firm, fail, rest (= neither), oos, evals
kbit = lambda name: html._bits(html._told(rows[name]))    # the 'cost, kbit' of the table at the top of the page
fill = {
    'rows_total': sum(1 for t in rows if not t.startswith('_cheat_')),
    'evals_total': len(b['evals']),
    'evals_counted': len(counted),
    'sq_firm': tally('status-quo')['firm'],
    'sq_fails': tally('status-quo')['fail'],
    'sq_firm_before_1930': sum(sq['eras'][e]['PASS'] for e in early),
    'counted_before_1930': sum(sq['eras'][e]['evals'] for e in early),
    'fluid4d_firm': tally('fluid4d')['firm'],
    'fluid4d_fails': tally('fluid4d')['fail'],
    'fluid4d_kbit': kbit('fluid4d'),
    'patchwork_firm': tally('_patchwork')['firm'],
    'patchwork_kbit': kbit('_patchwork'),
    'fork_firm': tally('asymmetric-tensor-fork')['firm'],
    'fork_fails': tally('asymmetric-tensor-fork')['fail'],
    'gr_firm': tally('general-relativity')['firm'],
    'lcdm_firm': tally('lambda-cdm')['firm'],
    'sm_firm': tally('standard-model')['firm'],
}
for k, v in fill.items():
    print(f'<<{k}>> = {v}')
print('--- statements without a placeholder')
verdict = lambda t, e: (cells.get(t + '::' + e) or {}).get('verdict')
fails = lambda t: [e for e in counted if verdict(t, e) == 'FAIL']
for t in ('status-quo', 'fluid4d', '_patchwork', 'asymmetric-tensor-fork'):
    print(t, 'counted_FAIL in the json:', rows[t].get('counted_FAIL'), '| fails:', fails(t))
sqf = fails('status-quo')
print('status quo fails by pack:', {p: sum(e.split('/')[0] == p for e in sqf) for p in sorted({e.split('/')[0] for e in sqf})}, '(text: five on atoms; five on nuclei, alpha decay and hadrons; one on the weak lensing of galaxies, where mond passes:', verdict('mond', 'galaxies/kids-lensing-rar'), ')')
cs = sq['eras'].get('cross-sector', {})
print('cross-sector counted evals:', cs.get('evals'), 'status quo firm:', cs.get('PASS'), '(text: three, all passed)')
dom = {'gravity': 's', 'cosmology': 's', 'electromagnetism': 'f', 'quantum': 'f', 'nuclear': 'f', 'particle': 'f', 'thermal': 't'}
parts = [t for t, r in rows.items() if r['kind'] == 'status-quo-part']
for e in b['evals']:
    if e.get('counts', True) and len({dom[s] for s in e.get('sectors', [])}) >= 2:
        c = cells.get('status-quo::' + e['id']) or {}
        print('  ', e['id'], e['sectors'], 'status quo:', c.get('verdict'), c.get('flags'), 'parts that answer:', [t for t in parts if verdict(t, e['id']) not in (None, 'ABSTAIN')], '(text: none; helium marked approximate)')
for t in ('fluid4d', 'asymmetric-tensor-fork'):
    print(t, 'firm passes of its own:', rows[t]['versus_reference']['distinct_firm_pass'], '(text: none)')
print('fluid4d and _patchwork answer', tally('fluid4d')['evals'] - tally('fluid4d')['oos'], 'and', tally('_patchwork')['evals'] - tally('_patchwork')['oos'], 'counted evals; text: the control does slightly better on both axes')
for t in ('fluid4d', 'asymmetric-tensor-fork', 'asymmetric-tensor', 'mond'):
    c = cells.get(t + '::dynamics/saturn-external-field-quadrupole')
    print('Saturn quadrupole,', t, ':', c and (c['verdict'], c.get('sigma') and round(c['sigma'], 1)), '(text: fluid4d fail 7.6 sigma, fork fail 8.4 sigma)')
bell = ['quantum/bell-atoms-munich-2016', 'quantum/bell-photons-innsbruck-1998', 'quantum/bell-photons-nist-2015', 'quantum/ghz-four-photons-2003']
for t, r in rows.items():
    if (r.get('claims') or {}).get('entanglement') == 'denied':
        print('row that denies entanglement:', t, [verdict(t, e) for e in bell], '(text: no local model passes)')
own = [t for t, r in rows.items() if r['kind'] not in ('status-quo', 'fixture', 'status-quo-part', 'engineering') and (r.get('versus_reference') or {}).get('distinct_firm_pass', 0) > 0]
print('rows with a firm pass of their own:', own, '(text: none of the rows added in the third session)')
if '--fill' in sys.argv:
    text = open('README.md').read()
    for k, v in fill.items():
        text = text.replace(f'<<{k}>>', str(v))
    left = re.findall(r'<<[^>]+>>', text)
    assert not left, left
    open('README.md', 'w').write(text)
    print('README.md filled')
```
