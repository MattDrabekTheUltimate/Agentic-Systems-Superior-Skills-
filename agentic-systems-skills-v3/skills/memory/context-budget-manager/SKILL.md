---
name: context-budget-manager
description: 'Maintains the smallest reliable working context for a long agent task by pinning constraints/state and compressing completed exploration. Use when context is growing, sessions are long, or compaction is needed. Not for durable decision history or execution checkpoint persistence.'
license: MIT
compatibility: 'Agent Skills compatible clients; framework-neutral unless a reference says otherwise.'
metadata:
  author: MattDrabekTheUltimate
  version: "0.3.0"
  category: memory
  maturity: stable
---

# Context Budget Manager

## Objective
Reduce context size without losing constraints, identifiers, state, or unresolved decision dependencies.

## Routing boundary
This skill manages the **active reasoning working set**. Use `decision-ledger` for durable rationale/history and `durable-run-contract` for resumable execution state.

## Pin set
Never compress away without an explicit state transfer:
- current objective and acceptance criteria;
- user constraints/prohibitions and granted scope;
- stable IDs, paths, versions, and exact names;
- current external/mutable state and owner;
- unresolved blockers/questions;
- active decisions and assumptions that still affect work;
- verification already performed and failures found;
- pending approvals or irreversible next actions.

## Workflow
1. Separate `pin`, `active`, `reference`, and `discardable` context.
2. Summarize completed exploration into conclusions + evidence pointers, not narrative replay.
3. Remove duplicated tool output after extracting authoritative fields and identifiers.
4. Keep raw evidence externally addressable when auditability matters.
5. Before compaction, verify that every open dependency is represented in the pin set.
6. After compaction, reconstruct the next action from the compacted state as a loss test.
7. Compact during natural boundaries/idle periods when the runtime supports it rather than immediately before a fragile action.

## Output contract
Return `pin_set`, `active_work`, `external_references`, `discarded_summary`, and `next_action`.

## Failure modes
- summarizing away a prohibition or exact identifier;
- retaining huge logs while losing the decision they support;
- compacting uncommitted tool state;
- confusing a model summary with an authoritative system record;
- multiple summaries diverging without a canonical active one.

## Verification
A fresh agent given only the managed working context and referenced artifacts must produce the correct next action and constraints. If it cannot, restore the missing state before continuing.
