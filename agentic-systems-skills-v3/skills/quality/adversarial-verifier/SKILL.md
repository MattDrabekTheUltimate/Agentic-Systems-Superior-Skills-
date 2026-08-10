---
name: adversarial-verifier
description: 'Independently tries to falsify a near-final agent output, plan, code change, or workflow. Use before shipping consequential work where plausible-looking defects could survive normal review. Not for routine evidence collection or designing a reusable eval suite.'
license: MIT
compatibility: 'Agent Skills compatible clients; framework-neutral unless a reference says otherwise.'
metadata:
  author: MattDrabekTheUltimate
  version: "0.3.0"
  category: quality
  maturity: stable
---

# Adversarial Verifier

## Objective
Search for decision-changing defects rather than improving prose or agreeing with the original reasoning.

## Routing boundary
This is a **single-result pre-ship attack**. Reusable regression/evaluation methodology belongs to `agent-evaluation-design`; ordinary factual grounding belongs to `evidence-gated-answering`.

## Attack sequence
1. Restate the actual success condition and strongest consequential claim.
2. Identify hidden assumptions, omitted constraints, and state dependencies.
3. Seek counterexamples, boundary cases, adversarial inputs, and conflicting evidence.
4. Challenge provenance, freshness, authorization, and data leakage paths.
5. Test whether verification can detect the failures it claims to detect.
6. For code/workflows, inspect retries, concurrency, idempotency, partial failure, rollback, and destructive side effects.
7. Use an independent test/data source/failure model when available; do not simply replay the author's reasoning.
8. Classify findings as `critical`, `material`, or `minor` based on impact, not cosmetic severity.

## Output contract
For each finding return `severity`, `failure_scenario`, `evidence_or_reproduction`, `impact`, `repair`, and `retest`. If no material defect is found, state what was actually tested.

## Failure modes
- “looks good” review with no attempted falsification;
- style feedback disguised as risk review;
- same model assumptions used as both proof and verifier;
- reporting theoretical issues with no plausible failure path;
- finding defects but not re-testing repairs.

## Verification
Every critical/material finding must be fixed, disproven, or explicitly accepted as residual risk, followed by re-testing of the original failure scenario.
