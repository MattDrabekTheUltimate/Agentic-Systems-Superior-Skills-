#!/usr/bin/env python3
from __future__ import annotations
import argparse,json,subprocess,sys
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]
CHECKS=[
 ('compile',[sys.executable,'-m','compileall','-q','scripts','tests']),
 ('skills',[sys.executable,'scripts/validate_skills.py']),
 ('registry',[sys.executable,'scripts/validate_registry.py']),
 ('composition',[sys.executable,'scripts/validate_composition.py']),
 ('routing-overlap',[sys.executable,'scripts/check_routing_overlap.py']),
 ('security',[sys.executable,'scripts/security_scan.py']),
 ('evals',[sys.executable,'scripts/validate_evals.py']),
 ('catalog',[sys.executable,'scripts/generate_catalog.py','--check']),
 ('unit-tests',[sys.executable,'-m','unittest','discover','-s','tests','-v']),
]

def run_all():
    out=[]
    for name,cmd in CHECKS:
        cp=subprocess.run(cmd,cwd=ROOT,text=True,capture_output=True)
        out.append({'name':name,'returncode':cp.returncode,'stdout':cp.stdout.strip(),'stderr':cp.stderr.strip()})
    return out

def main():
    p=argparse.ArgumentParser(description='Run the complete repository quality gate.')
    p.add_argument('--json',action='store_true',help='emit machine-readable results')
    a=p.parse_args(); results=run_all(); ok=all(r['returncode']==0 for r in results)
    if a.json:
        print(json.dumps({'ok':ok,'checks':results},indent=2))
    else:
        for r in results:
            print(f"{'PASS' if r['returncode']==0 else 'FAIL'} {r['name']}")
            if r['returncode']!=0:
                if r['stdout']: print(r['stdout'])
                if r['stderr']: print(r['stderr'],file=sys.stderr)
        print(f"Result: {'PASS' if ok else 'FAIL'} ({sum(r['returncode']==0 for r in results)}/{len(results)} checks)")
    return 0 if ok else 1

if __name__=='__main__': raise SystemExit(main())
