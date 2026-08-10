---
name: agentic-observability
description: 'Defines production telemetry and operational metrics for agent workflows across outcomes, traces, tool calls, handoffs, approvals, cost, and failures. Use after an agent is running or piloting in a real environment. Not for workforce AI-adoption KPIs or reusable offline eval design.'
license: MIT
compatibility: 'Agent Skills compatible clients; framework-neutral unless a reference says otherwise.'
metadata:
  author: MattDrabekTheUltimate
  version: "0.3.0"
  category: enterprise
  maturity: stable
---

# Agentic Observability

## Objective
Distinguish “the run completed” from “the workflow achieved the intended outcome safely, efficiently, and reproducibly.”

## Routing boundary
This skill covers **runtime/production telemetry**. `agent-evaluation-design` defines repeatable test suites; `ai-adoption-measurement` measures organizational behavior/business adoption.

## Telemetry model
Capture per run when available:
- workflow, agent, prompt/skill/config versions;
- run/trace/conversation correlation IDs;
- model calls and token/compute usage;
- tool calls, arguments classification, result/error class, retries;
- handoffs, routing decisions, and checkpoint/approval events;
- latency by stage and end-to-end;
- final outcome and independent verification result;
- rollback/incident/silent-failure marker;
- business outcome join key where privacy policy permits.

Read [telemetry-schema.md](references/telemetry-schema.md) for a vendor-neutral field map.

## Metrics
Prefer: verified-success rate, task-specific outcome rate, wrong-tool rate, intervention/approval rate, recovery rate, silent-failure discovery rate, p50/p95 latency, cost per **verified** outcome, policy violations, and rollback/incident rate.

## Rules
1. Version enough of the workflow to attribute regressions.
2. Separate model, routing, tool/integration, policy, data, and human-decision failures.
3. Do not log raw secrets or sensitive content when IDs, hashes, redacted fields, or aggregates suffice.
4. Treat traces as sensitive data: define retention and access explicitly.
5. Sample qualitative traces even when aggregate metrics look healthy.
6. Connect operational metrics to task/business outcomes; completion volume is not success.

## Output contract
Return `trace_fields`, `metrics`, `alerts`, `sampling`, `retention`, `privacy_controls`, `outcome_join`, and `dashboard_questions`.

## Failure modes
- dashboard counts calls but cannot identify wrong outcomes;
- no workflow/version attribution;
- raw prompt/tool content retained by default;
- average latency hiding pathological tails;
- evaluating adoption from runtime invocation counts alone.

## Verification
Take one known failed run and one successful run. Operators must be able to reconstruct the decision/tool path, identify the failing class, and verify the business outcome without needing data that policy says should not be retained.
