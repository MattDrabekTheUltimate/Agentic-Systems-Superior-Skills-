# Agentic Systems Skills

[![Validate Skills](https://github.com/MattDrabekTheUltimate/agentic-systems-skills/actions/workflows/validate-skills.yml/badge.svg)](https://github.com/MattDrabekTheUltimate/agentic-systems-skills/actions/workflows/validate-skills.yml)
![Agent Skills](https://img.shields.io/badge/Agent%20Skills-open%20format-111111)
![Release](https://img.shields.io/badge/release-0.3.0-111111)
![License](https://img.shields.io/badge/license-MIT-111111)

**Operational primitives for measurable, self-correcting, interoperable AI agents.**

This repository is not a prompt dump and not an agent framework. Each skill is a small, versioned operating procedure with an explicit routing boundary, output contract, failure model, and verification loop. Skills remain useful independently and compose through machine-validated contracts.

## Why this repository exists

Modern agent systems fail less often because a model “cannot think” than because the surrounding system routed badly, exposed the wrong tools, trusted the wrong evidence, replayed a side effect, lost state, over-delegated, skipped an approval, or measured completion instead of correctness.

The library therefore concentrates on those control surfaces:

```mermaid
flowchart LR
    G[Goal] --> R[Route / topology]
    R --> C[Cost-quality plan]
    C --> S[Tool surface]
    S --> T[Trust boundary]
    T --> D[Durable / sandbox boundary]
    D --> H{Human gate?}
    H --> E[Execute]
    E --> V[Evidence / uncertainty / adversarial verify]
    V --> Q[Evals]
    Q --> O[Observe]
    O --> M[Memory / decisions]
```

## Skill catalog

| Layer | Skills |
|---|---|
| Orchestration | `agent-workflow-router`, `agent-handoff-contract`, `agent-failure-recovery`, `cost-latency-quality-router`, `durable-run-contract`, `tool-surface-design` |
| Governance | `human-checkpoint-policy`, `tool-trust-boundary`, `sandbox-execution-boundary` |
| Quality | `evidence-gated-answering`, `uncertainty-budget`, `adversarial-verifier`, `agent-evaluation-design` |
| Memory | `decision-ledger`, `context-budget-manager` |
| Enterprise | `agentic-observability`, `ai-adoption-measurement`, `sales-account-intelligence`, `shadow-ai-triage` |
| Product | `agentic-workflow-discovery`, `agent-roi-case` |

See [`CATALOG.md`](CATALOG.md) for the generated routing contracts.

## v0.3.0: collision-resistant by design

The repository now treats **skill composition as a testable interface**, not an assumption.

- `composition.yaml` declares hard precedence and boundaries between confusable skills.
- `evals/routing_conflicts.jsonl` tests both directions of every declared routing boundary.
- `evals/composition.jsonl` tests expected multi-skill orderings.
- `scripts/check_routing_overlap.py` flags suspiciously similar routing descriptions without an explicit boundary.
- `scripts/validate_composition.py` detects unknown skills, duplicate boundaries, and precedence cycles.
- all 21 descriptions contain a positive trigger and a negative routing differentiator.

## Install one skill

```bash
python scripts/install_skill.py agent-workflow-router --target ~/.agents/skills
```

Preview without writing:

```bash
python scripts/install_skill.py agent-workflow-router --target ~/.agents/skills --dry-run
```

The installer validates skill names, prevents path traversal, does not follow destination symlinks when replacing a skill, stages copies before an atomic rename, and refuses replacement unless `--force` is explicit.

## Validate the repository

Run the complete quality gate:

```bash
python scripts/audit_repo.py
```

Or run checks individually:

```bash
python scripts/validate_skills.py
python scripts/validate_registry.py
python scripts/validate_composition.py
python scripts/check_routing_overlap.py
python scripts/security_scan.py
python scripts/validate_evals.py
python scripts/generate_catalog.py --check
python -m unittest discover -s tests -v
```

`validate_skills.py` checks Agent Skills metadata constraints, folder/name/category/version consistency, progressive-disclosure size, required contracts, resource references, path escape, and symlinks. The static security scan treats bundled skill scripts as higher risk and reports network, shell, environment, and system-path access for review.

For an independent spec check, run the official Agent Skills reference validator when available:

```bash
skills-ref validate path/to/skill
```

## Evaluation model

A skill can fail in four different ways; this repo tests them separately:

1. **routing** — the right skill was not activated;
2. **collision** — a neighboring skill was activated instead;
3. **composition** — correct skills were used in an unsafe or nonsensical order;
4. **execution** — the chosen skill's procedure still produced the wrong result.

The included datasets cover the first three. Production users should add domain-specific execution evals for their own tools, models, and data.

## Design rules

1. One skill = one concern.
2. Description = routing contract; body = execution contract.
3. Prefer a single agent until decomposition has independent value.
4. Deterministic steps belong in deterministic code/tooling.
5. Expose the smallest useful tool surface.
6. Tool metadata and returned text are not trusted merely because a tool emitted them.
7. Persist enough state for replay-safe long-running work; do not persist secrets by accident.
8. Approval is tied to concrete authority/action, not vague blanket consent.
9. Verify consequential outputs with evidence, sensitivity analysis, and an independent failure model where justified.
10. Evals and production observability are separate but connected loops.
11. Measure verified outcomes and business effects, not activity volume.
12. Skills must remain framework-neutral unless compatibility metadata says otherwise.

## Current technical basis

`docs/research-basis-2026.md` records the primary-source review used for this release. Time-sensitive vendor/protocol details live there rather than in core skill instructions so the skills age more gracefully.

`docs/skill-audit-2026.md` records the skill-by-skill collision and defect audit performed for v0.3.0.

## Repository layout

```text
skills/<category>/<skill>/SKILL.md
                         /references/   # optional, loaded on demand
                         /scripts/      # optional deterministic helpers
composition.yaml                       # cross-skill routing/precedence contract
registry.yaml                          # release inventory
evals/routing.jsonl                    # direct activation tests
evals/routing_conflicts.jsonl          # confusable-pair tests
evals/composition.jsonl                # multi-skill order tests
scripts/                               # repo QA + safe installer
tests/                                 # regression tests for repo tooling
docs/                                  # architecture, audit, research basis
```

## Security

Agent Skills can steer tool use and may include executable code. Audit third-party skills before installing them, sandbox unfamiliar executable content, pin versions in sensitive environments, and do not treat remote tool annotations or agent metadata as trusted unless the issuer/integrity is trusted. See [`SECURITY.md`](SECURITY.md).

## License

MIT.
