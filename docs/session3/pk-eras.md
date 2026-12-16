# pk-eras: the 'discovered' field (age of discovery)

Session 3, helper pk-eras, 2026-12-16 UTC (evening of 15 December PST). Paths touched: every `evals/*/*/eval.yaml`
(two added lines each), `evals/ERAS.md` (one appended section between markers) and this file. No theory, no harness.

## What was asked

The board's era columns were fed by `year`, the year of the measurement scored. By that dating 91 of the 107 counted
evals fall in 1975 to today and one in 1930-1974, because a 2010 compilation of the hydrogen spectrum is dated 2010.
The owner asked for evals by age of discovery. Every eval now carries, directly after `year`:

    discovered: <year the effect or quantity asked about was first established by measurement>
    discovered_note: "<who, what; the alternative where there is one; '(from memory)' or the file that states it>"

## What was done

- One table (eval id -> year, note) was written in one pass for the 149 evals present at the start, before looking at
  any score or at which row answers which eval. Five evals that other helpers committed during the pass were added
  as they appeared (particle/neutrality-of-matter-sf6, matter/helium-refractivity-1976,
  matter/gas-dispersion-vacuum-uv-1976, matter/noble-condensed-dispersion-1969,
  matter/noble-liquids-clausius-mossotti-1969). 154 evals carry the field.
- A script inserted the two lines after the single top-level `year:` line of each file and asserted that the parsed
  YAML is otherwise identical. `git diff --numstat` showed 2 added, 0 removed for every file; commits are per pack
  and path-scoped. Ten notes were then amended (one line each) to cite a file on this machine.
- Checks: `yaml.safe_load` on every eval.yaml; `./pe list` exits 0; `./pe selftest` green on
  atomic/hydrogen-levels, gravity/mercury-perihelion and particle/w-mass after the edit (the data checksums are of
  the data files, not of eval.yaml).
- `evals/ERAS.md` has a section "Age of discovery": the rules, the table, the counts, and the list of dates that
  decide an era.

## Counts (counted evals, 107 of 154)

| era | by discovered | by year |
|---|---|---|
| before 1800 | 8 | 5 |
| 1800-1899 | 14 | 4 |
| 1900-1929 | 16 | 6 |
| 1930-1974 | 25 | 1 |
| 1975 to today | 44 | 91 |

69 evals change era between the two datings.

## What is honest to claim, and what is not

- The dates are one person's recall of the history of physics, written quickly. Almost every note ends "(from
  memory)" and means it. Ten notes cite a local file with the OCR line: Newton's pendulums (Principia), Ishino 1917 as
  quoted by Compton 1923, Weber and Kohlrausch 1856 (Maxwell's Treatise, Art. 771), "Leverrier: 1859; and Newcomb:
  1895" (Einstein's popular book), Perrin 1908 (Millikan's The Electron), Cavendish 1773 and "a fiftieth part"
  (Maxwell's edition of Cavendish), Wilcke 1757 (Mottelay).
- A date wrong by a few years inside an era changes nothing on the board. The dates that decide an era are listed in
  `evals/ERAS.md` under "Dates that decide an era" with the alternative and the rule applied. Three of them are
  judgement calls that a reviewer may well reverse: free fall (1687, Newton, against the brief's suggestion of
  Eotvos 1889), the triboelectric series (1757, where the scored quantity, a charge per area, was first measured in
  the 1960s), and the extra solar-system acceleration (1895, Newcomb).
- The dates I am least sure of, all from memory and none checked against a file: Ketteler 1865 (dispersion of gases),
  L. Lorenz 1880 (liquid against vapour), Rayleigh 1896 (helium), Schueler and Werner 1925 (Li+), Franck and Knipping
  1919 (helium), Piccard and Kessler 1925 (neutrality), Bothe and Becker 1930 as the first level among the N = Z
  nuclei, Dunning et al. 1935, Fowler, Delsasso and Lauritsen 1936, Rasetti 1941, Mason et al. 1949, Hopper and
  Biswas 1950, Savedoff 1956, Fazzini et al. 1958, Ashmore et al. 1960, the g meson 1965, Warner and Nather 1969,
  the iota(1440) 1980, AMY 1989, Sandage and Perelmuter 1991, Songaila et al. 1994, Collett et al. 1995, Vogt et al.
  1996, Fixler et al. 2007, Neely et al. 2010, Blanchet and Novak 2011. None of these is at an era boundary except
  where the table in ERAS.md says so.
- The field does not say when a theory explained the effect, and it is not evidence for or against any row.
- No row's answers were looked at while the dates were chosen. The rules were fixed first; rule 4 (the earliest of
  several quantities) was added while writing the table, before any count was made, because several evals ask more
  than one quantity.

## To regenerate

The section sits in the hand-kept part of `evals/ERAS.md`, above the marker of `docs/session3/eras_rows.py` (that script rewrites everything below its marker, and takes any table row that starts with a bare eval id as already listed: the eval ids in this section are therefore in backticks; `python3 docs/session3/eras_rows.py --check` passes with it in place). The table between the markers `<!-- age-of-discovery: begin ... -->` and
`<!-- age-of-discovery: end -->` is generated from the eval.yaml files: for each eval read `id`, `discovered`,
`year`, `counts` and `discovered_note`; the era boundaries are those of `harness/ledger.py` (ERAS). The
"Dates that decide an era" table is hand-written. An eval added later needs its two lines written by its author; the
insertion script was:

```python
import yaml,glob,os,json,sys
os.chdir(os.path.expanduser('~/physics-evals'))
T=json.load(open('/tmp/pk_eras_table.json'))
missing=[];done=0
import subprocess
tracked=set(subprocess.check_output(['git','ls-files','evals'],text=True).split('\n'))
for f in sorted(glob.glob('evals/*/*/eval.yaml')):
    if f not in tracked: print('untracked, skipped',f); continue
    txt=open(f).read()
    d=yaml.safe_load(txt)
    eid=d['id']
    assert f=='evals/'+eid+'/eval.yaml',(f,eid)
    if '\ndiscovered:' in txt: continue
    if eid not in T: missing.append(eid); continue
    y,note=T[eid]
    assert '"' not in note and '\\' not in note
    lines=txt.split('\n')
    idx=[i for i,l in enumerate(lines) if l.startswith('year:')]
    assert len(idx)==1,(f,idx)
    lines[idx[0]+1:idx[0]+1]=['discovered: %d'%y,'discovered_note: "%s"'%note]
    new='\n'.join(lines)
    d2=yaml.safe_load(new)
    assert d2['discovered']==y and d2['discovered_note']==note
    d2.pop('discovered');d2.pop('discovered_note')
    assert d2==d,f
    open(f,'w').write(new); done+=1
print('done',done,'missing',missing)
print('in table but no file:',[k for k in T if not os.path.exists('evals/'+k+'/eval.yaml')])
```

## What I would do next

- Have a second reader check the "Dates that decide an era" table; it is short and it is where the field has leverage.
- Replace "(from memory)" by a source for the thirty-odd dates between 1925 and 1975: a history of nuclear and
  particle physics (Pais, Inward Bound, or the PDG's historical notes) on this machine would settle most of them.
