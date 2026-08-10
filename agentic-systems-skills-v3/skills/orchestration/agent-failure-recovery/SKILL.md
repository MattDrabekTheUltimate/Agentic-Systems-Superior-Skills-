---
name: agent-failure-recovery
description: 'Recovers an agent workflow after execution fails, stalls, loops, or produces an invalid intermediate state. Use after a concrete failure has occurred. Not for initial workflow design, routine retries, or long-running pause/resume semantics.'
license: MIT
compatibility: 'Agent Skills compatible clients; framework-neutral unless a reference says otherwise.'
metadata:
  author: MattDrabekTheUltimate
  version: "0.3.0"
  category: orchestration
  maturity: stable
---

# Agent Failure Recovery

## Objective
Restore a valid path forward without repeating the same failure, widening blast radius, or corrupting state.

## Routing boundary
This is **reactive recovery after failure**. Initial topology belongs to `agent-workflow-router`; planned durability belongs to `durable-run-contract`.

## Workflow
1. Stop mutation after two materially similar failures or immediately after a potentially corrupting failure.
2. Preserve the smallest reproducible evidence: inputs, tool/error output, versions, state IDs, and the last known-good artifact.
3. Classify the failure: model reasoning, tool/schema, authentication/permission, dependency, transient infrastructure, bad data, concurrency/state, policy/approval, or unknown.
4. Decide whether retry is safe. Never retry a non-idempotent side effect unless its committed state is known.
5. Change one failure-causing dimension at a time; avoid “retry with everything different.”
6. Retry once at reduced scope when safe.
7. If still blocked, choose rollback, alternate path, reduced objective, or human escalation.
8. Record the fix and the invariant that would detect recurrence.

## Output contract
Return `failure_class`, `evidence`, `state_safety`, `retry_safe`, `changed_dimension`, `recovery_action`, `rollback`, and `verification`.

## Failure modes
- blind retry loops;
- replaying a state-changing call that already succeeded;
- deleting evidence before diagnosis;
- treating a permission denial as a transient error;
- escalating without a reproducible blocker.

## Verification
Recovery is complete only when the original failure condition is re-tested, post-state is verified, and a repeated execution cannot duplicate an external side effect.
