---
name: uncertainty-budget
description: 'Tracks how uncertain inputs compound and which ones are decision-critical. Use when a recommendation depends on inferred, estimated, stale, correlated, or unknown inputs. Not for collecting evidence itself or assigning arbitrary numeric probabilities.'
license: MIT
compatibility: 'Agent Skills compatible clients; framework-neutral unless a reference says otherwise.'
metadata:
  author: MattDrabekTheUltimate
  version: "0.3.0"
  category: quality
  maturity: stable
---

# Uncertainty Budget

## Objective
Prevent a chain of individually plausible assumptions from becoming an unjustifiably confident decision.

## Routing boundary
Use this for **decision sensitivity under uncertainty**. Use `evidence-gated-answering` to establish factual support and `adversarial-verifier` to attack a completed result.

## Workflow
1. List only inputs that can materially affect the decision.
2. Label each `verified`, `estimated`, `inferred`, `stale`, or `unknown`.
3. Identify shared sources or causal links so correlated uncertainty is not counted as independent evidence.
4. Rank each input by decision sensitivity and cost of verification.
5. Verify high-sensitivity/low-cost inputs first.
6. Use ranges or conditions rather than a point estimate when evidence supports only a range.
7. If unresolved uncertainty can flip the recommendation, return a conditional decision or explicit hold rather than false certainty.

## Output contract
Return `assumption`, `status`, `correlation_group`, `decision_sensitivity`, `verification_cost`, `next_check`, and `residual_effect`.

## Failure modes
- multiplying invented confidence percentages;
- treating five sources derived from one upstream source as independent;
- spending research effort on low-impact unknowns;
- hiding a decision-flipping assumption in footnotes;
- equating lack of evidence with evidence of absence.

## Verification
Run a flip test over plausible values/states for each material uncertain input. Anything that changes the decision must be verified, bounded, or made an explicit condition of the recommendation.
