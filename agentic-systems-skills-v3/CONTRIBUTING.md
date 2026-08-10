# Contributing

A contribution should improve a distinct agent-system control surface, not merely add another prompt style.

Before proposing a skill:

1. Identify a repeated failure that existing skills do not own.
2. Explain the routing boundary against the two nearest existing skills.
3. Keep `SKILL.md` lean; move edge-case reference material into one-level `references/` files and deterministic behavior into scripts.
4. Add at least two positive routing cases.
5. If the new skill can be confused with an existing skill, add a `composition.yaml` routing boundary and one conflict case for each direction.
6. If composition order matters, add only the necessary precedence edge and a composition eval.
7. Include failure modes and a concrete verification loop.
8. Avoid time-sensitive vendor claims in the core skill.
9. Run the full validation suite from `README.md`.

A new skill should be rejected when the concern can be solved by tightening an existing skill, adding a reference, or improving a deterministic repository tool.
