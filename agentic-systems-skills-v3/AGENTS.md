# AGENTS.md

When editing this repository:

1. Treat every `SKILL.md` description as a routing API. It must say what the skill does, when to use it, and what neighboring concern it does **not** own.
2. Preserve one-skill-one-concern. Add a skill only when the new concern cannot be expressed cleanly as a reference or a refinement of an existing skill.
3. If a description changes materially, update direct routing cases and any relevant confusable-pair cases.
4. If two skills can plausibly collide, add them to `composition.yaml:routing_boundaries` and test both directions in `evals/routing_conflicts.jsonl`.
5. If order matters when skills compose, declare only the minimum justified hard precedence. Hard precedence must remain acyclic.
6. Keep time-sensitive vendor/protocol facts out of core skills. Put current implementation notes in `docs/` or optional references.
7. Prefer deterministic code for deterministic validation/installation; keep judgment in skill instructions.
8. Do not add secrets, absolute environment paths, symlinked resources, hidden network calls, or destructive setup behavior.
9. Treat bundled `skills/**/scripts/` as executable supply-chain surface; document dependencies and failure behavior.
10. Run the full validation command set from `README.md` before completion. Zero errors is required; investigate warnings rather than suppressing them casually.
