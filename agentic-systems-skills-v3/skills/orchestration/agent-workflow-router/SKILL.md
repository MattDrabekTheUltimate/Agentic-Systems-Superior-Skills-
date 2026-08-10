---
name: agent-workflow-router
description: 'Chooses task topology and ownership across agents, skills, and tools. Use when deciding whether work should stay single-agent, delegate to a specialist, or parallelize. Not for choosing among model/cost tiers after topology is fixed; use cost-latency-quality-router.'
license: MIT
compatibility: 'Agent Skills compatible clients; framework-neutral unless a reference says otherwise.'
metadata:
  author: MattDrabekTheUltimate
  version: "0.3.0"
  category: orchestration
  maturity: stable
---

# Agent Workflow Router

## Objective
Use the smallest execution graph that preserves correctness, accountability, and useful parallelism.

## Routing boundary
This skill decides **who owns each work unit and how units depend on one another**. It does not optimize model tier, token budget, or retrieval strategy after that topology is known.

## Workflow
1. State the user-visible success condition and irreversible constraints.
2. Decompose only where a work unit has an independent capability, evidence source, tool boundary, or verification method.
3. Prefer one agent when the same context and tools can complete the task reliably.
4. Delegate when a specialist has a materially different capability or should be isolated from the primary worker's assumptions.
5. Parallelize only independent work units with no shared mutable state or hidden ordering requirement.
6. Make dependencies explicit. Never parallelize producer/consumer steps merely to save time.
7. Assign exactly one owner for each mutable artifact and one final integrator for the result.
8. Attach a checkpoint or verifier only where error cost warrants it.
9. If the workflow may pause or survive process restarts, define durability with `durable-run-contract` if available.

## Output contract
Return a compact graph containing: `work_unit`, `owner`, `inputs`, `dependencies`, `parallel_group`, `tools_or_skills`, `checkpoint`, `verifier`, and `deliverable`.

## Failure modes
- orchestration theater: extra agents without independent value;
- parallel writes to the same mutable artifact;
- cyclic handoffs or no final owner;
- reviewer and worker relying on the same unsupported assumption;
- delegation overhead greater than the work delegated.

## Verification
Run a deletion test. Remove each proposed agent, tool, or skill in turn. If the result remains equally verifiable and within constraints, remove that component from the graph.
