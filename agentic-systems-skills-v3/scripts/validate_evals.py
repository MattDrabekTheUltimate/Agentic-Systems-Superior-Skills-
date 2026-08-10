#!/usr/bin/env python3
from __future__ import annotations
from pathlib import Path
import json,yaml
from collections import defaultdict

ROOT=Path(__file__).resolve().parents[1]
SKILLS={p.parent.name for p in (ROOT/'skills').glob('*/*/SKILL.md')}

def load_jsonl(path):
    rows=[]; errors=[]; ids=set()
    if not path.exists(): return [],[f'missing {path.relative_to(ROOT)}']
    for i,line in enumerate(path.read_text(encoding='utf-8').splitlines(),1):
        if not line.strip(): continue
        try:r=json.loads(line)
        except Exception as e: errors.append(f'{path.name}:{i}: invalid JSON: {e}'); continue
        rid=r.get('id')
        if not isinstance(rid,str) or not rid: errors.append(f'{path.name}:{i}: missing id')
        elif rid in ids: errors.append(f'{path.name}:{i}: duplicate id {rid}')
        ids.add(rid); rows.append((i,r))
    return rows,errors

def main():
    errors=[]
    routing,e=load_jsonl(ROOT/'evals/routing.jsonl'); errors+=e
    coverage=defaultdict(int)
    for i,r in routing:
        if 'prompt' not in r or not isinstance(r.get('prompt'),str): errors.append(f'routing.jsonl:{i}: missing prompt')
        exp=r.get('expected'); trig=r.get('should_trigger')
        if exp is not None and exp not in SKILLS: errors.append(f'routing.jsonl:{i}: unknown expected {exp!r}')
        if trig is False and exp is not None: errors.append(f'routing.jsonl:{i}: negative case must have expected=null')
        if trig is True and exp is None: errors.append(f'routing.jsonl:{i}: positive case must have expected skill')
        if exp in SKILLS: coverage[exp]+=1
    for s in sorted(SKILLS):
        if coverage[s] < 2: errors.append(f'routing coverage: {s} has {coverage[s]} positive cases; require >=2')

    conflicts,e=load_jsonl(ROOT/'evals/routing_conflicts.jsonl'); errors+=e
    pair_sides=defaultdict(set)
    for i,r in conflicts:
        pair=r.get('pair'); exp=r.get('expected')
        if not isinstance(pair,list) or len(pair)!=2 or any(s not in SKILLS for s in pair): errors.append(f'routing_conflicts.jsonl:{i}: invalid pair {pair!r}'); continue
        if exp not in pair: errors.append(f'routing_conflicts.jsonl:{i}: expected must be one member of pair')
        if not isinstance(r.get('prompt'),str): errors.append(f'routing_conflicts.jsonl:{i}: missing prompt')
        pair_sides[tuple(sorted(pair))].add(exp)
    comp=yaml.safe_load((ROOT/'composition.yaml').read_text(encoding='utf-8')) or {}
    declared={tuple(sorted(x['skills'])) for x in comp.get('routing_boundaries',[]) if isinstance(x.get('skills'),list) and len(x['skills'])==2}
    if set(pair_sides) != declared:
        errors.append(f'conflict-pair coverage mismatch: missing={sorted(declared-set(pair_sides))} extra={sorted(set(pair_sides)-declared)}')
    for pair,sides in pair_sides.items():
        if sides != set(pair): errors.append(f'conflict pair {pair} must test both routing directions')

    compositions,e=load_jsonl(ROOT/'evals/composition.jsonl'); errors+=e
    hard={(x['before'],x['after']) for x in comp.get('hard_precedence',[]) if x.get('before') in SKILLS and x.get('after') in SKILLS}
    for i,r in compositions:
        seq=r.get('expected_sequence')
        if not isinstance(seq,list) or len(seq)<2 or any(s not in SKILLS for s in seq): errors.append(f'composition.jsonl:{i}: invalid expected_sequence'); continue
        if len(seq)!=len(set(seq)): errors.append(f'composition.jsonl:{i}: duplicate skill in expected_sequence')
        pos={s:j for j,s in enumerate(seq)}
        for a,b in hard:
            if a in pos and b in pos and pos[a]>pos[b]: errors.append(f'composition.jsonl:{i}: violates precedence {a} -> {b}')
    print(f"Routing evals: {len(routing)} | Conflict evals: {len(conflicts)} | Composition evals: {len(compositions)} | Errors: {len(errors)}")
    for x in errors: print('ERROR',x)
    return 1 if errors else 0
if __name__=='__main__': raise SystemExit(main())
