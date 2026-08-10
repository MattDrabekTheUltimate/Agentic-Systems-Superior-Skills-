#!/usr/bin/env python3
from __future__ import annotations

import re
from pathlib import Path
from urllib.parse import urlparse
import yaml

ROOT = Path(__file__).resolve().parents[1]
SKILLS = ROOT / "skills"
NAME_RE = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
SEMVER_RE = re.compile(r"^\d+\.\d+\.\d+(?:[-+][0-9A-Za-z.-]+)?$")
ABS_PATH_RE = re.compile(r"(?<![\w])(?:/[A-Za-z0-9_.-]+){2,}|[A-Za-z]:\\")
MD_LINK_RE = re.compile(r"\]\(([^)]+)\)")
INLINE_PATH_RE = re.compile(r"`((?:references|scripts|assets)/[^`\s]+)`")
ALLOWED_FIELDS = {"name", "description", "license", "compatibility", "metadata", "allowed-tools"}
REQUIRED_HEADINGS = ("## Routing boundary", "## Output contract", "## Failure modes", "## Verification")


def parse_frontmatter(text: str) -> tuple[dict, str]:
    if not text.startswith("---\n"):
        raise ValueError("missing YAML frontmatter")
    end = text.find("\n---\n", 4)
    if end < 0:
        raise ValueError("unterminated YAML frontmatter")
    data = yaml.safe_load(text[4:end])
    if not isinstance(data, dict):
        raise ValueError("frontmatter is not a mapping")
    return data, text[end + 5 :]


def is_within(path: Path, root: Path) -> bool:
    try:
        path.relative_to(root)
        return True
    except ValueError:
        return False


def referenced_paths(body: str) -> set[str]:
    refs: set[str] = set()
    for raw in MD_LINK_RE.findall(body):
        raw = raw.strip().split("#", 1)[0]
        if not raw:
            continue
        parsed = urlparse(raw)
        if parsed.scheme or raw.startswith("#"):
            continue
        refs.add(raw)
    refs.update(INLINE_PATH_RE.findall(body))
    return refs


def validate_skill(f: Path) -> tuple[list[str], list[str]]:
    rel = f.relative_to(ROOT)
    errors: list[str] = []
    warnings: list[str] = []
    txt = f.read_text(encoding="utf-8")
    try:
        data, body = parse_frontmatter(txt)
    except Exception as exc:
        return [f"{rel}: {exc}"], []

    unknown = set(data) - ALLOWED_FIELDS
    if unknown:
        errors.append(f"{rel}: unsupported frontmatter fields: {sorted(unknown)}")

    name = data.get("name")
    desc = data.get("description")
    if name != f.parent.name:
        errors.append(f"{rel}: name {name!r} != folder {f.parent.name!r}")
    if not isinstance(name, str) or not NAME_RE.fullmatch(name) or len(name) > 64:
        errors.append(f"{rel}: invalid name {name!r}")
    if not isinstance(desc, str) or not desc.strip():
        errors.append(f"{rel}: missing description")
    elif len(desc) > 1024:
        errors.append(f"{rel}: description exceeds 1024 chars")
    else:
        if "Use " not in desc and "Use for" not in desc and "Use when" not in desc:
            errors.append(f"{rel}: description must state when to use the skill")
        if "Not for" not in desc:
            errors.append(f"{rel}: description must include a routing differentiator ('Not for ...')")

    compat = data.get("compatibility")
    if compat is not None and (not isinstance(compat, str) or not 1 <= len(compat) <= 500):
        errors.append(f"{rel}: invalid compatibility")

    metadata = data.get("metadata")
    if not isinstance(metadata, dict):
        errors.append(f"{rel}: metadata must be a mapping")
    else:
        for k, v in metadata.items():
            if not isinstance(k, str) or not isinstance(v, str):
                errors.append(f"{rel}: metadata must contain string keys and string values")
                break
        category = f.parents[1].name
        if metadata.get("category") != category:
            errors.append(f"{rel}: metadata.category must equal folder category {category!r}")
        version = metadata.get("version", "")
        if not SEMVER_RE.fullmatch(version):
            errors.append(f"{rel}: metadata.version is not semantic versioning: {version!r}")
        if metadata.get("maturity") not in {"experimental", "beta", "stable"}:
            errors.append(f"{rel}: metadata.maturity must be experimental|beta|stable")

    if len(txt.splitlines()) > 500:
        errors.append(f"{rel}: SKILL.md exceeds the 500-line progressive-disclosure ceiling")
    if not body.strip():
        errors.append(f"{rel}: empty skill body")
    for heading in REQUIRED_HEADINGS:
        if heading not in body:
            errors.append(f"{rel}: missing {heading}")
    if ABS_PATH_RE.search(body):
        warnings.append(f"{rel}: possible absolute path in body")

    skill_root = f.parent.resolve()
    for p in f.parent.rglob("*"):
        if p.is_symlink():
            errors.append(f"{rel}: symlink inside skill is not allowed: {p.relative_to(f.parent)}")

    for raw in sorted(referenced_paths(body)):
        if raw.startswith(("/", "~")) or re.match(r"^[A-Za-z]:[\\/]", raw):
            errors.append(f"{rel}: absolute reference is not portable: {raw}")
            continue
        target = (f.parent / raw).resolve()
        if not is_within(target, skill_root):
            errors.append(f"{rel}: reference escapes skill directory: {raw}")
            continue
        parts = Path(raw).parts
        if parts and parts[0] in {"references", "scripts", "assets"} and len(parts) > 2:
            errors.append(f"{rel}: keep SKILL.md resource references one level deep: {raw}")
        if not target.exists():
            errors.append(f"{rel}: referenced resource does not exist: {raw}")

    return errors, warnings


def main() -> int:
    errors: list[str] = []
    warnings: list[str] = []
    files = sorted(SKILLS.glob("*/*/SKILL.md"))
    if not files:
        errors.append("no skills discovered")
    names: set[str] = set()
    for f in files:
        if f.parent.name in names:
            errors.append(f"duplicate skill name: {f.parent.name}")
        names.add(f.parent.name)
        e, w = validate_skill(f)
        errors.extend(e)
        warnings.extend(w)
    print(f"Skills: {len(files)} | Errors: {len(errors)} | Warnings: {len(warnings)}")
    for item in warnings:
        print("WARN ", item)
    for item in errors:
        print("ERROR", item)
    return 1 if errors else 0


if __name__ == "__main__":
    raise SystemExit(main())
