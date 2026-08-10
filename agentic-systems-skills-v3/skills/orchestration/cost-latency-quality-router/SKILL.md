---
name: cost-latency-quality-router
description: 'Selects among technically viable execution plans based on required quality, latency, cost, and consequence. Use after task ownership/topology is known to choose model, retrieval, deterministic tooling, or verification depth. Not for deciding which agent owns which work.'
license: MIT
compatibility: 'Agent Skills compatible clients; framework-neutral unless a reference says otherwise.'
metadata:
  author: MattDrabekTheUltimate
  version: "0.3.0"
  category: orchestration
  maturity: stable
---

# Cost-Latency-Quality Router

## Objective
Choose the least expensive and fastest execution plan that still clears hard quality and risk requirements.

## Routing boundary
This skill optimizes **how an already-defined work unit is executed**. It does not decide delegation topology; use `agent-workflow-router` first when ownership is unresolved.

## Workflow
1. Mark hard constraints: correctness threshold, freshness, provenance, latency, privacy, determinism, and spend ceiling.
2. Classify consequence of error as `low`, `medium`, or `high`.
3. Generate only plausible candidates: deterministic code, direct model, retrieval + model, tool-heavy bounded program, specialist, or independent verification.
4. Eliminate candidates that violate a hard constraint before scoring tradeoffs.
5. Prefer deterministic computation for deterministic transformations and validation.
6. Add retrieval only when needed for freshness, private context, or source-grounding.
7. Use larger reasoning budgets or redundant verification only when decision sensitivity justifies them.
8. If a bounded tool sequence requires no fresh judgment between steps, prefer a deterministic/programmatic stage over repeated model turns.
9. Re-evaluate after measured latency/cost/quality data exists; estimates are not permanent policy.

## Output contract
For each viable plan return `quality_floor`, `latency_class`, `cost_class`, `risk`, `primary_failure_mode`, and `decision`. State the selected plan and rejected simpler alternatives.

## Failure modes
- optimizing cost before satisfying safety or correctness;
- expensive multi-agent verification with no independent evidence;
- retrieval by default when the task is self-contained;
- using a model for a deterministic parser/calculation;
- fake numeric estimates without measurements.

## Verification
The chosen plan must beat every simpler candidate on at least one required dimension without losing a hard requirement. Otherwise select the simpler candidate.
