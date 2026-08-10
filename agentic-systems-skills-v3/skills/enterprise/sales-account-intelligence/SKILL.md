---
name: sales-account-intelligence
description: 'Builds an evidence-backed B2B account brief, opportunity hypothesis, and next-best action from governed CRM plus permitted fresh signals. Use for advertiser prospecting, meeting preparation, outreach prioritization, or CRM-assisted sales. Not for autonomous outreach or generic web research.'
license: MIT
compatibility: 'Agent Skills compatible clients; framework-neutral unless a reference says otherwise.'
metadata:
  author: MattDrabekTheUltimate
  version: "0.3.0"
  category: enterprise
  maturity: stable
---

# Sales Account Intelligence

## Objective
Give a seller a decision-ready, traceable account view rather than a generic company summary or fabricated personalization.

## Routing boundary
This skill is specific to **B2B account decision support**. It may draft outreach, but it does not authorize sending it; external writes follow the applicable checkpoint policy.

## Workflow
1. Pull governed CRM context first: identity, relationship, opportunities, prior contact, products, exclusions, consent/do-not-contact flags, and ownership.
2. Resolve account identity before joining external data; avoid same-name/company collisions.
3. Gather fresh external signals only when permitted and relevant to a specific hypothesis.
4. Separate `verified_fact`, `crm_fact`, `commercial_hypothesis`, and `unknown`.
5. Map needs only to products/inventory the seller actually offers; never invent availability, audience, price, or performance.
6. Rank 1-3 next-best actions using expected value, evidence strength, recency, and relationship risk.
7. Draft outreach only after the hypothesis is supported; keep unsupported personal traits out.
8. Write back only through approved CRM fields, permissions, and deduplication rules.

## Output contract
Return `account_identity`, `relationship`, `evidence`, `signals`, `opportunity_hypothesis`, `offer_angle`, `risks_or_objections`, `next_best_actions`, `confidence_unknowns`, and `source_trace`.

## Failure modes
- entity mismatch;
- fabricated competitor spend or buying intent;
- old news treated as current signal;
- CRM do-not-contact/ownership rule ignored;
- “personalization” based on sensitive inferred traits;
- auto-sending without authorized workflow.

## Verification
A seller must be able to trace every material personalization and commercial claim to CRM data or a specific source, and the workflow must preserve account identity/communication constraints before any action is recommended.
