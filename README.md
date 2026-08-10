[README.md](https://github.com/user-attachments/files/30902240/README.md)

# Agentic Systems Skills

[![Validate Skills](https://github.com/MattDrabekTheUltimate/agentic-systems-skills/actions/workflows/validate-skills.yml/badge.svg)](https://github.com/MattDrabekTheUltimate/agentic-systems-skills/actions/workflows/validate-skills.yml)
![Agent Skills](https://img.shields.io/badge/Agent%20Skills-open%20format-111111)
![Release](https://img.shields.io/badge/release-v0.3.0-111111)
![Skills](https://img.shields.io/badge/skills-21-111111)
![License](https://img.shields.io/badge/license-MIT-111111)

**A production-oriented library of reusable control primitives for building measurable, resilient, and governable AI agents.**

Agentic systems rarely fail because a language model cannot produce another plausible answer. They fail at the boundaries around the model: the wrong task is delegated, too many tools are exposed, evidence is trusted without verification, state is lost between runs, side effects are replayed, approvals are ambiguous, or a workflow is declared successful without proving an outcome.

This repository encodes those boundaries as small, composable **Agent Skills**. Each skill owns one operational concern and defines when it should activate, what it must produce, what it must not own, how it can fail, and how its result should be verified.

> **21 skills · 17 stable · 4 beta · 98 routing/composition evals · 9/9 repository quality gates passing in v0.3.0**

---

## What this repository provides

This is not a prompt collection, monolithic agent framework, or vendor-specific orchestration layer. It is a set of portable operating procedures designed to sit above models and tools while leaving hard security and authorization enforcement in deterministic infrastructure.

The library covers six control planes:

| Control plane | Purpose | Skills |
|---|---|---|
| **Orchestration** | Decide ownership, topology, execution strategy, handoffs, recovery, durable state, and tool exposure. | `agent-workflow-router`, `agent-handoff-contract`, `agent-failure-recovery`, `cost-latency-quality-router`, `durable-run-contract`, `tool-surface-design` |
| **Governance** | Define approval, trust, and execution-isolation boundaries. | `human-checkpoint-policy`, `tool-trust-boundary`, `sandbox-execution-boundary` |
| **Quality** | Bind claims to evidence, manage uncertainty, falsify outputs, and design reusable evals. | `evidence-gated-answering`, `uncertainty-budget`, `adversarial-verifier`, `agent-evaluation-design` |
| **Memory** | Separate active context from durable decision history. | `context-budget-manager`, `decision-ledger` |
| **Enterprise** | Measure production behavior, adoption, sales intelligence, and shadow-AI risk. | `agentic-observability`, `ai-adoption-measurement`, `sales-account-intelligence`, `shadow-ai-triage` |
| **Product** | Discover viable agentic workflows and evaluate business value. | `agentic-workflow-discovery`, `agent-roi-case` |

The generated [`CATALOG.md`](CATALOG.md) contains the complete routing inventory.

---

## Architecture

The skills are designed to compose as a control stack rather than compete for ownership of the same decision.

```mermaid
flowchart LR
    A[Goal] --> B[Workflow topology]
    B --> C[Cost / latency / quality plan]
    C --> D[Tool surface]
    D --> E[Trust boundary]
    E --> F[Durable state / sandbox]
    F --> G{Human approval required?}
    G --> H[Execute]
    H --> I[Evidence + uncertainty + adversarial verification]
    I --> J[Evaluation]
    J --> K[Observability]
    K --> L[Context + decision memory]
```

A typical production path may therefore use several skills in sequence without merging their responsibilities. For example:

```text
agent-workflow-router
    -> cost-latency-quality-router
    -> tool-surface-design
    -> tool-trust-boundary
    -> human-checkpoint-policy
    -> evidence-gated-answering
    -> agent-evaluation-design
    -> agentic-observability
```

The repository makes those relationships explicit in [`composition.yaml`](composition.yaml).

---

## Collision-resistant skill design

Agent skills become difficult to operate at scale when neighboring skills have similar descriptions or undefined precedence. v0.3.0 treats routing and composition as testable interfaces.

The repository currently enforces:

- **20 explicit boundaries** between confusable skill pairs;
- **40 bidirectional conflict evals**, so both sides of each boundary are tested;
- **7 hard precedence relationships**, validated for cycles;
- **10 multi-skill composition evals**;
- lexical overlap checks that fail when two descriptions become too similar without a declared boundary;
- positive routing triggers and explicit negative differentiators for every skill;
- registry-to-`SKILL.md` consistency checks;
- generated catalog drift detection in CI.

This matters because routing correctness and execution correctness are different problems. A perfectly written skill is still useless if the wrong skill activates.

---

## Design principles

The library is built around a small set of system-level rules:

1. **One skill owns one concern.** Composition is preferred over mega-skills.
2. **The description routes; the body executes.** Discovery metadata and operational instructions are validated separately.
3. **Use the simplest topology that works.** Multi-agent execution is justified only when decomposition creates independent value.
4. **Deterministic work belongs in deterministic code.** A model should not repeatedly decide steps that can be safely expressed as program logic.
5. **Expose the smallest useful tool surface.** Tool availability is itself an architectural control.
6. **Tool output is evidence, not authority.** Metadata, annotations, and returned text are evaluated for provenance, integrity, freshness, and chain risk.
7. **Approval is not authorization.** Human consent is bound to a concrete action and scope; runtime permissions must still be revalidated deterministically.
8. **Long-running agents need explicit durable state.** Resume, replay, version, idempotency, and permission checks are first-class concerns.
9. **Isolation is separate from policy.** Sandboxing, filesystem boundaries, network controls, and credential restrictions must be enforced outside the model.
10. **Verification must target failure, not appearance.** Claims, assumptions, side effects, and trajectories are checked independently where warranted.
11. **Evals and observability are separate loops.** Evals measure expected behavior; observability explains production behavior.
12. **Measure outcomes, not activity.** Adoption, ROI, and operational success are tied to verified business effects rather than prompt counts or tool-call volume.

---

## Skill maturity

### Stable — 17 skills

The following skills have completed the v0.3.0 structural, routing, collision, and failure-mode hardening pass:

`agent-workflow-router` · `agent-handoff-contract` · `agent-failure-recovery` · `cost-latency-quality-router` · `human-checkpoint-policy` · `tool-trust-boundary` · `evidence-gated-answering` · `uncertainty-budget` · `adversarial-verifier` · `decision-ledger` · `context-budget-manager` · `agentic-observability` · `ai-adoption-measurement` · `sales-account-intelligence` · `shadow-ai-triage` · `agentic-workflow-discovery` · `agent-roi-case`

### Beta — 4 skills

These skills pass repository-level validation but remain intentionally marked beta until they have broader cross-runtime routing and execution data:

- `durable-run-contract`
- `tool-surface-design`
- `sandbox-execution-boundary`
- `agent-evaluation-design`

The maturity labels distinguish **repository correctness** from **runtime evidence**. A static audit cannot prove identical routing behavior across every model, client, connector, or enterprise policy.

---

## Installation

Install a single skill into an Agent Skills-compatible target directory:

```bash
python scripts/install_skill.py agent-workflow-router --target ~/.agents/skills
```

Preview the operation without writing files:

```bash
python scripts/install_skill.py agent-workflow-router --target ~/.agents/skills --dry-run
```

Replace an existing installation explicitly:

```bash
python scripts/install_skill.py agent-workflow-router --target ~/.agents/skills --force
```

The installer validates skill names, rejects path traversal, stages copies before replacement, refuses silent overwrite, and does not follow a destination symlink during forced replacement.

---

## Repository validation

Run the complete release gate:

```bash
python scripts/audit_repo.py
```

Or execute the checks independently:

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

### v0.3.0 validation snapshot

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

The validation suite checks metadata constraints, folder/name/category/version consistency, progressive-disclosure limits, required contracts, resource references, path escape, symlinks, registry drift, composition cycles, routing overlap, eval integrity, and risky executable patterns.

---

## Evaluation model

The repository separates four failure classes because they require different tests:

| Failure class | Question |
|---|---|
| **Routing** | Did the correct skill activate for the request? |
| **Collision** | Did a neighboring skill activate instead? |
| **Composition** | Were the correct skills used in a safe and meaningful order? |
| **Execution** | Did the selected procedure actually produce the correct result? |

The included datasets cover routing, collision, and representative composition behavior. Production deployments should add execution evals using their own models, tools, policies, data, and failure thresholds.

```text
evals/
├── routing.jsonl
├── routing_conflicts.jsonl
└── composition.jsonl
```

---

## Security model

Agent instructions are not a security boundary. Any skill that can influence tools or execute code must be treated as part of the application supply chain.

This repository therefore applies several repository-level controls:

- skill directories may not contain symlinks;
- referenced resources must exist and remain inside the skill root;
- resource disclosure depth is validated;
- likely secrets and risky executable patterns are statically scanned;
- shell/process, environment, network, and sensitive filesystem access are surfaced for review;
- installer paths are validated before mutation;
- approval logic explicitly requires runtime authorization rechecks for consequential actions.

For production use, enforce identity, permissions, network access, filesystem isolation, secret handling, and policy in deterministic infrastructure. Model instructions and tool annotations should be treated as defense-in-depth, not as substitutes for enforcement.

See [`SECURITY.md`](SECURITY.md).

---

## Current technical direction

v0.3.0 was audited against current agent-system architecture patterns including:

- progressive disclosure and portable Agent Skills metadata;
- smaller, selectively composed agent topologies;
- deterministic/programmatic execution for bounded tool-heavy stages;
- deferred tool discovery and namespaced capability surfaces;
- explicit human-in-the-loop action binding;
- durable pause/resume and replay-safe state;
- isolated execution environments;
- trajectory-aware evaluation;
- standardized observability and trace correlation;
- stateless protocol layers with explicit durable task handles;
- explicit separation of metadata, trust, approval, authorization, and runtime enforcement.

Time-sensitive protocol and vendor details are intentionally kept outside the skills themselves. See [`docs/research-basis-2026.md`](docs/research-basis-2026.md) for the primary-source research used in the v0.3.0 design review.

For the individual skill audit and corrections, see [`docs/skill-audit-2026.md`](docs/skill-audit-2026.md). The exact release quality-gate snapshot is recorded in [`docs/release-audit-v0.3.0.md`](docs/release-audit-v0.3.0.md).

---

## Repository structure

```text
.
├── skills/
│   ├── orchestration/
│   ├── governance/
│   ├── quality/
│   ├── memory/
│   ├── enterprise/
│   └── product/
├── evals/
│   ├── routing.jsonl
│   ├── routing_conflicts.jsonl
│   └── composition.jsonl
├── scripts/
├── tests/
├── docs/
├── composition.yaml
├── registry.yaml
├── CATALOG.md
├── AGENTS.md
├── CONTRIBUTING.md
└── SECURITY.md
```

Each skill follows the Agent Skills folder model:

```text
skill-name/
├── SKILL.md
├── references/     # optional, loaded only when needed
└── scripts/        # optional deterministic helpers
```

---

## Contributing

Contributions should preserve the repository's core constraint: **a new skill must represent a distinct operational concern, not a stylistic variant of an existing skill.**

Before opening a pull request:

1. define the routing boundary and explicit non-goals;
2. check existing skills for ownership overlap;
3. add or update routing/conflict/composition evals;
4. document precedence where ordering matters;
5. run `python scripts/audit_repo.py`;
6. include security review for any executable helper or new external capability.

See [`CONTRIBUTING.md`](CONTRIBUTING.md) for the full contribution contract.

---

## Roadmap

The next quality step is **runtime evidence, not skill-count growth**. Priority work includes:

- cross-model and cross-client routing benchmarks;
- executable reference implementations for selected skills;
- trajectory scoring against real agent traces;
- runtime-specific compatibility fixtures;
- reproducible latency/cost/quality benchmarks;
- promotion criteria for the four beta skills.

---

## License

Released under the [MIT License](LICENSE).
