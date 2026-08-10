---
name: decision-ledger
description: 'Maintains a durable history of consequential decisions, rationale, evidence, status, and supersession across agent sessions. Use when future runs must know why a choice was made. Not for compacting the current working context or storing raw chat history.'
license: MIT
compatibility: 'Agent Skills compatible clients; framework-neutral unless a reference says otherwise.'
metadata:
  author: MattDrabekTheUltimate
  version: "0.3.0"
  category: memory
  maturity: stable
---

# Decision Ledger

## Objective
Preserve decisions as auditable state so future agents do not reopen settled questions or treat obsolete choices as current.

## Routing boundary
This is **durable decision history**. Use `context-budget-manager` for the active working set and `durable-run-contract` for execution checkpoint state.

## Entry schema
Record:
- `decision_id` and timestamp/version if available;
- `decision`;
- `status`: active, superseded, reversed, expired;
- `reason`;
- `evidence`/artifact references;
- material assumptions;
- alternatives rejected;
- owner/authority;
- review trigger or expiry;
- `supersedes` / `superseded_by` links.

## Workflow
1. Append new entries rather than silently rewriting history.
2. Mark superseded/reversed entries explicitly.
3. Store references and stable IDs instead of duplicating large artifacts.
4. Distinguish a business decision from a temporary implementation detail.
5. Set a review trigger for decisions dependent on changing facts.
6. Never store credentials or unnecessary sensitive conversation content.

## Output contract
Return the active decision plus its lineage and review trigger; expose historical entries only when useful.

## Failure modes
- ledger becomes a second chat transcript;
- stale entry remains “active” after replacement;
- rationale has no evidence/authority;
- temporary assumption hardens into permanent policy;
- two active contradictory decisions with no precedence.

## Verification
For each active decision, a future agent must be able to answer: who/what authorized it, what evidence supported it, what would cause review, and which older decision it replaced.
