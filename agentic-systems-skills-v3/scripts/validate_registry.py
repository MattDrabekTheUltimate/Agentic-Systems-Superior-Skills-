#!/usr/bin/env python3
from __future__ import annotations
from pathlib import Path
import re
import yaml
from validate_skills import parse_frontmatter

ROOT=Path(__file__).resolve().parents[1]
SEMVER=re.compile(r"^\d+\.\d+\.\d+(?:[-+][0-9A-Za-z.-]+)?$")

def main():
    errors=[]
    data=yaml.safe_load((ROOT/'registry.yaml').read_text(encoding='utf-8'))
    if not isinstance(data,dict): errors.append('registry must be a mapping'); data={}
    if data.get('schema_version') != 3: errors.append('schema_version must be 3')
    if not SEMVER.fullmatch(str(data.get('release',''))): errors.append('release must be semver')
    rows=data.get('skills')
    if not isinstance(rows,list): errors.append('skills must be a list'); rows=[]
    registry={}
    for i,row in enumerate(rows,1):
        if not isinstance(row,dict): errors.append(f'row {i}: not a mapping'); continue
        name=row.get('name'); path=row.get('path'); cat=row.get('category')
        if name in registry: errors.append(f'duplicate registry skill {name}')
        registry[name]=row
        expected=f'skills/{cat}/{name}'
        if path != expected: errors.append(f'{name}: path {path!r} != {expected!r}')
        skillmd=ROOT/expected/'SKILL.md'
        if not skillmd.is_file(): errors.append(f'{name}: missing {expected}/SKILL.md'); continue
        if not SEMVER.fullmatch(str(row.get('version',''))): errors.append(f'{name}: invalid version')
        try: fm,_=parse_frontmatter(skillmd.read_text(encoding='utf-8'))
        except Exception as exc: errors.append(f'{name}: cannot parse SKILL.md: {exc}'); continue
        meta=fm.get('metadata') or {}
        checks={
            'name':fm.get('name'),
            'category':meta.get('category'),
            'version':meta.get('version'),
            'maturity':meta.get('maturity'),
        }
        for key,actual in checks.items():
            if row.get(key)!=actual: errors.append(f'{name}: registry {key}={row.get(key)!r} != SKILL.md {actual!r}')
    actual={p.parent.name for p in (ROOT/'skills').glob('*/*/SKILL.md')}
    if set(registry)!=actual:
        errors.append(f'registry mismatch: missing={sorted(actual-set(registry))} extra={sorted(set(registry)-actual)}')
    print(f"Registry skills: {len(rows)} | Errors: {len(errors)}")
    for e in errors: print('ERROR',e)
    return 1 if errors else 0

if __name__=='__main__': raise SystemExit(main())
