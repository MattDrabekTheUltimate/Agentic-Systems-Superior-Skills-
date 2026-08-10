---
name: evidence-gated-answering
description: 'Prevents unsupported factual output by attaching consequential claims to evidence of the right authority and scope. Use for research, due diligence, executive briefs, factual recommendations, or source-grounded decisions. Not for decision-sensitivity analysis or final adversarial red-teaming.'
license: MIT
compatibility: 'Agent Skills compatible clients; framework-neutral unless a reference says otherwise.'
metadata:
  author: MattDrabekTheUltimate
  version: "0.3.0"
  category: quality
  maturity: stable
---

# Evidence-Gated Answering

## Objective
Allow only claims whose evidentiary status is explicit enough for the consequence of being wrong.

## Routing boundary
This skill asks **“what supports this claim?”** `uncertainty-budget` asks whether unresolved inputs can flip a decision; `adversarial-verifier` attacks the near-final result from a different failure model.

## Claim ledger
Classify each material claim internally:
- `verified`: directly supported by authoritative evidence;
- `derived`: deterministic transformation of verified inputs;
- `inferred`: interpretation supported but not directly stated;
- `unknown`: evidence is insufficient or inaccessible.

## Workflow
1. Extract material claims that affect the answer/recommendation.
2. Match each claim to evidence supporting the exact wording and scope.
3. Prefer first-party/primary/authoritative evidence for consequential or technical claims.
4. Check date/freshness when the fact can change.
5. Preserve disagreement between reliable sources and label inference as inference.
6. Convert `unknown` into a research question, or weaken/withhold the claim.
7. Keep citations/evidence adjacent to the supported claim in the user-facing result when citations are expected.

## Output contract
Keep normal output readable. Expose the full ledger when auditability is requested or when an unsupported dependency would change the decision.

## Failure modes
- citation supports the topic but not the exact claim;
- secondary summary used where a primary technical source is available;
- fresh-status claim supported by an old document;
- inferred relationship written as a sourced fact;
- many citations creating false confidence around one unsupported core premise.

## Verification
Trace every consequential recommendation backward through its factual dependencies. Any unsupported dependency must be researched, qualified, removed, or surfaced as a condition.
