---
name: shadow-ai-triage
description: 'Turns a useful but unofficial employee-built AI workflow into a governed enterprise disposition. Use for shadow AI, personal API keys/accounts, unsanctioned automations, policy breaches, or business dependence on an employee-created agent. Not for ordinary security incidents with no AI/workflow ownership question.'
license: MIT
compatibility: 'Agent Skills compatible clients; framework-neutral unless a reference says otherwise.'
metadata:
  author: MattDrabekTheUltimate
  version: "0.3.0"
  category: enterprise
  maturity: stable
---

# Shadow AI Triage

## Objective
Contain immediate risk without destroying useful discovery, then make a deliberate technical, legal, business, and people decision.

## Routing boundary
Use this when there is both **unauthorized AI implementation and potential business value/dependency**. It is not a substitute for incident response or legal advice.

## First response
1. Preserve evidence, ownership context, and a reproducible architecture map.
2. Stop only unsafe capabilities first; avoid deleting useful evidence/work by reflex.
3. Rotate/revoke exposed personal credentials and remove them from production paths.
4. Disable autonomous publication, destructive writes, or sensitive-data flows until reviewed.
5. Inventory vendors/models, accounts, API keys, data classes, integrations, prompts/skills, logs, permissions, and business dependencies.
6. Establish a manual fallback and owner for continuity.

## Six-plane assessment
Assess independently:
- technical reliability and maintainability;
- security/privacy/data residency/credential controls;
- legal/IP/licensing/employment/contract questions;
- process/governance/editorial or business policy;
- business value and replacement cost;
- people/management incentives and key-person dependency.

Read [triage-matrix.md](references/triage-matrix.md) before final disposition.

## Dispositions
Choose one with conditions:
- `retire`;
- `sandbox-and-rebuild`;
- `adopt-with-controls`;
- `commercialize-or-license` only after ownership/IP/employment questions are reviewed by qualified counsel.

## Management principle
Separate initiative from breach: preserve useful innovation, correct the control failure, and avoid incentives that drive future experimentation further underground.

## Output contract
Return `immediate_controls`, `business_dependency`, `six_plane_findings`, `ownership_unknowns`, `disposition`, `migration_plan`, `people_plan`, and `acceptance_gates`.

## Failure modes
- firing/deleting before preserving evidence or continuity;
- keeping personal accounts/keys in a “temporary” production path;
- treating technical usefulness as proof of legal ownership;
- adopting without rollback/logging/least privilege;
- ignoring key-person dependency because the app “works.”

## Verification
Production adoption requires company-controlled identities/credentials, least privilege, auditable data/tool flows, rollback, appropriate human approval, named ownership, maintainability, and measurable value. Legal/IP conclusions must be clearly separated from technical assessment.
