---
name: human-checkpoint-policy
description: 'Determines where an autonomous workflow must pause for human authorization. Use for irreversible, externally visible, financially/legal consequential, security-sensitive, high-blast-radius, or materially uncertain actions. Not for deciding whether tool data itself is trustworthy.'
license: MIT
compatibility: 'Agent Skills compatible clients; framework-neutral unless a reference says otherwise.'
metadata:
  author: MattDrabekTheUltimate
  version: "0.3.0"
  category: governance
  maturity: stable
---

# Human Checkpoint Policy

## Objective
Place approvals only where a human can materially reduce expected harm or provide business consent, while keeping authentication and authorization enforced by deterministic runtime controls.

## Routing boundary
This skill decides **whether/where a human must authorize action**. Use `tool-trust-boundary` first when the uncertainty comes from tool provenance or untrusted metadata.

## Risk dimensions
Classify each proposed action as `low`, `medium`, or `high` on:
- reversibility and rollback quality;
- external visibility or binding effect;
- financial/legal/regulatory consequence;
- data/credential sensitivity;
- blast radius and affected parties;
- evidence/model/tool uncertainty;
- authority: whether the user actually granted this scope and the runtime identity is permitted to exercise it.

Read [risk-matrix.md](references/risk-matrix.md) for borderline cases.

## Policy
Approval and authorization are different controls. A human approval may express intent, but it must never mint credentials, widen an ACL, or override a denied runtime policy unless that permission change is itself an explicitly authorized action.

- `auto`: reversible, in-scope, low consequence, evidence sufficient;
- `notify`: low/medium impact with reliable rollback and no missing authority;
- `approve-before-act`: high-impact, externally binding, destructive, costly, permission-expanding, or materially uncertain action;
- `human-only`: requires legal/business judgment, identity, consent, or authority that cannot be delegated to the agent.
- Revalidate identity, authorization scope, target state, and time-sensitive preconditions immediately before execution, especially after a durable pause.

## Output contract

### Approval packet
Give the approver the exact action, arguments/target, evidence, expected effect, alternatives, rollback, unresolved uncertainty, and scope of approval. Bind approval to a specific call/action whenever feasible.

## Failure modes
- approval fatigue from pausing every harmless step;
- vague “approve workflow” consent used for later materially different actions;
- asking after the irreversible action already happened;
- hiding uncertainty from the approver;
- treating silence or timeout as approval;
- confusing user approval with an authorization grant or assuming old permissions remain valid after resume.

## Verification
A checkpoint is justified only if review can change the action, constrain its scope, or supply missing authority. After approval, re-run deterministic authorization/precondition checks and verify that execution matched the approved action. If approval and runtime policy disagree, fail closed.
