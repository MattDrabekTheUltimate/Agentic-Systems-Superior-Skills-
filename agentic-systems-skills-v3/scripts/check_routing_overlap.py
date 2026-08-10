#!/usr/bin/env python3
from __future__ import annotations
from pathlib import Path
import itertools,re,yaml
from validate_skills import parse_frontmatter

ROOT=Path(__file__).resolve().parents[1]
STOP=set('a an and or the to of for with by from on in when use using skill skills agent agents workflow work not this that is are be it its into after before where should'.split())

def tokens(s):
    return {w for w in re.findall(r'[a-z0-9-]+',s.lower()) if len(w)>2 and w not in STOP}

def main():
    comp=yaml.safe_load((ROOT/'composition.yaml').read_text(encoding='utf-8')) or {}
    boundaries={tuple(sorted(r['skills'])) for r in comp.get('routing_boundaries',[]) if isinstance(r.get('skills'),list) and len(r['skills'])==2}
    desc={}
    for f in (ROOT/'skills').glob('*/*/SKILL.md'):
        d,_=parse_frontmatter(f.read_text(encoding='utf-8')); desc[d['name']]=d['description']
    findings=[]; errors=[]
    for a,b in itertools.combinations(sorted(desc),2):
        ta,tb=tokens(desc[a]),tokens(desc[b]); union=ta|tb
        score=(len(ta&tb)/len(union)) if union else 0.0
        covered=tuple(sorted((a,b))) in boundaries
        findings.append((score,a,b,covered))
        if score>=0.10 and not covered:
            errors.append(f'description overlap >= 0.10 without routing boundary: {a} <-> {b} ({score:.2f})')
    findings.sort(reverse=True)
    print('Top lexical routing overlaps:')
    for score,a,b,covered in findings[:12]: print(f"  {score:.2f} {a} <-> {b} boundary={'yes' if covered else 'no'}")
    print(f"Overlap-policy errors: {len(errors)}")
    for e in errors: print('ERROR',e)
    return 1 if errors else 0

if __name__=='__main__': raise SystemExit(main())
