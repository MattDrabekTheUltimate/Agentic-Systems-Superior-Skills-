---
name: agentic-workflow-discovery
description: 'Finds where an agent should automate, assist, observe, or stay out of an existing human workflow. Use when converting a business process into an AI/agent product and selecting the smallest valuable intervention. Not for economics of a use case already selected.'
license: MIT
compatibility: 'Agent Skills compatible clients; framework-neutral unless a reference says otherwise.'
metadata:
  author: MattDrabekTheUltimate
  version: "0.3.0"
  category: product
  maturity: stable
---

# Agentic Workflow Discovery

## Objective
Design around a measurable workflow bottleneck and control boundary, not around whatever AI feature is fashionable.

## Routing boundary
This skill answers **where/how an agent should enter the workflow**. Use `agent-roi-case` after a candidate intervention exists and the funding/economic decision is the question.

## Workflow
1. Map the current process from trigger to business outcome, including waits and informal workarounds.
2. For each step record owner, input, output, systems, frequency, wait time, repetition, judgment, sensitivity, reversibility, authority, and failure cost.
3. Mark each step `automate`, `assist`, `observe`, or `human-only`.
4. Prefer high-frequency/high-friction steps with clear inputs, verifiable outputs, bounded blast radius, and recoverable failure.
5. Keep ambiguous authority, consent, and irreducible judgment with humans unless a specific checkpoint solves the risk.
6. Identify data/tool prerequisites and integration friction before assuming model capability is the bottleneck.
7. Define the smallest end-to-end slice that changes a business metric.
8. Establish baseline and failure/rollback path before build.

## Output contract
Return `workflow_map`, `bottleneck`, `intervention_mode`, `human_boundary`, `mvp_slice`, `data_tools`, `failure_modes`, `baseline`, and `success_metric`.

## Failure modes
- agentifying a low-value step because it demos well;
- automating a judgment step with no verifiable output;
- ignoring integration/data work;
- measuring feature use rather than workflow outcome;
- MVP that spans too many systems to learn anything quickly.

## Verification
If the proposed agent disappeared, name the business metric and workflow step that would measurably worsen. If none can be named, the intervention is not yet sufficiently grounded.
