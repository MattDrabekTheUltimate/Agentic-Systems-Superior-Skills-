# Vendor-Neutral Agent Telemetry Map

Use platform-native semantic conventions where available. Otherwise map to these logical fields:

| Logical field | Purpose |
|---|---|
| `workflow.name`, `workflow.version` | regression attribution |
| `agent.name`, `agent.id`, `agent.version` | agent identity |
| `run.id`, `trace.id`, `conversation.id` | correlation |
| `model.provider`, `model.name` | model attribution |
| `usage.input`, `usage.output`, `usage.reasoning` | resource accounting |
| `tool.name`, `tool.call_id`, `tool.status` | tool trajectory |
| `handoff.from`, `handoff.to` | orchestration trajectory |
| `approval.status`, `approval.action_id` | human checkpoint behavior |
| `evaluation.name`, `evaluation.score` | verification result |
| `outcome.name`, `outcome.status` | task/business outcome |

Do not record message/tool content by default. Add content only when required for debugging/evaluation and protected by explicit retention/access policy.
