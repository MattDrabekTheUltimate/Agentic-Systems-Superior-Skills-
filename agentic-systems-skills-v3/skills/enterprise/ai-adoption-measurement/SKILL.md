---
name: ai-adoption-measurement
description: 'Measures whether organizational AI adoption creates repeatable business value rather than login, prompt, or token-volume vanity metrics. Use for rollout KPIs, license evaluation, team adoption programs, and adoption failure diagnosis. Not for per-run agent telemetry.'
license: MIT
compatibility: 'Agent Skills compatible clients; framework-neutral unless a reference says otherwise.'
metadata:
  author: MattDrabekTheUltimate
  version: "0.3.0"
  category: enterprise
  maturity: stable
---

# AI Adoption Measurement

## Objective
Measure governed behavior change and business outcomes, not mere access or AI activity.

## Routing boundary
This skill evaluates **people/team adoption over time**. Use `agentic-observability` for production workflow traces and reliability.

## Baseline first
Before rollout, capture the current workflow's cycle time, quality/error/rework, throughput, employee effort, risk, and the business outcome that matters for that team.

## Measurement stack
Track separately:
1. `access`: eligible users with governed access;
2. `meaningful_adoption`: users applying AI to defined, approved workflows;
3. `behavior_change`: repeatable workflow change rather than one-off experimentation;
4. `quality_and_risk`: rework, error, incident, policy, and review burden;
5. `business_outcome`: time, revenue, conversion, service, satisfaction, risk, or capacity effects;
6. `sustainability`: continued value after novelty/training effects and total operating cost.

Read [kpi-library.md](references/kpi-library.md) when selecting team-specific measures.

## Anti-vanity test
A success metric fails if it can increase while the relevant business outcome stays flat or worsens. Logins, prompt count, and token spend are diagnostic/denominator metrics, not proof of value.

## Workflow
1. Choose 1-3 defined workflows, not “AI use” generally.
2. Establish baseline and eligible population.
3. Track adoption funnel and outcome together.
4. Segment by workflow/team/cohort; averages can hide failure.
5. Check displacement: rework, review time, tool cost, incidents, and work shifted to others.
6. Combine quantitative telemetry with structured qualitative barriers.
7. Define success/failure thresholds and next action before scaling licenses.

## Output contract
Return `workflow`, `baseline`, `adoption_funnel`, `outcome_kpis`, `quality_risk_kpis`, `costs`, `segments`, `failure_threshold`, and `decision_cadence`.

## Failure modes
- no baseline;
- license activation treated as adoption;
- self-reported hours saved without output/quality check;
- quality/rework cancels speed gains;
- users revert to private accounts while enterprise usage appears healthy;
- scaling before causally plausible value is demonstrated.

## Verification
Every claimed benefit must have a baseline, post-change measure, plausible causal link, and displaced-cost/rework check. If attribution is weak, label the result as correlation rather than proven impact.
