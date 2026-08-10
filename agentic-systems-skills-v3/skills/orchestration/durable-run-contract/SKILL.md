---
name: durable-run-contract
description: 'Designs pause/resume and replay-safe semantics for long-running agent work. Use when a workflow may wait for humans, survive process restarts, poll asynchronous tasks, or resume after hours/days. Not for reactive failure diagnosis or ordinary agent handoffs.'
license: MIT
compatibility: 'Agent Skills compatible clients; framework-neutral unless a reference says otherwise.'
metadata:
  author: MattDrabekTheUltimate
  version: "0.3.0"
  category: orchestration
  maturity: beta
---

# Durable Run Contract

## Objective
Make long-running agent execution resumable without duplicated side effects, lost approvals, or state ambiguity.

## Routing boundary
Use this for **planned durability across time/process boundaries**. Use `agent-failure-recovery` after unexpected failure and `agent-handoff-contract` when ownership changes.

## State model
Persist at each resumable boundary:
- stable `run_id` / `task_id` / `correlation_id`;
- workflow and skill version;
- current state and allowed transitions;
- committed side effects and idempotency keys;
- pending tool call/approval/user input;
- artifact identifiers and versions;
- retry count and retry policy;
- cancellation state;
- expiration/TTL where relevant;
- minimum context required to resume;
- identity/tenant/authorization context references needed for revalidation (never raw long-lived secrets).

Read [replay-safety.md](references/replay-safety.md) before designing a workflow with non-idempotent side effects.

## Workflow
1. Define explicit states rather than inferring progress from prose history.
2. Place checkpoints **before** irreversible side effects when possible.
3. Give every external mutation an idempotency/deduplication strategy or a read-after-write reconciliation step.
4. Persist approval decisions with the exact call/action they authorize; do not generalize a one-call approval silently.
5. On resume, validate workflow version, referenced state, target freshness, identity, and current authorization before executing the next transition. Prior approval does not bypass a permission change that occurred while paused.
6. If code or schema changed incompatibly, migrate or fail closed; do not deserialize-and-hope.
7. Treat task/run handles as capabilities: scope them, authenticate access, expire them where appropriate, and prevent cross-tenant reuse.
8. Support cancellation and terminal states explicitly.
9. Keep secrets out of durable state unless storage is designed to protect them.

## Output contract
Return `states`, `transitions`, `checkpoint_payload`, `idempotency_strategy`, `resume_preconditions`, `retry_policy`, `cancellation`, and `terminal_states`.

## Failure modes
- side effect before checkpoint followed by replay;
- approval detached from the specific action;
- resume against a changed schema or artifact version;
- task ID usable outside its authorization context;
- “pending” state with no expiry or owner;
- resuming under stale authorization, a different tenant, or an unverified task-handle bearer.

## Verification
Simulate a crash immediately before and after every external mutation and approval boundary. Resuming either snapshot must yield at most one committed side effect and the same valid terminal outcome.
