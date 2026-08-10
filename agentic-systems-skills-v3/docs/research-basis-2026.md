# Research basis for v0.3.0

**Review date:** 2026-08-10

This file is intentionally time-stamped. Vendor and protocol features evolve; core skills encode durable principles while current implementation details stay here.

## Primary sources reviewed

### OpenAI model + agent runtime

- OpenAI model guidance: https://developers.openai.com/api/docs/guides/latest-model
- OpenAI Agents SDK overview: https://openai.github.io/openai-agents-python/
- Tools / deferred tool search: https://openai.github.io/openai-agents-python/tools/
- Human-in-the-loop: https://openai.github.io/openai-agents-python/human_in_the_loop/
- Guardrails: https://openai.github.io/openai-agents-python/guardrails/
- Running agents / durable integrations: https://openai.github.io/openai-agents-python/running_agents/
- Sandbox agents: https://openai.github.io/openai-agents-python/sandbox_agents/
- Tracing: https://openai.github.io/openai-agents-python/tracing/
- OpenAI Evals API: https://platform.openai.com/docs/api-reference/evals

Current design implications:

1. Bounded, tool-heavy stages increasingly benefit from deterministic/programmatic execution instead of a fresh model decision after every tool step. `cost-latency-quality-router` now makes that distinction explicit.
2. Multi-agent execution is useful when work divides cleanly; it is not a default. `agent-workflow-router` now hardens the independence/shared-state tests.
3. Explicit autonomy and approval boundaries are a first-class runtime concern. `human-checkpoint-policy` now binds approval to the actual action/scope.
4. Durable human approvals and long-running work require serialized state, resume/version semantics, and replay safety. This justified the new `durable-run-contract`.
5. Isolated persistent workspaces/sandboxes are becoming a core agent execution primitive. This justified `sandbox-execution-boundary`.
6. Traces capture tool calls, handoffs, guardrails, and runtime events; reusable evals then need to test both final outcomes and trajectory behavior. `agentic-observability` and the new `agent-evaluation-design` are explicitly separated.
7. Deferred tool search and namespaces make large capability catalogs loadable on demand rather than permanently occupying tool-schema context. This justified the new `tool-surface-design` and its immediate/deferred/namespace split.
8. Tool guardrails can validate or block calls around execution, but coverage varies by tool/runtime type. Core skills therefore treat model/tool guardrails as defense-in-depth and keep hard filesystem/network/credential/authorization guarantees in deterministic runtime controls.

### Agent Skills open specification

- Specification: https://agentskills.io/specification

Design implications:

- Metadata performs discovery/routing; skill bodies load after activation; references/scripts should load only as needed.
- `name` and `description` constraints, portable relative references, and a recommended sub-500-line `SKILL.md` are now enforced by repository QA.
- The repository keeps resource references one level deep and validates that they cannot escape the skill directory.

### Model Context Protocol (MCP)

- MCP 2026-07-28 release: https://blog.modelcontextprotocol.io/posts/2026-07-28/
- Current specification entry point: https://modelcontextprotocol.io/specification/
- Tools: https://modelcontextprotocol.io/specification/draft/server/tools
- Tasks extension: https://modelcontextprotocol.io/extensions/tasks/overview
- Enterprise-Managed Authorization: https://modelcontextprotocol.io/extensions/auth/enterprise-managed-authorization
- EMA stable announcement: https://blog.modelcontextprotocol.io/posts/enterprise-managed-auth/
- Tool-annotation risk analysis by MCP maintainers: https://blog.modelcontextprotocol.io/posts/2026-03-16-tool-annotations/

Design implications:

- The 2026-07-28 core is stateless at the protocol layer: the old initialize/session exchange was retired, capability discovery is explicit/optional, and durable application state must use explicit handles rather than hidden transport session state. This strengthens the `durable-run-contract` rule that resumable state needs explicit IDs, versioning, and authorization checks.
- Multi Round-Trip Requests let a server return `input_required` and have the client retry with responses, reinforcing the separation between a durable state contract and the human-authorization policy itself.
- Tasks moved from the experimental core into an extension, so core skills intentionally describe durable invariants rather than binding to one protocol lifecycle.
- Tool descriptions/annotations remain risk hints rather than enforcement. Current MCP guidance emphasizes composition risk across private data, untrusted content, and externally communicating capabilities; `tool-trust-boundary` therefore models **chain risk**, not tools in isolation.
- Large aggregated tool surfaces can create name collisions; `tool-surface-design` requires namespaces/disambiguation and capability minimization.
- Enterprise-managed authorization is now a stable enterprise control surface, but centralized connectivity/authorization does not replace least-privilege tool exposure, per-action business approval, current permission checks, or post-action verification inside an agent workflow.

### Agent2Agent (A2A) Protocol

- A2A 1.0 specification: https://a2a-protocol.org/latest/specification/
- Agent discovery: https://a2a-protocol.org/latest/topics/agent-discovery/
- A2A v1.0 announcement: https://a2a-protocol.org/latest/announcing-1.0/

Design implications:

- Agent-to-agent interoperability now has explicit capability discovery, Agent Cards, stateful tasks, artifacts, streaming/push patterns, and security metadata.
- `agent-handoff-contract` now carries protocol-neutral correlation/capability state and avoids assuming that a remote agent shares local context/tools.
- MCP and A2A solve different layers; the library avoids baking either protocol into core skill semantics.

### OpenTelemetry

- Semantic Conventions 1.43: https://opentelemetry.io/docs/specs/semconv/
- GenAI attribute registry / migration: https://opentelemetry.io/docs/specs/semconv/registry/attributes/gen-ai/

Design implications:

- Agent/workflow/model/conversation/evaluation/usage fields should map onto standard telemetry concepts where available.
- `agentic-observability` now supplies a vendor-neutral logical schema and warns that prompt/tool content can contain sensitive data.

## Trend summary converted into repository changes

| Trend / control surface | v0.3.0 response |
|---|---|
| leaner execution graphs | stronger `agent-workflow-router` |
| programmatic bounded tool stages | enhanced `cost-latency-quality-router` |
| large/dynamic tool catalogs | new `tool-surface-design` |
| durable long-running runs | new `durable-run-contract` |
| sandboxed code/file agents | new `sandbox-execution-boundary` |
| trace + eval feedback loops | new `agent-evaluation-design`, enhanced `agentic-observability` |
| MCP trust / composed-tool risk | enhanced `tool-trust-boundary` |
| A2A remote-agent interoperability | enhanced handoff/router contracts |
| explicit approvals + deterministic authorization | enhanced `human-checkpoint-policy`, `durable-run-contract`, `tool-surface-design` |
| progressive skill loading | stronger skill validator and lean core files |
