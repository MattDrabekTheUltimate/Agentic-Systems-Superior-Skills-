# Skill audit — v0.3.0

**Audit date:** 2026-08-10

The v0.2.0 repository already passed its basic schema/security/eval validators, but the audit found three classes of weakness: routing overlap was not machine-checked, composition order was implicit, and repository tooling did not fully defend the installer/resource boundary. v0.3.0 addresses all three.

## Existing skill audit

| Skill | Risk found | v0.3.0 correction | Status |
|---|---|---|---|
| `agent-workflow-router` | overlapped with cost/latency routing; parallelism rules could be tighter | ownership/topology boundary, shared-mutable-state rule, final integrator, deletion test | hardened |
| `agent-handoff-contract` | could collide with context compaction/durable state | explicit ownership-transfer boundary, artifact/version/correlation fields, acknowledgement semantics | hardened |
| `agent-failure-recovery` | retry semantics under partial side effects insufficiently explicit | idempotency/read-after-write requirement, failure taxonomy, stop-mutation rule | hardened |
| `cost-latency-quality-router` | mixed plan selection with topology | now explicitly downstream of topology and recognizes deterministic/programmatic bounded stages | hardened |
| `human-checkpoint-policy` | approval could be interpreted too broadly | authority dimension, call/action binding, deterministic auth recheck, no silence-as-consent, post-action match check | hardened |
| `tool-trust-boundary` | evaluated tools too independently | trusted-vs-self-declared metadata, integrity, open-world + chain-risk fields, mutable-state verification; metadata is never enforcement | hardened |
| `evidence-gated-answering` | potentially confused with uncertainty/adversarial review | exact claim-support boundary and freshness discipline | hardened |
| `uncertainty-budget` | correlated uncertainty needed stronger handling | correlation groups, sensitivity/verification-cost prioritization, conditional decisions | hardened |
| `adversarial-verifier` | could be mistaken for reusable eval design | explicitly single-result pre-ship falsification with independent failure model | hardened |
| `decision-ledger` | overlap with working memory | durable rationale/lineage only; explicit status/supersession/review trigger | hardened |
| `context-budget-manager` | did not distinguish runtime checkpoint state | active working-set-only boundary; compaction loss test | hardened |
| `agentic-observability` | telemetry lacked standardized logical fields and clearer eval/adoption boundary | correlation/version/tool/handoff/approval/outcome schema, privacy/retention, verified outcome metrics | hardened |
| `ai-adoption-measurement` | four-layer funnel under-modeled quality and sustainability | six-layer stack incl. quality/risk and sustainability; stronger attribution/displacement checks | hardened |
| `sales-account-intelligence` | entity resolution and communication constraints under-specified | account resolution, CRM constraints, signal classes, source trace, write-back controls | hardened |
| `shadow-ai-triage` | strong concept but needed continuity/ownership gates | business-dependency continuity, credential ownership, maintainability, explicit legal separation | hardened |
| `agentic-workflow-discovery` | integration/authority dimensions under-specified | systems/data/authority added; smallest end-to-end learning slice emphasized | hardened |
| `agent-roi-case` | risk of treating time saved as cash saved | capacity vs cash separation, adoption/utilization, full operating cost stack, break-even sensitivity | hardened |

## New skills justified by current architecture gaps

| Skill | Why it is distinct |
|---|---|
| `durable-run-contract` | planned pause/resume/replay safety plus permission revalidation is neither a handoff nor reactive failure recovery |
| `tool-surface-design` | deciding what capabilities the model sees is different from trusting a tool result or routing ownership |
| `sandbox-execution-boundary` | technical isolation is different from human authorization and data provenance |
| `agent-evaluation-design` | reusable regression/trajectory eval design is different from production tracing and one-off adversarial review |

## Cross-skill compromise controls

1. Every skill description includes a positive trigger and explicit “Not for …” differentiator.
2. Twenty confusable pairs are declared in `composition.yaml`.
3. Every declared pair has a routing test for **both** directions.
4. Hard precedence is cycle-checked.
5. Multi-skill evals assert ordering for representative compositions.
6. Lexical description overlap is scanned; high overlap without a declared boundary fails validation.
7. Registry and generated catalog drift are checked in CI.
8. Skill references are validated for existence, depth, path escape, and symlinks.

## Repository tooling defect fixed

The v0.2.0 installer accepted the requested skill name directly in destination-path construction. Although normal use passed a skill that existed in the repository, the input contract was unnecessarily permissive. v0.3.0 validates names against the Agent Skills naming grammar, resolves the destination under the chosen target, stages copies before rename, and handles forced replacement without following a destination symlink.
