#!/usr/bin/env python3
from __future__ import annotations
from pathlib import Path
from collections import defaultdict, deque
import yaml

ROOT=Path(__file__).resolve().parents[1]

def skill_names():
    return {p.parent.name for p in (ROOT/'skills').glob('*/*/SKILL.md')}

def has_cycle(edges, nodes):
    adj=defaultdict(list); indeg={n:0 for n in nodes}
    for a,b in edges:
        adj[a].append(b); indeg[b]+=1
    q=deque(sorted(n for n,d in indeg.items() if d==0)); seen=0
    while q:
        n=q.popleft(); seen+=1
        for m in adj[n]:
            indeg[m]-=1
            if indeg[m]==0: q.append(m)
    return seen != len(nodes)

def main():
    errors=[]; data=yaml.safe_load((ROOT/'composition.yaml').read_text(encoding='utf-8')) or {}
    skills=skill_names(); edges=[]
    for i,row in enumerate(data.get('hard_precedence',[]),1):
        a,b=row.get('before'),row.get('after')
        if a not in skills: errors.append(f'precedence {i}: unknown before {a!r}')
        if b not in skills: errors.append(f'precedence {i}: unknown after {b!r}')
        if a==b: errors.append(f'precedence {i}: self edge')
        if a in skills and b in skills: edges.append((a,b))
    if has_cycle(edges,skills): errors.append('hard_precedence contains a cycle')
    pairs=set()
    for i,row in enumerate(data.get('routing_boundaries',[]),1):
        pair=row.get('skills')
        if not isinstance(pair,list) or len(pair)!=2: errors.append(f'boundary {i}: skills must contain exactly two names'); continue
        if any(s not in skills for s in pair): errors.append(f'boundary {i}: unknown skill in {pair}')
        key=tuple(sorted(pair))
        if key in pairs: errors.append(f'boundary {i}: duplicate pair {key}')
        pairs.add(key)
        if not str(row.get('split','')).strip(): errors.append(f'boundary {i}: missing split')
    for i,row in enumerate(data.get('composition_patterns',[]),1):
        seq=row.get('sequence')
        if not isinstance(seq,list) or len(seq)<2: errors.append(f'pattern {i}: sequence must have >=2 skills'); continue
        unknown=[s for s in seq if s not in skills]
        if unknown: errors.append(f'pattern {i}: unknown skills {unknown}')
        if len(seq)!=len(set(seq)): errors.append(f'pattern {i}: duplicate skill in sequence')
    print(f"Composition edges: {len(edges)} | Boundaries: {len(pairs)} | Errors: {len(errors)}")
    for e in errors: print('ERROR',e)
    return 1 if errors else 0

if __name__=='__main__': raise SystemExit(main())
