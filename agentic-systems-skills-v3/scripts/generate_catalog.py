#!/usr/bin/env python3
from __future__ import annotations
from pathlib import Path
import argparse
from validate_skills import parse_frontmatter

ROOT=Path(__file__).resolve().parents[1]

def render():
    rows=[]
    for f in sorted((ROOT/'skills').glob('*/*/SKILL.md')):
        data,_=parse_frontmatter(f.read_text(encoding='utf-8'))
        rows.append((f.parents[1].name,data['name'],data['description'],data['metadata']['version'],data['metadata']['maturity']))
    out=['# Skill Catalog','', 'Generated from `SKILL.md` frontmatter. Do not edit manually.','', '| Category | Skill | Version | Maturity | Routing contract |','|---|---|---:|---|---|']
    for cat,name,desc,ver,maturity in rows:
        out.append(f'| {cat} | `{name}` | {ver} | {maturity} | {desc.replace("|","\\|")} |')
    out += ['', '## Composition', '', 'See [`composition.yaml`](composition.yaml) for routing boundaries, hard precedence rules, and tested composition patterns.', '']
    return '\n'.join(out)

def main():
    p=argparse.ArgumentParser(); p.add_argument('--check',action='store_true'); a=p.parse_args()
    path=ROOT/'CATALOG.md'; text=render()
    if a.check:
        if not path.exists() or path.read_text(encoding='utf-8')!=text:
            print('ERROR CATALOG.md is out of date; run python scripts/generate_catalog.py')
            return 1
        print('CATALOG.md is up to date'); return 0
    path.write_text(text,encoding='utf-8'); print(path); return 0
if __name__=='__main__': raise SystemExit(main())
