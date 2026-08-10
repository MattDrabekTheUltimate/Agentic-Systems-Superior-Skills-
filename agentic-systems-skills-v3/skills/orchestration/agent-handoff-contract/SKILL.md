---
name: agent-handoff-contract
description: 'Creates a loss-resistant state transfer when responsibility moves between agents, sessions, or runtimes. Use for agent-to-agent handoffs, resumable ownership changes, or specialist delegation. Not for compressing context that stays with the same owner; use context-budget-manager.'
license: MIT
compatibility: 'Agent Skills compatible clients; framework-neutral unless a reference says otherwise.'
metadata:
  author: MattDrabekTheUltimate
  version: "0.3.0"
  category: orchestration
  maturity: stable
---

# Agent Handoff Contract

## Objective
Transfer enough state for the receiver to continue correctly without replaying the entire history or silently changing the goal.

## Routing boundary
Use this when **ownership changes**. For same-owner context reduction use `context-budget-manager`; for long waits/restarts and replay semantics use `durable-run-contract`.

## Handoff packet
Include only decision-relevant state:
- `objective`: current success condition;
- `completed`: verified work already done;
- `artifacts`: stable identifiers/paths plus versions or hashes when relevant;
- `constraints`: permissions, prohibitions, deadlines, budgets, data boundaries;
- `decisions`: active choices and why they were made;
- `open_questions`: unresolved items that can change the outcome;
- `risks`: known failure modes and residual uncertainty;
- `next_action`: one concrete next step;
- `verification`: what has been checked and what remains unverified;
- `correlation`: task/run/context IDs when the runtime exposes them.

## Workflow
1. Freeze mutable work long enough to identify a consistent handoff point.
2. Distinguish facts from assumptions and completed work from proposed work.
3. Point to artifacts instead of pasting large content when the receiver can access them.
4. Preserve stable IDs across protocol boundaries; do not invent replacement IDs.
5. If capabilities differ across agents/runtimes, state the required capability and confirm it before transfer.
6. Receiver restates objective, constraints, and next action before mutating external state.
7. Sender retains ownership until receipt is acknowledged when loss would be material.

## Output contract
Return a single structured handoff packet plus `ack_required: yes|no`.

## Failure modes
- hidden dependency on chat history;
- stale artifact pointer or missing version;
- ambiguous ownership after transfer;
- secrets copied into the handoff unnecessarily;
- “continue” without a concrete next action.

## Verification
A cold receiver with only the packet and referenced artifacts must be able to state the correct objective, constraints, current state, and next safe action without guessing.
