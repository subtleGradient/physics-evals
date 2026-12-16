
import json, sys
s=json.load(open('/home/model/physics-evals/scoreboard/scoreboard.json'))
print(s['generated'], s['commit'], 'packs', s['packs'], 'preview', s['preview_packs'], 'evals', len(s['evals']), 'counted', sum(e['counts'] for e in s['evals']))
rows=[]
for t in s['theories']:
    v=t['versus_reference']; sh=t.get('sharing') or {}
    rows.append((t['theory'], t['kind'], t['built_here'], round(t['description_bits']), round(t['metadata']['own_code_bits']), round(t['metadata']['borrowed_code_bits']), round(t['knob_bits']), sh.get('shared_core'), sh.get('imported_share'), sh.get('packs'), sh.get('executed_bytes'), t['counted_PASS'], v['own_code_answers'], v['own_code_firm_pass'], v['own_code_firm_unqualified'], v['distinct_firm_pass'], v['identical'], t['evals_answered'], round(t['breadth'],3), t['metadata']['languages']))
key = sys.argv[1] if len(sys.argv)>1 else 'firm'
rows.sort(key=lambda r: -(r[13] if key=='own' else r[11]))
print('theory kind built desc own_bits lent_bits knob shared imported packs exec firm own_ans own_firm own_firm_unq distinct_firm identical answered breadth')
for r in rows:
    print(' | '.join(str(round(x,3)) if isinstance(x,float) else str(x) for x in r[:19]), '|', ','.join(r[19].keys()))
