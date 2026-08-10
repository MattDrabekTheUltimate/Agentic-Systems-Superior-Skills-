# Compatibility

## Core format

Every skill follows the open Agent Skills folder convention: a required `SKILL.md` with YAML frontmatter and Markdown instructions, plus optional `references/`, `scripts/`, and `assets/` resources.

Core skills avoid client-specific invocation flags. If a runtime needs extra configuration, keep that configuration outside the portable `SKILL.md` contract or place it in runtime-specific optional files without making the skill depend on them.

## Runtime assumptions

Most skills are process primitives and need no external package. They assume only that the host agent can read the skill instructions and apply them to the tools/context it actually has.

A skill must never imply that a capability exists merely because a protocol supports it. At runtime, verify available tools, approvals, persistence, sandboxing, tracing, and remote-agent capabilities before relying on them.

## Protocol mapping

- Current MCP is stateless at the protocol core; do not depend on hidden transport session state for durable workflows. Use explicit handles/IDs and validate authorization on resume.
- MCP tool annotations can inform a risk model only when their server is trusted; the core `tool-trust-boundary` therefore treats annotations as claims, not guarantees.
- A2A Agent Cards can describe remote agent capabilities; the handoff/router skills still require capability and identity checks before transfer.
- Long-running task APIs differ by runtime; `durable-run-contract` defines implementation-neutral invariants such as state versioning, idempotency, authorization-on-resume, and crash-boundary tests.
