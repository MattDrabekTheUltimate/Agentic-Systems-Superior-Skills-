---
name: agent-roi-case
description: 'Builds a decision-grade economic case for a defined AI-agent workflow. Use when deciding whether to pilot, fund, scale, or retire a candidate agent use case. Not for discovering which workflow step should be agentified in the first place.'
license: MIT
compatibility: 'Agent Skills compatible clients; framework-neutral unless a reference says otherwise.'
metadata:
  author: MattDrabekTheUltimate
  version: "0.3.0"
  category: product
  maturity: stable
---

# Agent ROI Case

## Objective
Estimate value from workflow economics and explicit uncertainty rather than generic productivity claims.

## Routing boundary
Use this after a **candidate intervention is defined**. If the use case itself is still vague, start with `agentic-workflow-discovery`.

## Baseline
Capture volume, labor time, wait/delay cost, quality/rework, current tooling, revenue/conversion where relevant, risk/incident cost, and human-review burden.

## Value model
Estimate separately:
- capacity released (not automatically “headcount saved”);
- cycle-time reduction;
- quality/rework effect;
- incremental revenue/conversion only with a plausible causal pathway;
- avoided risk/loss;
- new operating cost: model/tool usage, retrieval, integration, human review, observability, evaluation, maintenance, security, incidents, vendor/runtime overhead.

## Workflow
1. Mark every input `measured`, `estimated`, or `assumed`.
2. Build conservative/base/upside scenarios.
3. Include adoption/utilization: a capable workflow unused in practice creates little value.
4. Include quality displacement and review burden.
5. Calculate break-even volume/value and payback where inputs permit.
6. Identify the two assumptions with greatest decision sensitivity.
7. Recommend `do-not-build`, `pilot`, `build`, or `scale` with next-stage gate metrics.

## Output contract
Return `baseline`, `value_drivers`, `cost_stack`, `scenarios`, `break_even`, `sensitivity`, `decision`, and `stage_gates`.

## Failure modes
- converting all time saved directly to cash savings;
- double-counting revenue and capacity;
- ignoring review/maintenance/eval cost;
- precise ROI built on unmeasured adoption;
- upside scenario presented as forecast.

## Verification
Vary the two highest-impact uncertain assumptions until the recommendation flips. Surface those thresholds; if tiny changes flip the decision, recommend measurement/pilot rather than pretending the ROI is settled.
