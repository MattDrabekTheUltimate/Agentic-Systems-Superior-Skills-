#!/usr/bin/env python3
from __future__ import annotations
from pathlib import Path
import re

ROOT=Path(__file__).resolve().parents[1]
SKIP_SUFFIX={'.png','.jpg','.jpeg','.gif','.zip','.pdf','.pptx','.docx'}
SECRET_PATTERNS={
    'private-key': re.compile(r'-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----'),
    'aws-access-key': re.compile(r'AKIA[0-9A-Z]{16}'),
    'github-token': re.compile(r'gh[pousr]_[A-Za-z0-9]{30,}'),
    'openai-key': re.compile(r'sk-[A-Za-z0-9_-]{32,}'),
    'generic-secret': re.compile(r'(?i)(api[_-]?key|secret|access[_-]?token)\s*[:=]\s*[\'\"][A-Za-z0-9_./+\-=]{16,}[\'\"]'),
}
DANGEROUS={
    'root-delete': re.compile(r'\brm\s+-rf\s+/(?:\s|$)'),
    'disk-write': re.compile(r'\bdd\s+if=.*\s+of=/dev/'),
}
SCRIPT_WARNINGS={
    'network-access': re.compile(r'\b(requests|httpx|urllib|socket)\b|\bcurl\b|\bwget\b'),
    'subprocess-or-shell': re.compile(r'\bsubprocess\b|\bos\.system\b|shell\s*=\s*True'),
    'environment-access': re.compile(r'\bos\.environ\b|\bos\.getenv\b|\bgetenv\('),
    'home-or-system-path': re.compile(r'Path\.home\(|~/.ssh|/etc/|/var/run/'),
}

def iter_text_files():
    for p in ROOT.rglob('*'):
        if not p.is_file() or p.is_symlink() or '.git' in p.parts or p.suffix.lower() in SKIP_SUFFIX: continue
        try: yield p,p.read_text(encoding='utf-8')
        except UnicodeDecodeError: continue

def main():
    errors=[]; warnings=[]
    for p,txt in iter_text_files():
        rel=p.relative_to(ROOT)
        for name,rx in SECRET_PATTERNS.items():
            if rx.search(txt): errors.append((name,rel))
        for name,rx in DANGEROUS.items():
            if rx.search(txt) and rel != Path('scripts/security_scan.py'): errors.append((name,rel))
        parts=rel.parts
        is_skill_script=len(parts)>=5 and parts[0]=='skills' and 'scripts' in parts[3:-1]
        if is_skill_script:
            for name,rx in SCRIPT_WARNINGS.items():
                if rx.search(txt): warnings.append((name,rel))
    for kind,p in warnings: print(f'WARN {kind}: {p}')
    for kind,p in errors: print(f'ERROR {kind}: {p}')
    print(f'Security scan: Errors: {len(errors)} | Warnings: {len(warnings)}')
    return 1 if errors else 0

if __name__=='__main__': raise SystemExit(main())
