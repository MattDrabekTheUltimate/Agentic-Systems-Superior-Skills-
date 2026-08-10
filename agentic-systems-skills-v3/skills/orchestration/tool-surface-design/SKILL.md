---
name: tool-surface-design
description: 'Designs the tool surface exposed to an agent so discovery stays precise, schemas stay small, and dangerous capabilities are not available by default. Use when choosing tool namespaces, deferred loading, read/write splits, or capability discovery. Not for deciding workflow ownership or judging whether returned data is trustworthy.'
license: MIT
compatibility: 'Agent Skills compatible clients; framework-neutral unless a reference says otherwise.'
metadata:
  author: MattDrabekTheUltimate
  version: "0.3.0"
  category: orchestration
  maturity: beta
---

# Tool Surface Design

## Objective
Expose the minimum capability surface an agent needs for the current stage, with unambiguous schemas and risk-aware grouping.

## Routing boundary
This skill decides **which tools the model can see and how they are organized**. `tool-trust-boundary` evaluates tool/result trust; `agent-workflow-router` decides task ownership.

## Workflow
1. Start from the stage objective; list required capabilities, not vendors.
2. Remove tools that cannot contribute to the stage's acceptance criteria.
3. Separate read-only discovery from state-changing operations when the platform allows it.
4. Group related tools into small, coherent namespaces with unique verbs and non-overlapping descriptions.
5. Prefer deferred/tool-search discovery for large catalogs rather than injecting every schema into every turn.
6. Preserve structured return types and stable error semantics; avoid free-text-only tool contracts for machine decisions.
7. Bind credentials/authorization to the smallest tool, namespace, tenant, and operation scope the stage needs; do not expose a model-wide credential merely because several tools share a backend.
8. Mark destructive, open-world, non-idempotent, or approval-sensitive behavior in trusted metadata/policy where supported, but never treat self-declared annotations as proof of safety.
9. Re-check capabilities after a handoff or remote-agent discovery; do not assume the next runtime exposes the same surface.
10. Version tool schemas that participate in durable workflows.

## Output contract
Return `stage`, `required_capabilities`, `immediate_tools`, `deferred_tools`, `namespaces`, `credential_scopes`, `write_tools`, `approval_sensitive`, `schema_collisions`, and `removed_tools`.

## Failure modes
- exposing a giant tool catalog “just in case”;
- names/descriptions that make two tools indistinguishable;
- mixing read and destructive write actions behind one vague tool;
- trusting unverified annotations from an untrusted server;
- changing return shape without versioning or downstream tests;
- giving a read-only stage credentials that can also perform writes or cross-tenant access.

## Verification
For every exposed tool, complete the sentence: “Without this tool, this stage cannot satisfy ___.” Remove any tool without a concrete answer, then test representative prompts for wrong-tool selection.
