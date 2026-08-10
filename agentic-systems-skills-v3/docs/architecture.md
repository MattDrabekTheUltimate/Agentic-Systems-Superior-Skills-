# Architecture

The repository is deliberately runtime-neutral. It defines **behavioral primitives**, not a proprietary orchestrator.

## Control planes

The skills separate concerns that agent implementations often collapse:

1. **Topology** — `agent-workflow-router`: who owns each work unit and what can run concurrently.
2. **Execution economics** — `cost-latency-quality-router`: how a fixed work unit should execute.
3. **Capability surface** — `tool-surface-design`: which tools are visible and how they are organized.
4. **Trust** — `tool-trust-boundary`: what tool/agent metadata and outputs are safe to rely on.
5. **Isolation** — `sandbox-execution-boundary`: where code/files execute and what they can reach.
6. **Durability** — `durable-run-contract`: pause/resume/replay semantics across time and process boundaries.
7. **Authority** — `human-checkpoint-policy`: where a human must authorize action.
8. **Evidence / uncertainty / falsification** — the three quality primitives.
9. **Evaluation** — `agent-evaluation-design`: repeatable pre-release/regression tests.
10. **Observability** — `agentic-observability`: runtime evidence after deployment.
11. **Memory** — `decision-ledger` and `context-budget-manager`: durable rationale vs active working context.

## MCP, A2A, and Agent Skills are different layers

The repository does not conflate protocol roles:

- **Agent Skills** package procedural instructions and optional resources loaded by an agent.
- **MCP** is primarily a capability/context boundary between an AI host/client and servers exposing tools/resources/prompts.
- **A2A** is an agent-to-agent interoperability layer with discoverable agent metadata and stateful task semantics.

A workflow may use all three without any one replacing the others. The skills here are intentionally phrased so their contracts map onto native tools, MCP tools, local agents, or remote A2A agents.

## Composition invariants

- No skill requires another merely to function.
- Cross-skill references are recommendations when multiple concerns apply, not hidden dependencies.
- Hard precedence is conditional: it matters only when both skills are selected for the same decision/workflow.
- One mutable artifact has one owner at a time.
- Approval does not substitute for isolation, and isolation does not substitute for authorization.
- Observability does not substitute for evaluation, and evaluation does not prove business adoption.
- A successful tool call is not equivalent to a successful business outcome.

See `composition.yaml` for machine-validated boundaries and sequence constraints.
