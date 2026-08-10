#!/usr/bin/env python3
from __future__ import annotations
from pathlib import Path
import argparse,json
ROOT=Path(__file__).resolve().parents[1]

def load_truth():
    truth={}
    for fn in ('routing.jsonl','routing_conflicts.jsonl'):
        for line in (ROOT/'evals'/fn).read_text(encoding='utf-8').splitlines():
            if line.strip():
                r=json.loads(line); truth[r['id']]=r.get('expected')
    return truth

def main():
    p=argparse.ArgumentParser(); p.add_argument('predictions',help='JSONL with id and predicted skill (or null)'); a=p.parse_args()
    truth=load_truth(); preds={}
    for line in Path(a.predictions).read_text(encoding='utf-8').splitlines():
        if line.strip():
            r=json.loads(line); preds[r['id']]=r.get('predicted')
    ids=sorted(set(truth)&set(preds)); missing=sorted(set(truth)-set(preds)); correct=sum(truth[i]==preds[i] for i in ids)
    print(f"scored={len(ids)} total_truth={len(truth)} coverage={(len(ids)/len(truth) if truth else 0):.3f} accuracy={(correct/len(ids) if ids else 0):.3f}")
    for i in ids:
        if truth[i]!=preds[i]: print(f"MISS {i}: expected={truth[i]!r} predicted={preds[i]!r}")
    if missing: print(f"MISSING predictions: {len(missing)}")
    return 0
if __name__=='__main__': raise SystemExit(main())
