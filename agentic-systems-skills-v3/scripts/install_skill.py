#!/usr/bin/env python3
from __future__ import annotations
import argparse, os, re, shutil, tempfile
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]
NAME_RE=re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")

def find_skill(name:str)->Path|None:
    if not NAME_RE.fullmatch(name) or len(name)>64:
        return None
    hits=[p.parent for p in (ROOT/'skills').glob('*/*/SKILL.md') if p.parent.name==name]
    return hits[0] if len(hits)==1 else None

def safe_remove(path:Path)->None:
    if path.is_symlink() or path.is_file():
        path.unlink()
    elif path.is_dir():
        shutil.rmtree(path)

def install(name:str,target_raw:str,force:bool=False,dry_run:bool=False)->Path:
    if not NAME_RE.fullmatch(name) or len(name)>64:
        raise ValueError('invalid skill name; use lowercase letters, digits, and single hyphens only')
    src=find_skill(name)
    if src is None: raise FileNotFoundError(f'skill not found or ambiguous: {name}')
    target=Path(target_raw).expanduser()
    if dry_run:
        target_resolved=target.resolve(strict=False)
        return target_resolved/name
    target.mkdir(parents=True,exist_ok=True)
    target_resolved=target.resolve(strict=True)
    if not target_resolved.is_dir(): raise ValueError('target is not a directory')
    dst=target_resolved/name
    if dst.parent != target_resolved: raise ValueError('destination escaped target')
    if dst.exists() or dst.is_symlink():
        if not force: raise FileExistsError(f'destination exists: {dst} (use --force to replace)')
        safe_remove(dst)
    tmp=Path(tempfile.mkdtemp(prefix=f'.{name}.tmp-',dir=target_resolved))
    staged=tmp/name
    try:
        shutil.copytree(src,staged,symlinks=False)
        os.replace(staged,dst)
    finally:
        if tmp.exists(): shutil.rmtree(tmp,ignore_errors=True)
    return dst

def main()->int:
    p=argparse.ArgumentParser(description='Safely install one skill into a target skills directory.')
    p.add_argument('name')
    p.add_argument('--target',required=True)
    p.add_argument('--force',action='store_true')
    p.add_argument('--dry-run',action='store_true')
    a=p.parse_args()
    try: dst=install(a.name,a.target,a.force,a.dry_run)
    except (ValueError,FileNotFoundError,FileExistsError) as exc:
        p.error(str(exc))
    print(dst)
    return 0

if __name__=='__main__': raise SystemExit(main())
