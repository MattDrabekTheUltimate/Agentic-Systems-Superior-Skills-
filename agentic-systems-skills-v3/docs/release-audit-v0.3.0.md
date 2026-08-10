# Release audit — v0.3.0

**Audit date:** 2026-08-10  
**Scope:** repository structure, Agent Skills metadata, resource boundaries, cross-skill routing/composition, installer safety, static security heuristics, eval dataset integrity, and repository tooling tests.

## Result

**PASS — 9/9 repository quality gates.**

Exact validation snapshot:

```text
Skills: 21 | Errors: 0 | Warnings: 0
Registry skills: 21 | Errors: 0
Composition edges: 7 | Boundaries: 20 | Errors: 0
Overlap-policy errors: 0
Security scan: Errors: 0 | Warnings: 0
Routing evals: 48 | Conflict evals: 40 | Composition evals: 10 | Errors: 0
Unit tests: 8 passed
Audit runner: PASS (9/9 checks)
```

## Skill maturity

The 17 skills inherited from v0.2.0 are marked `stable` after the v0.3.0 structural, routing, and failure-mode hardening pass.

The four new v0.3.0 skills are deliberately marked `beta`:

- `durable-run-contract`
- `tool-surface-design`
- `sandbox-execution-boundary`
- `agent-evaluation-design`

`beta` is intentional: repository-level contracts and tests pass, but these new skills have not yet been scored across multiple external agent clients/models. Promoting them to `stable` should require representative runtime routing and execution evals.

## Collision controls verified

- 20 confusable skill pairs have explicit routing boundaries.
- Every declared pair is evaluated in both directions (40 conflict cases).
- 7 hard precedence edges are cycle-checked.
- 10 composition cases test expected multi-skill order.
- Lexical routing overlap fails only when it crosses the configured threshold without an explicit boundary; current errors: 0.
- Registry metadata is cross-checked against each `SKILL.md`.
- The generated catalog is checked for drift.

## Safety/tooling controls verified

- Installer rejects invalid/path-traversal skill names.
- Forced replacement of a destination symlink does not follow the link.
- Skill directories may not contain symlinks.
- Referenced resources must exist, remain inside the skill root, and stay within the supported disclosure depth.
- Static scanning checks for likely secrets and risky executable patterns.
- CI runs compilation, skill/registry/composition/eval validation, overlap policy, security scanning, catalog drift checks, and unit tests.

## What this audit does **not** prove

No static repository audit can prove universal "bug-free" behavior or best-in-class routing across every model, agent client, connector, tool implementation, or enterprise policy. Model-side routing and execution are probabilistic and client-specific. The repository therefore distinguishes structural correctness from runtime quality and includes routing/conflict/composition datasets intended to be scored against each target runtime before a production release.

For the current technical research behind the design changes, see `docs/research-basis-2026.md`. For the individual skill review, see `docs/skill-audit-2026.md`.
