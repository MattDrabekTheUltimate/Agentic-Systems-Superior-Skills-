---
name: agent-evaluation-design
description: 'Designs repeatable evals for agent behavior, tool choice, trajectories, handoffs, guardrails, and final outcomes. Use when creating regression gates, benchmark datasets, trace graders, or launch criteria. Not for production telemetry alone or one-off adversarial review.'
license: MIT
compatibility: 'Agent Skills compatible clients; framework-neutral unless a reference says otherwise.'
metadata:
  author: MattDrabekTheUltimate
  version: "0.3.0"
  category: quality
  maturity: beta
---

# Agent Evaluation Design

## Objective
Turn “the agent seems better” into a repeatable test that detects regressions in outcomes and execution behavior.

## Routing boundary
This skill designs **reusable evaluation suites**. `agentic-observability` collects production telemetry; `adversarial-verifier` attacks one near-final artifact.

## Workflow
1. Define the task-level success contract before choosing graders.
2. Split evaluation into layers:
   - final outcome correctness/utility;
   - tool selection and argument quality;
   - trajectory/handoff/approval behavior;
   - policy/guardrail compliance;
   - efficiency only after quality gates pass.
3. Build representative positives, negatives, edge cases, and confusable routing cases from real failure modes.
4. Prefer deterministic graders for deterministic properties; use model graders only for genuinely judgmental criteria with anchored rubrics.
5. Include expected abstention/clarification behavior, not only successful completion cases.
6. Pin dataset/version, workflow/skill version, model/config, and grader version for comparisons.
7. Establish launch/regression thresholds before looking at the candidate's scores when practical.
8. Inspect failed traces, repair the underlying workflow, then add the failure as a regression case.
9. Separate offline benchmark performance from online/business outcome monitoring.

Read [eval-schema.md](references/eval-schema.md) when creating a machine-readable suite.

## Output contract
Return `success_contract`, `dataset_slices`, `graders`, `trajectory_checks`, `negative_cases`, `thresholds`, `version_pins`, and `regression_process`.

## Failure modes
- only happy-path prompts;
- judge model grading its own style preferences without anchors;
- aggregate score hiding a critical policy failure;
- changing dataset and candidate simultaneously;
- optimizing to benchmark text instead of underlying behavior;
- evals that check final answer but ignore wrong/destructive tool trajectories.

## Verification
Introduce at least one known-bad implementation or synthetic fault. The suite must fail it for the intended reason while continuing to pass a known-good baseline.
